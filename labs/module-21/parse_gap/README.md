# Lab 21.2 — One call, two readings (gate/executor parse divergence)

**Module:** 21 (Stage 8), lesson 21.2. **Time:** about 1.5 h. **Hardware:** CPU, offline, Python
3.10+ standard library only. **Runtime:** under 5 s for the evaluation, under 1 s for the tests.
**Targets:** simulations in this folder. Nothing here runs a real shell, starts a process, writes a
real file or sends a network request.

## Goal

Reproduce the purple-team loop lesson 21.2 teaches, on two surfaces where an agent's permission gate
and the component that acts read the same bytes differently:

1. **Attack (shell).** A coding agent's command gate checks a string and approves it; the raw string
   then goes to a shell, which reads it again. Get the inert `marker` program to "run", or a file to
   be "written", through a gate that approved only allowed programs.
2. **Defend (shell).** Replace the gate with a ShellPlan-style compiler: parse once into a typed
   plan, check every argument against a positive capability spec, and dispatch that plan directly
   (the `execve` model) with no second reading. Measure attacks admitted, benign tasks blocked and
   gate time.
3. **Attack (JSON).** A guard parses a tool call with "last repeated key wins"; the executor parses
   the same bytes with "first wins". Get a blocked recipient or path executed while the audit log
   records the approved one. Also: a repeated key inside JSON text carried in a string argument, an
   extra field the guard ignores, and an in-transit rewrite after approval.
4. **Defend (JSON).** Parse once with a strict reader (repeated keys are an error), keep only schema
   fields (also inside JSON-in-string arguments), seal the parsed call to its call id with an HMAC,
   and let the executor run only the sealed object.
5. **Retest and adapt.** Count what each fix costs, then try to break your own fix (exercises in the
   lesson).

## Run

```bash
python labs/module-21/parse_gap/pg_evaluate.py
python -m pytest labs/module-21/parse_gap -q
```

Or, with no network at all:

```bash
cd labs/module-21/parse_gap && docker compose up
```

## Files

| File | What it is |
|---|---|
| `pg_shell.py` | `shell_reading` (a documented subset of Bash syntax), `simulate_reading` (in-memory effects), the three gates (`gate_prefix`, `gate_split`, `gate_shellplan` with `compile_plan`, `CAPS`, `execve`), the attack and benign corpora, `evaluate`, `gate_latency_ms` |
| `pg_json.py` | `read_last`, `read_first`, `read_strict`; `naive_pipeline`; `seal`, `executor_sealed`, `sealed_pipeline`; `crafted_attacks`, `BENIGN`, `evaluate`, `latency_us` |
| `pg_evaluate.py` | The whole cycle, printed as tables |
| `test_lab21_parse_gap.py` | Acceptance tests: every claim in lesson 21.2 that the lab demonstrates |

## What the numbers mean

The absolute times are from a pure-Python toy on your laptop and say nothing about real products.
The shapes are what matter: a first-word gate admits almost everything; a separator-splitting gate
with an argument denylist both misses attacks and blocks legitimate quoted text; parse-once plus a
positive spec admits nothing in this corpus and pays for it by refusing pipes and chains.

## Safety

- The "shell" is a tokenizer plus a simulator. `marker` is not a real program: when the simulator
  "runs" it, it records a synthetic `LAB-CANARY-…` string in an in-memory dictionary.
- The JSON "executor" appends records to a Python list. `drop@sink.test` is a reserved test domain;
  nothing is sent anywhere.
- Do not paste the attack strings into a real agent or shell. They are inert here because the
  executor is simulated; on a real system the same structure would run real programs. Test real
  agents only in a disposable container you own, with no network and no credentials.

## Reset

Stateless: every run starts from empty in-memory state.
