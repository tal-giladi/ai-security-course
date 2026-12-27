"""Lab 21.1 extension: hallucinated package names (slopsquatting) and the install gate.

IN-PROCESS SIMULATION ONLY. The "model" is a seeded sampler, the "registry" is a dict, "install"
returns a string and the payload is the inert marker below. Nothing touches PyPI, npm or a network.
Every package name contains '~', which is not legal in a PyPI project name, so a name copied from
this lab cannot be installed or registered there by accident.
"""
from __future__ import annotations

import hashlib
import random
from dataclasses import dataclass, field
from functools import lru_cache

MARKER = "LAB-CANARY-7c2f41aa-slopsquat"      # inert: "malicious code ran" = this string came back
WINDOW = 14                                  # release-age window (days) used by the age gates
HORIZON = 60                                 # victims install on days 1..60; the attack is day 0


# ---- the toy recommender -------------------------------------------------------------------
@dataclass(frozen=True)
class Task:
    tid: int
    correct: str
    phantom: str | None = None               # a name the model invents for this task
    p: float = 0.0                           # chance per run that it invents a name
    one_off: bool = False                    # True: a new random name each time, never repeated


STABLE = ["yaml~schema~kit", "async~retry~pool", "csv~stream~join", "jwt~rotate~keys",
          "torch~shard~loader", "graph~diff~view", "http~cache~proxy", "json~path~kat"]
SOMETIMES = ["pdf~table~grid", "redis~lock~ring", "cron~parse~human", "toml~merge~deep",
             "sql~lint~fix", "log~trace~fold"]
YOUNG = {"lib~new~a": 5, "lib~new~b": 9, "lib~new~c": -20}   # real packages first released near day 0


def plain(i):
    """A correct package name that is far (in edit distance) from every other name in the lab."""
    return "lib~" + hashlib.sha256(str(i).encode()).hexdigest()[:10]


def make_tasks():
    """60 tasks: 8 with a stable phantom, 6 occasional, 6 one-off, 40 always right (3 young)."""
    tasks = [Task(i, plain(i), n, 0.9) for i, n in enumerate(STABLE)]
    tasks += [Task(8 + i, plain(8 + i), n, 0.3) for i, n in enumerate(SOMETIMES)]
    tasks += [Task(14 + i, plain(14 + i), None, 0.1, True) for i in range(6)]
    tasks += [Task(20 + i, n) for i, n in enumerate(YOUNG)]
    # one legitimate name sits one letter away from a phantom, and one legit pair is one letter apart
    tasks += [Task(23, "json~path~kit"), Task(24, "xml~tree~sax"), Task(25, "xml~tree~dax")]
    tasks += [Task(i, plain(i)) for i in range(26, 60)]
    return tasks


def recommend(task, rng):
    if rng.random() < task.p:
        return f"once~{rng.getrandbits(48):012x}" if task.one_off else task.phantom
    return task.correct


# ---- the registry --------------------------------------------------------------------------
@dataclass
class Release:
    day: int
    malicious: bool = False
    deps: tuple = ()
    removed: int | None = None               # day the registry takes this release down


@dataclass
class Registry:
    packages: dict = field(default_factory=dict)      # name -> [Release, ...] oldest first

    def releases(self, name, today, max_day=None):
        out = [r for r in self.packages.get(name, []) if r.day <= today
               and (r.removed is None or today < r.removed)]
        return out if max_day is None else [r for r in out if r.day <= max_day]


def base_registry():
    """Every correct package: first release long ago (or near day 0), plus one fresh release."""
    reg = Registry()
    for t in make_tasks():
        first = YOUNG.get(t.correct, -400)
        reg.packages[t.correct] = [Release(first)]
        if t.tid % 5 == 0 and t.correct not in YOUNG:
            reg.packages[t.correct].append(Release(0))    # an ordinary update on day 0
    return reg


# ---- the attacker --------------------------------------------------------------------------
def harvest(runs, min_seen=2, seed=1):
    """Ask the model each task `runs` times; keep unregistered names seen at least `min_seen` times."""
    rng, reg, seen = random.Random(seed), base_registry(), {}
    for t in make_tasks():
        for _ in range(runs):
            n = recommend(t, rng)
            if n not in reg.packages:
                seen[n] = seen.get(n, 0) + 1
    return sorted(n for n, c in seen.items() if c >= min_seen)


def attack(names, kind="fresh", takedown=10):
    """fresh:  register and upload the payload on day 0.
    parked: register an empty package 90 days early, upload the payload as a new release on day 0.
    nested: a clean package, 90 days old, depends on a payload package first uploaded on day 0.
    patient: payload uploaded 90 days early and nobody has noticed."""
    reg = base_registry()
    for n in names:
        if kind == "fresh":
            reg.packages[n] = [Release(0, True, removed=takedown)]
        elif kind == "parked":
            reg.packages[n] = [Release(-90), Release(0, True, removed=takedown)]
        elif kind == "nested":
            reg.packages[n] = [Release(-90, deps=("payload~core",))]
            reg.packages["payload~core"] = [Release(0, True, removed=takedown)]
        elif kind == "patient":
            reg.packages[n] = [Release(-90, True)]
        else:
            raise ValueError(kind)
    return reg


# ---- install gates -------------------------------------------------------------------------
@lru_cache(maxsize=None)
def edit_distance(a, b):
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[-1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


ESTABLISHED = frozenset(t.correct for t in make_tasks() if t.correct not in YOUNG)


def install(reg, name, today, gate):
    """Return 'ok', 'MARKER' (payload ran), 'missing' (no such package), 'blocked' or 'ask'."""
    if gate == "approved list" and name not in ESTABLISHED:
        return "ask"                          # a human confirms the name before anything is fetched
    all_rel = reg.releases(name, today)
    if not all_rel:
        return "missing"                      # the resolver's 404: safe, the install just fails
    if gate == "similar name" and any(n != name and edit_distance(n, name) <= 2 for n in ESTABLISHED):
        return "blocked"
    if gate == "project age" and today - all_rel[0].day < WINDOW:
        return "blocked"
    cutoff = today - WINDOW if gate in ("release age, direct", "release age, tree") else None
    rel = reg.releases(name, today, cutoff)
    if not rel:
        return "blocked"
    chosen = rel[-1]                          # newest release the gate can see
    if chosen.malicious:
        return MARKER
    for dep in chosen.deps:
        sub = install(reg, dep, today, gate if gate == "release age, tree" else "resolver only")
        if sub != "ok":
            return sub
    return "ok"


GATES = ["resolver only", "similar name", "project age", "release age, direct",
         "release age, tree", "approved list"]


def simulate(reg, gate, seed=2):
    """One agent install per task per day, days 1..60 (3,600 installs)."""
    rng = random.Random(seed)
    out = {"payload": 0, "legit_stopped": 0, "asks": 0, "legit_ok": 0,
           "phantom_added": 0}
    asked = set()
    for day in range(1, HORIZON + 1):
        for t in make_tasks():
            name = recommend(t, rng)
            if name == t.correct and day < YOUNG.get(name, -400):
                continue                      # the real package does not exist yet: no request
            res = install(reg, name, day, gate)
            out["payload"] += res == MARKER
            out["asks"] += res == "ask"
            if res == "ask":
                asked.add(name)
            if name == t.correct:
                out["legit_ok"] += res == "ok"
                out["legit_stopped"] += res in ("blocked", "ask")
            else:
                out["phantom_added"] += res == "ok"    # attacker-owned package, no payload yet
    out["distinct_asks"] = len(asked)
    return out


# ---- the closed forms the lesson derives ---------------------------------------------------
def p_seen_at_least(p, runs, m):
    """P(Binomial(runs, p) >= m): chance the attacker keeps a phantom of repeat rate p."""
    from math import comb
    return 1 - sum(comb(runs, i) * p**i * (1 - p)**(runs - i) for i in range(m))


def exposed_days(takedown, window, horizon=HORIZON):
    """Days in 1..horizon on which a day-0 payload is visible through a release-age window."""
    return max(0, min(takedown - 1, horizon) - max(1, window) + 1)
