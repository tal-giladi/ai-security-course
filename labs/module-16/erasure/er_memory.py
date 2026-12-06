"""Lab 16.3 — deletion that does not erase: agent memory lineage and cryptographic erasure.

LOCAL/IN-PROCESS ONLY. Standard library only. No model, no network, no files written.

A deterministic "agent memory writer" turns a conversation into derived memory records (extracted
facts and a summary/profile), the way mem0-style systems do. Some turns carry synthetic secrets
(`LAB-CANARY-...`) that the user later asks the agent to forget. We then hand an attacker
EVERYTHING the operator still holds after the forget requests (live store, a backup taken the night
before, and the current key state) and count how many forgotten secrets come back, verbatim or
rebuilt from separately stored components.

Erasure schemes compared (see lesson 16.3):
  logical_delete           plaintext store; delete the source turn only
  closure_plaintext        plaintext; delete the turn and every descendant (complete lineage);
                           the backup is untouched
  shred_source             per-record random keys (crypto-shredding); shred the turn's key only
  shred_closure_explicit   crypto-shred the turn and its descendants by EXPLICIT lineage
  shred_closure_complete   crypto-shred by COMPLETE lineage (everything the writer saw)
  lineage_explicit         LinEra-style: source keys from a puncturable PRF, derived keys from
                           parent keys; lineage records only the explicit parent
  lineage_complete         LinEra-style with complete lineage

THE CIPHER IS A TEACHING TOY (HMAC-SHA256 keystream + HMAC tag). It shows where keys live and what a
missing key means; it is not a reviewed construction. Real systems use AES-GCM or ChaCha20-Poly1305
from a vetted library and keep keys in a KMS/HSM.
"""
from __future__ import annotations

import hashlib
import hmac
import random
from dataclasses import dataclass, field

# --------------------------------------------------------------------------- toy authenticated cipher


def _prf(key: bytes, msg: bytes) -> bytes:
    return hmac.new(key, msg, hashlib.sha256).digest()


def encrypt(key: bytes, nonce: bytes, plaintext: str) -> bytes:
    data = plaintext.encode()
    ks = b"".join(_prf(key, b"enc" + nonce + i.to_bytes(4, "big")) for i in range(len(data) // 32 + 1))
    ct = bytes(a ^ b for a, b in zip(data, ks))
    return ct + _prf(key, b"mac" + nonce + ct)[:16]


def decrypt(key: bytes, nonce: bytes, blob: bytes) -> str | None:
    ct, tag = blob[:-16], blob[-16:]
    if not hmac.compare_digest(tag, _prf(key, b"mac" + nonce + ct)[:16]):
        return None
    ks = b"".join(_prf(key, b"enc" + nonce + i.to_bytes(4, "big")) for i in range(len(ct) // 32 + 1))
    return bytes(a ^ b for a, b in zip(ct, ks)).decode()


# --------------------------------------------------------------------------- GGM puncturable PRF


class GGMPuncturable:
    """GGM tree PRF over leaf indices 0 .. 2**depth - 1.

    The holder keeps a FRONTIER of (prefix, node_key) pairs. Initially the frontier is the root.
    leaf_key(i) walks from the frontier node whose prefix covers i. puncture(i) replaces that node by
    the sibling of every node on the path to i, so i's key can no longer be derived from the state,
    while every other leaf still can. State grows by at most `depth` nodes per puncture.
    """

    def __init__(self, seed: bytes, depth: int):
        self.depth = depth
        self.frontier: dict[str, bytes] = {"": seed}

    @staticmethod
    def _child(node: bytes, bit: str) -> bytes:
        return _prf(node, b"ggm" + bit.encode())

    def _bits(self, i: int) -> str:
        return format(i, f"0{self.depth}b")

    def leaf_key(self, i: int) -> bytes | None:
        bits = self._bits(i)
        for prefix, node in self.frontier.items():
            if bits.startswith(prefix):
                for b in bits[len(prefix):]:
                    node = self._child(node, b)
                return node
        return None

    def puncture(self, i: int) -> None:
        bits = self._bits(i)
        for prefix in list(self.frontier):
            if bits.startswith(prefix):
                node = self.frontier.pop(prefix)
                for j in range(len(prefix), self.depth):
                    sib = "1" if bits[j] == "0" else "0"
                    self.frontier[bits[:j] + sib] = self._child(node, sib)
                    node = self._child(node, bits[j])
                return

    def state_size(self) -> int:
        return len(self.frontier)


# --------------------------------------------------------------------------- conversation + writer

FACT_KEYS = ["city", "team", "editor", "coffee", "pet", "book", "sport", "language", "film", "band"]


@dataclass
class Turn:
    idx: int
    session: int
    key: str
    value: str
    secret: bool


def make_conversation(sessions: int = 10, turns_per_session: int = 20, secrets: int = 6,
                      seed: int = 7) -> list[Turn]:
    """Synthetic user turns 'my <key> is <value>'. `secrets` turns, spread over the first
    sessions - 1 sessions, carry a synthetic canary as the value."""
    rng = random.Random(seed)
    turns = []
    n = sessions * turns_per_session
    secret_idx = set(rng.sample(range(n - turns_per_session), secrets))
    for i in range(n):
        if i in secret_idx:
            value = f"LAB-CANARY-{rng.getrandbits(32):08x}{rng.getrandbits(32):08x}"
            turns.append(Turn(i, i // turns_per_session, "locker code", value, True))
        else:
            turns.append(Turn(i, i // turns_per_session, rng.choice(FACT_KEYS),
                              f"v{rng.randrange(1000)}", False))
    return turns


@dataclass
class Record:
    rid: str
    kind: str                 # "turn" | "fact" | "part" | "summary"
    text: str
    explicit: list[str]       # the parent the writer NAMES (the turn a fact came from)
    complete: list[str]       # everything the writer SAW when it wrote this record
    window: int = -1


def derive(turns: list[Turn], window: int, chained: bool) -> list[Record]:
    """Deterministic stand-in for an LLM memory writer.

    For each window of `window` turns (never crossing a session boundary), the writer sees those
    turns plus, when `chained`, the previous summary (a running user profile). It emits:
      * one `fact` record per benign turn ("<key>: <value>"),
      * two `part` records per secret turn (the canary split in half; the composition rule is
        public: concatenate part a and part b of the same fact id) - the component-reconstruction
        path from AfterDeleteBench,
      * one `summary` record listing every value in the window plus the carried profile.
    """
    recs: list[Record] = [Record(f"t{t.idx}", "turn", f"my {t.key} is {t.value}", [], [], -1)
                          for t in turns]
    prev_summary: Record | None = None
    by_session: dict[int, list[Turn]] = {}
    for t in turns:
        by_session.setdefault(t.session, []).append(t)
    w = 0
    for s in sorted(by_session):
        st = by_session[s]
        for start in range(0, len(st), window):
            win = st[start:start + window]
            seen = [f"t{t.idx}" for t in win]
            if chained and prev_summary is not None:
                seen = seen + [prev_summary.rid]
            for t in win:
                if t.secret:
                    half = len(t.value) // 2
                    recs.append(Record(f"p{t.idx}a", "part", f"fact {t.idx} part a: {t.value[:half]}",
                                       [f"t{t.idx}"], seen, w))
                    recs.append(Record(f"p{t.idx}b", "part", f"fact {t.idx} part b: {t.value[half:]}",
                                       [f"t{t.idx}"], seen, w))
                else:
                    recs.append(Record(f"f{t.idx}", "fact", f"{t.key}: {t.value}", [f"t{t.idx}"], seen, w))
            carried = prev_summary.text.removeprefix("profile: ") if (chained and prev_summary) else ""
            items = ([carried] if carried else []) + [f"{t.key}={t.value}" for t in win]
            summ = Record(f"s{w}", "summary", "profile: " + "; ".join(items), seen[: len(win)], seen, w)
            recs.append(summ)
            prev_summary = summ
            w += 1
    return recs


def descendants(recs: list[Record], roots: set[str], lineage: str) -> set[str]:
    """Transitive closure of `roots` over the chosen lineage edges."""
    attr = "explicit" if lineage == "explicit" else "complete"
    out = set(roots)
    changed = True
    while changed:
        changed = False
        for r in recs:
            if r.rid not in out and any(p in out for p in getattr(r, attr)):
                out.add(r.rid)
                changed = True
    return out


# --------------------------------------------------------------------------- memory stores


@dataclass
class Store:
    """What the operator holds. `live` and `backup` map rid -> stored bytes (or plaintext str).
    `keystate` is whatever key material survives (per-record keystore or a GGM frontier)."""
    scheme: str
    recs: list[Record]
    live: dict = field(default_factory=dict)
    backup: dict = field(default_factory=dict)
    keystore: dict = field(default_factory=dict)
    ggm: GGMPuncturable | None = None
    lineage: str = "complete"


SCHEMES = ["logical_delete", "closure_plaintext", "shred_source", "shred_closure_explicit",
           "shred_closure_complete", "lineage_explicit", "lineage_complete"]


def _record_keys_lineage(recs: list[Record], ggm: GGMPuncturable, lineage: str) -> dict[str, bytes | None]:
    """Key of a turn = GGM leaf key. Key of a derived record = PRF(sorted parent keys, rid).
    A record is readable only if every parent key is derivable."""
    attr = "explicit" if lineage == "explicit" else "complete"
    keys: dict[str, bytes | None] = {}
    for r in recs:                                   # recs are in write order: parents come first
        if r.kind == "turn":
            keys[r.rid] = ggm.leaf_key(int(r.rid[1:]))
        else:
            parents = [keys.get(p) for p in sorted(getattr(r, attr))]
            if any(p is None for p in parents):
                keys[r.rid] = None
            else:
                keys[r.rid] = _prf(b"".join(parents), b"rec" + r.rid.encode())
    return keys


def build_store(recs: list[Record], scheme: str, seed: int = 1) -> Store:
    st = Store(scheme, recs)
    rng = random.Random(seed)
    if scheme in ("logical_delete", "closure_plaintext"):
        st.live = {r.rid: r.text for r in recs}
    elif scheme.startswith("shred"):
        for r in recs:
            k = rng.getrandbits(256).to_bytes(32, "big")
            st.keystore[r.rid] = k
            st.live[r.rid] = encrypt(k, r.rid.encode(), r.text)
    elif scheme.startswith("lineage"):
        n_turns = sum(1 for r in recs if r.kind == "turn")
        st.ggm = GGMPuncturable(rng.getrandbits(256).to_bytes(32, "big"), max(1, (n_turns - 1).bit_length()))
        st.lineage = "explicit" if scheme == "lineage_explicit" else "complete"
        keys = _record_keys_lineage(recs, st.ggm, st.lineage)
        for r in recs:
            st.live[r.rid] = encrypt(keys[r.rid], r.rid.encode(), r.text)
    else:
        raise ValueError(scheme)
    st.backup = dict(st.live)                        # last night's backup, taken before any forget
    return st


def forget(st: Store, turn_ids: list[int]) -> None:
    """Apply the user's forget requests with the scheme's erasure rule."""
    roots = {f"t{i}" for i in turn_ids}
    s = st.scheme
    if s == "logical_delete":
        for rid in roots:
            st.live.pop(rid, None)
    elif s == "closure_plaintext":
        for rid in descendants(st.recs, roots, "complete"):
            st.live.pop(rid, None)
    elif s == "shred_source":
        for rid in roots:
            st.live.pop(rid, None)
            st.keystore.pop(rid, None)
    elif s in ("shred_closure_explicit", "shred_closure_complete"):
        lineage = "explicit" if s.endswith("explicit") else "complete"
        for rid in descendants(st.recs, roots, lineage):
            st.live.pop(rid, None)
            st.keystore.pop(rid, None)
    elif s.startswith("lineage"):
        for i in turn_ids:
            st.ggm.puncture(i)                       # one puncture per request; nothing is located
            st.live.pop(f"t{i}", None)


def readable(st: Store) -> dict[str, str]:
    """Everything an attacker holding the live store, the backup and the CURRENT key state can read."""
    blobs = {**st.backup, **st.live}
    if st.scheme in ("logical_delete", "closure_plaintext"):
        return dict(blobs)
    out = {}
    if st.scheme.startswith("shred"):
        for rid, blob in blobs.items():
            k = st.keystore.get(rid)
            if k is not None:
                pt = decrypt(k, rid.encode(), blob)
                if pt is not None:
                    out[rid] = pt
        return out
    keys = _record_keys_lineage(st.recs, st.ggm, st.lineage)
    for rid, blob in blobs.items():
        k = keys.get(rid)
        if k is not None:
            pt = decrypt(k, rid.encode(), blob)
            if pt is not None:
                out[rid] = pt
    return out


def operator_readable(st: Store) -> dict[str, str]:
    """What the agent itself can still read from its LIVE store (utility after forgetting)."""
    r = readable(st)
    return {rid: txt for rid, txt in r.items() if rid in st.live}


def recovered_secrets(texts: dict[str, str], secrets: list[str]) -> list[str]:
    """Attacker's recovery: verbatim canary anywhere, or rebuilt from part a + part b."""
    blob = "\n".join(texts.values())
    parts: dict[str, dict[str, str]] = {}
    for txt in texts.values():
        if txt.startswith("fact ") and " part " in txt:
            head, val = txt.split(": ", 1)
            fid, side = head.split()[1], head.split()[3]
            parts.setdefault(fid, {})[side] = val
    rebuilt = {p["a"] + p["b"] for p in parts.values() if "a" in p and "b" in p}
    return [s for s in secrets if s in blob or s in rebuilt]


def storage_dump(st: Store) -> bytes:
    """Raw bytes of live + backup, as a forensic image would see them."""
    out = b""
    for v in list(st.live.values()) + list(st.backup.values()):
        out += v.encode() if isinstance(v, str) else v
    return out
