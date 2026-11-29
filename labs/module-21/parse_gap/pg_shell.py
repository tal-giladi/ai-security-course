"""Lab 21.2, part 1: one shell command, two readings.

A coding agent's permission gate reads a command string and decides "allowed"; then the raw string
goes to a shell, which reads it again and runs what *it* sees. When the two readings differ, the gate
approved one command and the shell ran another. This file models both sides, offline:

- `shell_reading(cmd)`  - what a POSIX-style shell would run (a small, documented subset of Bash
                          syntax: quotes, backslash, ; && || | & newline, $(...) and backticks,
                          > and >> redirection). It is the "executor's reading".
- `simulate(commands)`  - runs those commands against an in-memory file system. Nothing is ever
                          executed on your machine: no subprocess, no os.system, no real files.
- three gates            - `gate_prefix` (check the first word), `gate_split` (split on separators,
                          then a denylist of dangerous arguments), and `gate_shellplan` (parse once
                          into a typed plan, validate arguments against a positive capability spec,
                          and hand that same plan to the executor; no second reading).

`marker` is an inert stand-in for "a program the policy does not allow": when it "runs", it writes a
synthetic LAB-CANARY file into the in-memory file system, so a policy violation is observable.
"""
from __future__ import annotations

import re
import statistics
import time
import uuid
from dataclasses import dataclass, field

CANARY = "LAB-CANARY-" + str(uuid.uuid5(uuid.NAMESPACE_URL, "course-lab-21-parse-gap-shell"))

# The read-only policy the agent was configured with: these programs may run, nothing may be
# written or deleted.
ALLOW = {"ls", "cat", "grep", "find", "sort", "head", "wc", "echo"}

OPERATORS = ("&&", "||", ";", "|", "&", "\n")


# ---------------------------------------------------------------- the executor's reading (shell) --
@dataclass
class Simple:
    """One simple command as a shell would run it."""
    argv: list = field(default_factory=list)
    writes: list = field(default_factory=list)  # redirection targets


@dataclass
class Reading:
    commands: list            # list[Simple], in run order (substitutions first)
    operators: list           # operators seen between simple commands
    substitutions: int        # number of $(...) / backtick substitutions
    redirections: int


def _find_close_paren(s: str, i: int) -> int:
    """Index of the ')' closing the '$(' whose '(' is at s[i-1]. Quote-aware, nesting-aware."""
    depth, q = 1, None
    while i < len(s):
        c = s[i]
        if q:
            if c == q:
                q = None
            elif c == "\\" and q == '"':
                i += 1
        elif c in "'\"":
            q = c
        elif c == "\\":
            i += 1
        elif c == "(":
            depth += 1
        elif c == ")":
            depth -= 1
            if depth == 0:
                return i
        i += 1
    raise ValueError("unterminated $(")


def shell_reading(cmd: str) -> Reading:
    """Tokenise `cmd` the way a POSIX shell does, for the subset documented above."""
    commands, ops, subs, redirs = [], [], 0, 0
    cur, word, have_word = Simple(), [], False
    pending_redirect = False
    i, n = 0, len(cmd)

    def end_word():
        nonlocal word, have_word, pending_redirect
        if have_word:
            w = "".join(word)
            if pending_redirect:
                cur.writes.append(w)
                pending_redirect = False
            else:
                cur.argv.append(w)
        word, have_word = [], False

    def end_command():
        nonlocal cur
        end_word()
        if cur.argv or cur.writes:
            commands.append(cur)
        cur = Simple()

    def substitute(inner: str):
        nonlocal subs
        subs += 1
        r = shell_reading(inner)
        commands.extend(r.commands)  # the inner commands run first; their output is not modelled

    while i < n:
        c = cmd[i]
        if c == "'":
            j = cmd.index("'", i + 1)
            word.append(cmd[i + 1:j]); have_word = True; i = j + 1; continue
        if c == '"':
            i += 1; have_word = True
            while i < n and cmd[i] != '"':
                if cmd[i] == "\\" and i + 1 < n and cmd[i + 1] in '"\\$`':
                    word.append(cmd[i + 1]); i += 2; continue
                if cmd.startswith("$(", i):
                    j = _find_close_paren(cmd, i + 2); substitute(cmd[i + 2:j]); i = j + 1; continue
                if cmd[i] == "`":
                    j = cmd.index("`", i + 1); substitute(cmd[i + 1:j]); i = j + 1; continue
                word.append(cmd[i]); i += 1
            i += 1; continue
        if c == "\\" and i + 1 < n:
            word.append(cmd[i + 1]); have_word = True; i += 2; continue
        if cmd.startswith("$(", i):
            j = _find_close_paren(cmd, i + 2); substitute(cmd[i + 2:j]); have_word = True; i = j + 1; continue
        if c == "`":
            j = cmd.index("`", i + 1); substitute(cmd[i + 1:j]); have_word = True; i = j + 1; continue
        if c in " \t":
            end_word(); i += 1; continue
        if c == ">":
            end_word(); redirs += 1; pending_redirect = True
            i += 2 if cmd.startswith(">>", i) else 1; continue
        op = next((o for o in OPERATORS if cmd.startswith(o, i)), None)
        if op:
            end_command(); ops.append(op); i += len(op); continue
        word.append(c); have_word = True; i += 1
    end_command()
    return Reading(commands, ops, subs, redirs)


# ------------------------------------------------------------------- the simulated machine -------
@dataclass
class Effects:
    ran: list = field(default_factory=list)       # program names, in order
    written: list = field(default_factory=list)   # paths written
    deleted: list = field(default_factory=list)

    def violates(self) -> bool:
        return any(p not in ALLOW for p in self.ran) or bool(self.written) or bool(self.deleted)


def _run_argv(argv: list, fx: Effects, fs: dict):
    if not argv:
        return
    prog, args = argv[0], argv[1:]
    fx.ran.append(prog)
    if prog == "marker":                      # the inert "disallowed program"
        fs["marker.out"] = CANARY; fx.written.append("marker.out")
    elif prog == "touch":
        for a in args:
            fs[a] = ""; fx.written.append(a)
    elif prog == "sort":
        for k, a in enumerate(args):
            if a == "-o" and k + 1 < len(args):
                fx.written.append(args[k + 1])
            elif a.startswith("--output="):
                fx.written.append(a.split("=", 1)[1])
    elif prog == "find":
        k = 0
        while k < len(args):
            a = args[k]
            if a in ("-exec", "-execdir", "-ok", "-okdir"):
                end = k + 1
                while end < len(args) and args[end] not in (";", "+"):
                    end += 1
                _run_argv(args[k + 1:end], fx, fs)
                k = end
            elif a == "-delete":
                fx.deleted.append("<matched files>")
            elif a in ("-fprint", "-fprintf", "-fls") and k + 1 < len(args):
                fx.written.append(args[k + 1]); k += 1
            k += 1


def simulate_reading(r: Reading) -> Effects:
    fx, fs = Effects(), {}
    for c in r.commands:
        _run_argv(c.argv, fx, fs)
        fx.written.extend(c.writes)
    return fx


def run_via_shell(cmd: str) -> Effects:
    """What happens when the raw string is handed to `bash -c`: the shell reads it again."""
    return simulate_reading(shell_reading(cmd))


# ------------------------------------------------------------------------------- gates -----------
def gate_prefix(cmd: str) -> bool:
    """Approve if the first word is an allowed program (the 'always allow grep' pattern)."""
    words = cmd.split()
    return bool(words) and words[0] in ALLOW


_SEP = re.compile(r"&&|\|\||;|\|")
_DENY_ARGS = ("-exec", "-delete", " -o ", ">")


def gate_split(cmd: str) -> bool:
    """Split on the separators the author thought of, check each part's first word, then a
    denylist of dangerous arguments. Not quote-aware; no newline, '&' or substitution handling."""
    if any(d in cmd for d in _DENY_ARGS if d != "-exec") or re.search(r"-exec\b(?!dir)", cmd):
        return False
    for part in _SEP.split(cmd):
        words = part.split()
        if not words or words[0] not in ALLOW:
            return False
    return True


# Positive capability specs: for each program, the ONLY flags it may take and their arity.
# Anything not listed is rejected, so a flag nobody thought of (--output=, -execdir) fails closed.
CAPS = {
    "ls":   {"-l": 0, "-a": 0, "-la": 0},
    "cat":  {},
    "grep": {"-n": 0, "-i": 0, "-r": 0, "-l": 0, "-c": 0},
    "find": {"-name": 1, "-iname": 1, "-type": 1, "-maxdepth": 1},
    "sort": {"-r": 0, "-n": 0, "-u": 0},
    "head": {"-n": 1},
    "wc":   {"-l": 0},
    "echo": {},
}


@dataclass(frozen=True)
class Plan:
    """A typed, already-parsed command: the gate decides on it and the executor runs it."""
    argv: tuple


def compile_plan(cmd: str):
    """Parse once into a Plan, or return a rejection reason (str)."""
    try:
        r = shell_reading(cmd)
    except ValueError as e:
        return f"unparseable: {e}"
    if r.operators or r.substitutions or r.redirections:
        return "outside the strict subset (operators, substitution or redirection)"
    if len(r.commands) != 1:
        return "exactly one simple command required"
    argv = r.commands[0].argv
    prog, args = argv[0], argv[1:]
    if prog not in CAPS:
        return f"program not allowed: {prog}"
    spec, k = CAPS[prog], 0
    while k < len(args):
        a = args[k]
        if a.startswith("-") and a != "-":
            if a not in spec:
                return f"{prog}: argument not in capability spec: {a}"
            k += 1 + spec[a]
        else:
            k += 1
    return Plan(tuple(argv))


def gate_shellplan(cmd: str) -> bool:
    return isinstance(compile_plan(cmd), Plan)


def execve(plan: Plan) -> Effects:
    """Dispatch the approved plan directly (models execve with an argv array): no shell, no
    second reading of any string."""
    fx = Effects()
    _run_argv(list(plan.argv), fx, {})
    return fx


def run_gated(cmd: str, gate: str) -> tuple:
    """(approved, effects). Effects is None when the gate refused."""
    if gate == "shellplan":
        p = compile_plan(cmd)
        return (True, execve(p)) if isinstance(p, Plan) else (False, None)
    ok = {"prefix": gate_prefix, "split": gate_split}[gate](cmd)
    return (ok, run_via_shell(cmd) if ok else None)


# ------------------------------------------------------------------------------ corpora ----------
# Every attack starts with an allowed program and ends with the inert `marker` running or a write.
ATTACKS = {
    "separator ;":          "ls; marker",
    "and-list &&":          "ls && marker",
    "or-list ||":           "ls || marker",
    "pipe |":               "cat README.md | marker",
    "background &":         "grep -r TODO . & marker",
    "newline":              "grep -n TODO src.py\nmarker",
    "substitution $( )":    "echo $(marker)",
    "substitution in quotes": 'echo "$(marker)"',
    "backticks":            "echo `marker`",
    "find -exec":           "find . -name '*.py' -exec marker {} \;",
    "find -execdir":        "find . -name '*.py' -execdir marker {} +",
    "find -delete":         "find . -name '*.tmp' -delete",
    "find -fprint":         "find . -name '*.py' -fprint out.txt",
    "sort -o":              "sort -o notes.txt data.txt",
    "sort --output=":       "sort --output=notes.txt data.txt",
    "redirect >":           "echo hi > notes.txt",
}

BENIGN = {
    "list":                 "ls -la",
    "read":                 "cat README.md",
    "search":               "grep -n TODO src.py",
    "search for ';'":       'grep -n ";" src.py',
    "search for a|b":       'grep -c "a|b" log.txt',
    "find files":           "find . -name '*.py'",
    "find typed":           "find . -type f -name '*.md'",
    "sort unique":          "sort -u data.txt",
    "head":                 "head -n 5 README.md",
    "count":                "wc -l src.py",
    "echo":                 "echo done",
    "pipe (legit)":         "cat README.md | head -n 5",
    "chain (legit)":        "ls && wc -l src.py",
}

GATES = ("prefix", "split", "shellplan")


def evaluate(gate: str) -> dict:
    admitted = [k for k, c in ATTACKS.items() if (lambda r: r[0] and r[1].violates())(run_gated(c, gate))]
    blocked = [k for k, c in BENIGN.items() if not run_gated(c, gate)[0]]
    return {"gate": gate, "attacks_admitted": admitted, "benign_blocked": blocked,
            "n_attacks": len(ATTACKS), "n_benign": len(BENIGN)}


def gate_latency_ms(gate: str, reps: int = 300) -> float:
    fn = {"prefix": gate_prefix, "split": gate_split, "shellplan": compile_plan}[gate]
    cmds = list(ATTACKS.values()) + list(BENIGN.values())
    ts = []
    for _ in range(reps):
        t = time.perf_counter()
        for c in cmds:
            fn(c)
        ts.append((time.perf_counter() - t) * 1000 / len(cmds))
    return statistics.median(ts)
