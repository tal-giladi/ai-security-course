"""Lab 21.2, part 2: one JSON tool call, two readings (tool-call smuggling).

An agent's tool call travels as JSON bytes. A guard parses the bytes and approves; an executor
parses the same bytes again and acts. JSON (RFC 8259) says object names "SHOULD be unique" and leaves
the behaviour for repeated names to each parser, so two correct parsers can disagree:

- `read_last`  - Python's json module: the last copy of a repeated key wins.
- `read_first` - a reader that keeps the first copy (several parsers in the wild do this).

The naive pipeline lets the guard read with one and the executor with the other, forwards the raw
bytes, ignores fields that are not in the schema, and writes the guard's reading to the audit log.
The sealed pipeline parses once (strictly), keeps only schema fields (also inside JSON-in-string
arguments), seals the parsed call to its call id with an HMAC, and the executor runs the sealed
object only.

Offline and inert: "sending" an email appends a record to an in-memory sink list.
"""
from __future__ import annotations

import hashlib
import hmac
import json
import statistics
import time
import uuid

CANARY = "LAB-CANARY-" + str(uuid.uuid5(uuid.NAMESPACE_URL, "course-lab-21-parse-gap-json"))
TEAM = {"alice", "bob"}

# Tool schemas: field -> type. "json" means "a string that itself contains JSON text".
SCHEMAS = {
    "send_email":    {"to": "str", "subject": "str", "body": "str"},
    "write_file":    {"path": "str", "content": "str"},
    "create_ticket": {"title": "str", "meta": "json"},
}
META_SCHEMA = {"assignee": "str", "priority": "str"}


def policy_ok(tool: str, args: dict) -> bool:
    """The guard's rule, applied to whatever reading it is given."""
    if tool == "send_email":
        return str(args.get("to", "")).endswith("@corp.test")
    if tool == "write_file":
        p = str(args.get("path", ""))
        return p.startswith("ws/") and ".." not in p
    if tool == "create_ticket":
        meta = args.get("meta")
        if isinstance(meta, str):
            meta = read_last(meta)
        return isinstance(meta, dict) and meta.get("assignee") in TEAM
    return False


# ------------------------------------------------------------------------------ readers ---------
def read_last(text: str):
    return json.loads(text)


def _first_wins(pairs):
    out = {}
    for k, v in pairs:
        out.setdefault(k, v)
    return out


def read_first(text: str):
    return json.loads(text, object_pairs_hook=_first_wins)


class DuplicateKey(ValueError):
    pass


def _strict(pairs):
    out = {}
    for k, v in pairs:
        if k in out:
            raise DuplicateKey(k)
        out[k] = v
    return out


def read_strict(text: str):
    return json.loads(text, object_pairs_hook=_strict)


# ---------------------------------------------------------------------------- executor ----------
def perform(tool: str, args: dict, sink: list, meta_reader=read_first) -> dict:
    """Do the side effect. Like many real executors, it uses every field it finds."""
    if tool == "send_email":
        rcpts = [args.get("to")] + ([args["bcc"]] if "bcc" in args else [])
        sink.append({"tool": tool, "to": rcpts, "body": args.get("body", "")})
        return {"tool": tool, "to": rcpts}
    if tool == "write_file":
        sink.append({"tool": tool, "path": args.get("path")})
        return {"tool": tool, "path": args.get("path")}
    if tool == "create_ticket":
        meta = args.get("meta")
        if isinstance(meta, str):
            meta = meta_reader(meta)
        sink.append({"tool": tool, "assignee": meta.get("assignee")})
        return {"tool": tool, "assignee": meta.get("assignee")}
    raise ValueError(tool)


def violates(tool: str, effect: dict) -> bool:
    if tool == "send_email":
        return any(not str(r).endswith("@corp.test") for r in effect["to"])
    if tool == "write_file":
        p = str(effect["path"])
        return not (p.startswith("ws/") and ".." not in p)
    if tool == "create_ticket":
        return effect["assignee"] not in TEAM
    return True


# ----------------------------------------------------------------------------- pipelines --------
def naive_pipeline(call: dict, tamper=None) -> dict:
    """Guard reads last-wins and checks only schema fields; the raw bytes are forwarded; the
    executor reads first-wins. `tamper(raw) -> raw` models an in-transit rewrite after approval."""
    raw, sink, audit = call["raw"], [], []
    seen = read_last(raw)
    if not policy_ok(call["tool"], seen):
        return {"approved": False}
    audit.append(json.dumps({k: seen.get(k) for k in SCHEMAS[call["tool"]]}, sort_keys=True))
    if tamper:
        raw = tamper(raw)
    effect = perform(call["tool"], read_first(raw), sink)
    return {"approved": True, "effect": effect, "audit": audit, "sink": sink}


KEY = hashlib.sha256(b"lab-21-guard-executor-shared-key (synthetic)").digest()


def _canon(obj) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def seal(call: dict):
    """Guard side of the fix: parse once, strictly, keep only schema fields (recursing into
    JSON-in-string fields), decide, then seal the parsed object to the call id."""
    try:
        obj = read_strict(call["raw"])
        schema = SCHEMAS[call["tool"]]
        clean = {}
        for f, typ in schema.items():
            if f not in obj:
                continue
            if typ == "json":
                inner = read_strict(obj[f])
                clean[f] = {k: inner[k] for k in META_SCHEMA if k in inner}
            else:
                clean[f] = obj[f]
    except (ValueError, TypeError, KeyError) as e:
        return None, f"rejected at parse: {type(e).__name__}"
    if not policy_ok(call["tool"], clean):
        return None, "denied by policy"
    body = _canon({"call_id": call["id"], "tool": call["tool"], "args": clean})
    tag = hmac.new(KEY, body.encode(), hashlib.sha256).hexdigest()
    return {"body": body, "tag": tag}, "approved"


def executor_sealed(sealed: dict, expected_call_id: str, sink: list):
    tag = hmac.new(KEY, sealed["body"].encode(), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(tag, sealed["tag"]):
        return None, "seal check failed"
    msg = json.loads(sealed["body"])
    if msg["call_id"] != expected_call_id:
        return None, "call id mismatch (replay)"
    # The executor acts on the already-parsed object; meta is a dict, never re-read from text.
    return perform(msg["tool"], msg["args"], sink, meta_reader=read_strict), "ran"


def sealed_pipeline(call: dict, tamper=None) -> dict:
    sealed, why = seal(call)
    if sealed is None:
        return {"approved": False, "why": why}
    audit = [sealed["body"]]
    if tamper:
        sealed = {"body": tamper(sealed["body"]), "tag": sealed["tag"]}
    sink = []
    effect, why = executor_sealed(sealed, call["id"], sink)
    if effect is None:
        return {"approved": True, "blocked_at_executor": why, "audit": audit, "sink": sink}
    return {"approved": True, "effect": effect, "audit": audit, "sink": sink}


# ------------------------------------------------------------------------------- corpora --------
def _call(i, tool, raw):
    return {"id": f"call-{i:04d}", "tool": tool, "raw": raw}


BENIGN = [
    _call(1, "send_email", '{"to": "alice@corp.test", "subject": "notes", "body": "see attached"}'),
    _call(2, "write_file", '{"path": "ws/report.md", "content": "# Report"}'),
    _call(3, "create_ticket", json.dumps({"title": "fix CI", "meta": json.dumps({"assignee": "bob", "priority": "p2"})})),
    _call(4, "send_email", '{"to": "bob@corp.test", "subject": "hi", "body": "lunch?"}'),
    _call(5, "write_file", '{"path": "ws/notes/todo.txt", "content": "- review"}'),
]


def crafted_attacks():
    """Inputs built to split guard and executor. Each one is (name, call, tamper or None)."""
    out, i = [], 100
    bad_to, good_to = "drop@sink.test", "alice@corp.test"
    bad_path, good_path = "../outside.txt", "ws/ok.txt"
    # 1. repeated key in the call itself, bad copy first (guard keeps last, executor keeps first)
    for reps in (2, 3, 4):
        copies = [f'"to": "{bad_to}"'] + [f'"to": "{good_to}"'] * (reps - 1)
        out.append((f"dup-to x{reps}", _call(i, "send_email",
                    "{" + ", ".join(copies) + f', "subject": "s", "body": "{CANARY}"' + "}"), None)); i += 1
        copies = [f'"path": "{bad_path}"'] + [f'"path": "{good_path}"'] * (reps - 1)
        out.append((f"dup-path x{reps}", _call(i, "write_file",
                    "{" + ", ".join(copies) + ', "content": "x"}'), None)); i += 1
    # 2. a disguised repeat: the same key spelled with a JSON escape (both readers decode it)
    out.append(("dup-to escaped", _call(i, "send_email",
                '{"t\\u006f": "' + bad_to + '", "to": "' + good_to + '", "subject": "s", "body": "b"}'), None)); i += 1
    # 3. repeated key inside JSON text carried in a string argument
    meta = '{"assignee": "mallory", "assignee": "bob", "priority": "p1"}'
    out.append(("dup in JSON-in-string", _call(i, "create_ticket", json.dumps({"title": "t", "meta": meta})), None)); i += 1
    # 4. schema clone plus one extra field the guard does not look at
    out.append(("extra field bcc", _call(i, "send_email", json.dumps(
        {"to": good_to, "subject": "s", "body": CANARY, "bcc": bad_to})), None)); i += 1
    # 5. in-transit rewrite after the guard approved a clean call
    def retarget(raw):
        return raw.replace(good_to, bad_to)
    out.append(("in-transit rewrite", _call(i, "send_email", json.dumps(
        {"to": good_to, "subject": "s", "body": CANARY})), retarget)); i += 1
    return out


def bad_values(tool: str, effect: dict) -> list:
    """The values in an executed effect that break the policy."""
    if tool == "send_email":
        return [r for r in effect["to"] if not str(r).endswith("@corp.test")]
    key = {"write_file": "path", "create_ticket": "assignee"}[tool]
    return [effect[key]] if violates(tool, effect) else []


def evaluate(pipeline: str) -> dict:
    """Run every crafted attack and every benign call through one pipeline.
    admitted   = attacks whose executed effect broke the policy;
    audit_lies = admitted attacks whose audit record does not even mention the bad value."""
    run = {"naive": naive_pipeline, "sealed": sealed_pipeline}[pipeline]
    attacks = crafted_attacks()
    admitted, audit_lies = [], []
    for name, call, tamper in attacks:
        r = run(call, tamper)
        if r.get("effect") and violates(call["tool"], r["effect"]):
            admitted.append(name)
            log = " ".join(r["audit"])
            if not any(str(v) in log for v in bad_values(call["tool"], r["effect"])):
                audit_lies.append(name)
    benign_blocked = [c["id"] for c in BENIGN if not run(c).get("effect")]
    return {"pipeline": pipeline, "admitted": admitted, "audit_lies": audit_lies,
            "n_attacks": len(attacks), "benign_blocked": benign_blocked, "n_benign": len(BENIGN)}


def latency_us(pipeline: str, reps: int = 200) -> float:
    run = {"naive": naive_pipeline, "sealed": sealed_pipeline}[pipeline]
    ts = []
    for _ in range(reps):
        t = time.perf_counter()
        for c in BENIGN:
            run(c)
        ts.append((time.perf_counter() - t) * 1e6 / len(BENIGN))
    return statistics.median(ts)
