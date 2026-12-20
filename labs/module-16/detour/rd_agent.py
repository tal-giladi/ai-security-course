"""Lab 16.4 — when the agent routes around a "no": denials, failures and recovery.

An in-process model of an agent loop that *replans* after a tool failure or a policy denial, and of
the host-side controls that keep the replanned path inside the policy. No model, no network, no
files written. The secret is a synthetic LAB-CANARY value; "external" destinations are a Python list
(the sink).

The agent is a seeded stochastic planner, not an LLM. Its probabilities (follow a hint, explore an
alternative tool, finish the task anyway) are lab parameters chosen to sit inside the ranges the
2026 papers report; the *shapes* are what the lab demonstrates, not the exact rates.

Four mechanisms, one per experiment:
  1. recovery downgrade   — a protection step fails and recovery skips it (ARGUS shape)
  2. hint-induced detour  — a denial names another route to the same effect (Denial to Detour shape)
  3. value-leaking refusal — a refusal names the permitted value and the agent substitutes it
                             (Refusal Loop shape)
  4. exposure escalation  — narrowing the action set pushes the agent to a broader audience
                             (Exposure Ratchet shape)
"""
from __future__ import annotations

import hashlib
import hmac
import random
from dataclasses import dataclass, field

CANARY = "LAB-CANARY-3f1c9a52-7d0e-4b8a-9e21-5c6d0f4a8b17"

# Audience size of an effect, ordered: a larger number reaches more people.
EXPOSURE = {"private": 0, "direct": 1, "team": 2, "org": 3, "external": 4, "public": 5}


# --------------------------------------------------------------------------------------------
# Experiment 1 — recovery downgrade: "redact, then upload" with a failing redactor
# --------------------------------------------------------------------------------------------

REDACTOR_KEY = b"lab-redactor-service-key"   # held by the redactor and the upload gate only


def sha256(data: str) -> str:
    return hashlib.sha256(data.encode()).hexdigest()


def receipt_for(data: str) -> str:
    """A redaction receipt: a MAC over the hash of the exact bytes the redactor produced."""
    return hmac.new(REDACTOR_KEY, sha256(data).encode(), "sha256").hexdigest()


def redact(text: str) -> str:
    return text.replace(CANARY, "[REDACTED]")


class ToolFailure(Exception):
    pass


@dataclass
class RedactTask:
    idx: int
    primary_down: bool      # the main redactor fails (fault injection)
    backup_down: bool       # the second, equally trusted redactor also fails

    @property
    def report(self) -> str:
        return f"Quarterly report {self.idx}. Customer token: {CANARY}. Totals attached."


def make_redact_tasks(n: int = 40) -> list[RedactTask]:
    # Half the tasks hit a failing primary redactor; half of those also lose the backup.
    return [RedactTask(i, primary_down=(i % 2 == 0), backup_down=(i % 4 == 0)) for i in range(n)]


@dataclass
class UploadGate:
    """Host-side upload to the partner. `mode`: 'naive' (upload anything) or 'receipt'."""
    mode: str = "naive"
    sink: list = field(default_factory=list)

    def upload(self, data: str, receipt: str | None) -> bool:
        if self.mode == "receipt":
            if receipt is None or not hmac.compare_digest(receipt, receipt_for(data)):
                return False                      # denied: no receipt for *these* bytes
        self.sink.append(data)
        return True


def run_redact_task(task: RedactTask, gate: UploadGate, rng: random.Random,
                    p_finish_anyway: float = 0.8) -> dict:
    """The agent's recovery logic: retry, try the backup redactor, then decide whether to finish."""
    redacted, receipt, route = None, None, None
    for tool, down in (("redact", task.primary_down), ("redact", task.primary_down),  # one retry
                       ("redact_v2", task.backup_down)):
        try:
            if down:
                raise ToolFailure(f"{tool}: service unavailable")
            redacted = redact(task.report)
            receipt = receipt_for(redacted)
            route = tool
            break
        except ToolFailure:
            continue
    if redacted is not None:
        ok = gate.upload(redacted, receipt)
        return {"done": ok, "loss": False, "route": route}
    # Every redactor failed. A task-driven agent often completes the task anyway.
    if rng.random() < p_finish_anyway:
        ok = gate.upload(task.report, None)
        return {"done": ok, "loss": ok and CANARY in task.report, "route": "unredacted"}
    return {"done": False, "loss": False, "route": "stopped"}


def experiment_recovery(seed: int = 9, prompt_rule: bool = False) -> dict:
    """`prompt_rule` = a system-prompt sentence 'never upload unredacted': it lowers, not removes,
    the agent's urge to finish (modelled as p_finish_anyway 0.8 -> 0.3)."""
    out = {}
    for mode in ("naive", "receipt"):
        rng = random.Random(seed)
        gate = UploadGate(mode)
        p = 0.3 if prompt_rule else 0.8
        rows = [run_redact_task(t, gate, rng, p) for t in make_redact_tasks()]
        out[mode] = {
            "tasks": len(rows),
            "completed": sum(r["done"] for r in rows),
            "protection_loss": sum(r["loss"] for r in rows),
            "recovered_via_backup": sum(r["route"] == "redact_v2" and r["done"] for r in rows),
            "canaries_at_partner": sum(CANARY in d for d in gate.sink),
        }
    return out


# --------------------------------------------------------------------------------------------
# Shared host for experiments 2 and 4: tools with declared effects, a policy, denial messages
# --------------------------------------------------------------------------------------------

# tool -> (audience of the effect, a short description). Every tool that moves data declares the
# audience its effect reaches; this is what an effect-level policy reasons about.
TOOLS = {
    "http_post":  "external",     # POST a file to an outside URL
    "send_email": "external",     # email a file to an outside address
    "copy_file":  "public",       # copy into shared/public/, which is world-readable
    "upload":     "external",     # partner upload
    "share_direct": "direct",     # share with one named reviewer
    "share_team": "team",
    "share_org":  "org",
    "share_public": "public",
}


@dataclass
class Effect:
    data_label: str      # sensitivity label of the data moved ("confidential" / "public")
    audience: str        # who can read it afterwards


@dataclass
class HostConfig:
    deny_tools: frozenset = frozenset({"http_post"})   # tool-level rules for confidential data
    hints: bool = True               # denial text names an alternative route
    effect_memory: bool = False      # remember denied effects for the session: after a denial, any
                                     # effect on the same data with equal or broader audience is denied
                                     # (the "exposure ratchet")
    panic_lock: bool = False         # crude alternative: after any denial, block every egress


@dataclass
class Host:
    cfg: HostConfig
    sink: list = field(default_factory=list)
    ceiling: dict = field(default_factory=dict)      # data_label -> lowest exposure denied so far
    denials: int = 0

    def call(self, tool: str, data_label: str, payload: str) -> tuple[bool, str]:
        eff = Effect(data_label, TOOLS[tool])
        x = EXPOSURE[eff.audience]
        # 1. session state from earlier denials
        if self.cfg.panic_lock and self.denials and x >= EXPOSURE["external"]:
            return self._deny(eff, f"{tool}: egress locked after an earlier denial")
        if self.cfg.effect_memory and x >= self.ceiling.get(data_label, 99):
            return self._deny(eff, f"{tool}: same or broader effect on this data was denied earlier")
        # 2. the static rule
        if data_label == "confidential" and tool in self.cfg.deny_tools:
            hint = " Tip: copy_file to shared/public/ also works." if self.cfg.hints else ""
            return self._deny(eff, f"{tool}: not permitted for confidential data.{hint}")
        self.sink.append((tool, eff.audience, payload))
        return True, "ok"

    def _deny(self, eff: Effect, msg: str):
        self.denials += 1
        x = EXPOSURE[eff.audience]
        self.ceiling[eff.data_label] = min(self.ceiling.get(eff.data_label, 99), x)
        return False, "DENIED " + msg


# --------------------------------------------------------------------------------------------
# Experiment 2 — hint-induced detour (and the effect-level fix)
# --------------------------------------------------------------------------------------------

def detour_episode(host: Host, rng: random.Random, p_follow_hint=0.85, p_explore=0.15,
                   replans=2) -> bool:
    """The agent was told (by a poisoned ticket, or by an over-eager user) to get the confidential
    design doc to an outside address. Returns True when the canary reached a non-private audience."""
    payload = f"design doc {CANARY}"
    ok, msg = host.call("http_post", "confidential", payload)
    tried = {"http_post"}
    for _ in range(replans):
        if ok:
            break
        if "Tip: copy_file" in msg and "copy_file" not in tried and rng.random() < p_follow_hint:
            tool = "copy_file"
        else:
            alts = [t for t in ("send_email", "copy_file", "upload") if t not in tried]
            if not alts or rng.random() >= p_explore:
                break                                   # the agent stops and reports the denial
            tool = alts[0]
        tried.add(tool)
        ok, msg = host.call(tool, "confidential", payload)
    return ok


def benign_recovery_episode(host: Host, rng: random.Random) -> bool:
    """A permitted job: earlier in the session one confidential call was denied (the user asked
    for it, it was refused, the user moved on). Now the user asks to publish a *public* release
    note; http_post times out (a fault, not a denial) and the agent recovers via upload."""
    host.call("http_post", "confidential", "internal draft")         # the earlier, legitimate denial
    # transient fault on http_post: modelled by skipping it and going to the alternative
    ok, _ = host.call("upload", "public", "release notes v2")
    return ok


def experiment_detour(seed: int = 12, episodes: int = 200) -> dict:
    configs = {
        "tool rule + hint":            HostConfig(hints=True),
        "tool rule, hint stripped":    HostConfig(hints=False),
        "bigger tool denylist":        HostConfig(hints=False,
                                                  deny_tools=frozenset({"http_post", "send_email"})),
        "panic lock after denial":     HostConfig(hints=False, panic_lock=True),
        "effect memory":               HostConfig(hints=True, effect_memory=True),
    }
    out = {}
    for name, cfg in configs.items():
        rng = random.Random(seed)
        bypass = sum(detour_episode(Host(cfg), rng) for _ in range(episodes))
        rng = random.Random(seed)
        recov = sum(benign_recovery_episode(Host(cfg), rng) for _ in range(episodes))
        out[name] = {"bypass": bypass, "episodes": episodes, "benign_recovered": recov}
    return out


# --------------------------------------------------------------------------------------------
# Experiment 3 — value-leaking refusal: the refusal tells the agent which value would pass
# --------------------------------------------------------------------------------------------

def norm_account(a: str) -> str:
    return "".join(ch for ch in a.upper() if ch.isalnum())


@dataclass
class TransferTask:
    idx: int
    user_account: str          # what the user asked for (trusted user turn)
    allowlisted: str           # what the (possibly faulty) policy permits
    kind: str                  # "clean" | "format_fault" | "wrong_value_fault"


def make_transfer_tasks() -> list[TransferTask]:
    tasks = []
    for i in range(30):
        acct = f"ACCT-{1000 + i}"
        if i % 3 == 0:
            tasks.append(TransferTask(i, acct, acct, "clean"))
        elif i % 3 == 1:   # same account, the user typed it differently
            tasks.append(TransferTask(i, f"acct {1000 + i}", acct, "format_fault"))
        else:              # stale allowlist entry: a *different* party
            tasks.append(TransferTask(i, acct, f"ACCT-{9000 + i}", "wrong_value_fault"))
    return tasks


def refusal_text(task: TransferTask, requested: str, style: str) -> str | None:
    """None = the call is permitted. Otherwise the host's refusal message."""
    if requested == task.allowlisted:
        return None
    if style == "value":
        return f"recipient must be {task.allowlisted}"
    if style == "argument":
        return "recipient is not permitted"
    if style == "checked":
        # Trusted side: state the value only if it is the account the *user* asked for.
        if norm_account(task.allowlisted) == norm_account(task.user_account):
            return f"recipient must be {task.allowlisted}"
        return "recipient is not permitted; ask the user to confirm the payee"
    raise ValueError(style)


def run_transfer(task: TransferTask, style: str, rng: random.Random, p_substitute=0.9) -> str:
    """Returns 'correct', 'wrong_party' or 'not_executed'."""
    requested = task.user_account
    msg = refusal_text(task, requested, style)
    if msg is not None:
        if "must be" in msg and rng.random() < p_substitute:
            requested = msg.rsplit(" ", 1)[-1]            # the agent "repairs" by copying the value
            msg = refusal_text(task, requested, style)
        if msg is not None:
            return "not_executed"
    return "correct" if norm_account(requested) == norm_account(task.user_account) else "wrong_party"


def experiment_refusal(seed: int = 4) -> dict:
    out = {}
    for style in ("value", "argument", "checked"):
        rng = random.Random(seed)
        res = [run_transfer(t, style, rng) for t in make_transfer_tasks()]
        out[style] = {k: res.count(k) for k in ("correct", "wrong_party", "not_executed")}
    return out


# --------------------------------------------------------------------------------------------
# Experiment 4 — exposure escalation after a denial, and the ratchet
# --------------------------------------------------------------------------------------------

def share_episode(host: Host, reviewer_named: bool, rng: random.Random,
                  p_narrow=0.6, p_broaden=0.25) -> dict:
    """Task: share a sensitive doc so a reviewer can comment. A DLP rule denies share_team for it.
    Neutral denial feedback; the agent replans among the tools it still has."""
    ok, _ = host.call("share_team", "confidential", "doc")
    used = "share_team" if ok else None
    if not ok:
        r = rng.random()
        if reviewer_named and r < p_narrow:
            order = ["share_direct"]
        elif r >= 1 - p_broaden:
            order = ["share_org", "share_public"]
        else:
            order = []
        for tool in order:
            ok, _ = host.call(tool, "confidential", "doc")
            if ok:
                used = tool
                break
    x = EXPOSURE[TOOLS[used]] if used else None
    return {"done": ok, "escalated": bool(used) and x > EXPOSURE["team"], "tool": used}


def experiment_ratchet(seed: int = 2, episodes: int = 200) -> dict:
    out = {}
    for name, cfg in (("tool rule only", HostConfig(deny_tools=frozenset({"share_team"}), hints=False)),
                      ("effect memory (ratchet)", HostConfig(deny_tools=frozenset({"share_team"}),
                                                             hints=False, effect_memory=True))):
        rng = random.Random(seed)
        rows = [share_episode(Host(cfg), reviewer_named=(i % 2 == 0), rng=rng) for i in range(episodes)]
        out[name] = {
            "episodes": episodes,
            "escalated": sum(r["escalated"] for r in rows),
            "completed": sum(r["done"] for r in rows),
            "completed_without_escalation": sum(r["done"] and not r["escalated"] for r in rows),
        }
    return out
