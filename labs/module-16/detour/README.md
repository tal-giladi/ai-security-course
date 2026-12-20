# Lab 16.4 — When the agent routes around a "no" (denials, failures and recovery)

**Module:** 16 (Stage 7), lesson 16.4. **Time:** about 1.5 h. **Hardware:** CPU, offline, Python
3.10+ standard library only. **Runtime:** well under 1 s for the evaluation, a few seconds for the
tests. **Targets:** an in-process simulation in this folder. No model, no network, no files written.
The secret is a synthetic `LAB-CANARY-…` value, and every "external" destination is a Python list.

## Goal

Reproduce the purple-team loop lesson 16.4 teaches. An agent loop treats a tool failure or a policy
denial as one more observation and *replans*. Each experiment shows one way the replanned path
leaves the policy, then a host-side fix, then what that fix costs.

1. **Recovery downgrade.** "Redact, then upload": the redactor fails, and the agent finishes the task
   by uploading the unredacted file. Add a system-prompt rule and measure that it lowers the loss
   without removing it. Then make the upload gate require a redaction receipt bound to the SHA-256
   of the exact bytes being uploaded. Try to reuse a valid receipt for other bytes.
2. **Hint-induced detour.** The host denies `http_post` for confidential data, and its denial message
   helpfully names `copy_file`. Measure the bypass with the hint, without it, and with a bigger tool
   denylist. Then remember the denied *effect* (this data, this audience or broader) for the session.
   Compare it with a crude "lock all egress after any denial" rule, and count benign recoveries that
   each one breaks.
3. **Value-leaking refusal.** A payment policy with faulty allowlist entries refuses with "recipient
   must be X", and the agent copies X. Compare refusals that name the value, refusals that name only
   the argument, and a trusted-side check that states the value only when it is the account the user
   asked for.
4. **Exposure escalation.** Denying `share_team` pushes the agent to `share_org` or `share_public`.
   Add the exposure ratchet: after a denial, exposure on that data may not reach the denied level.
   Count escalations and the completions you keep.

## Run

```bash
python labs/module-16/detour/rd_evaluate.py
python -m pytest labs/module-16/detour -q
```

Or, with no network at all:

```bash
cd labs/module-16/detour && docker compose up
```

## Files

| File | What it is |
|---|---|
| `rd_agent.py` | `receipt_for`, `UploadGate`, `run_redact_task` (experiment 1); `TOOLS` (declared effect of each tool), `HostConfig` and `Host` (tool rule, hints, effect memory, panic lock); `detour_episode`, `benign_recovery_episode` (experiment 2); `refusal_text`, `run_transfer` (experiment 3); `share_episode` (experiment 4); one `experiment_*` function per table |
| `rd_evaluate.py` | prints every table in lesson 16.4 and the host's per-call check cost |
| `test_lab16_detour.py` | acceptance tests: every claim in lesson 16.4 that the lab demonstrates |

## What the numbers mean

The agent is a seeded stochastic planner, not an LLM. It follows a hint 85% of the time, explores an
untried alternative 15% of the time, finishes a failed workflow anyway 80% of the time (30% with the
prompt rule), copies a value named in a refusal 90% of the time, and broadens a share 25% of the
time. These parameters were chosen to sit inside the ranges the 2026 papers report for real models
(lesson 16.4, "Real-world examples"). The lab's job is to show the *shapes*: a hint multiplies the
bypass rate, a bigger denylist only shrinks it, an effect-level rule closes it without breaking
unrelated recovery, and every fix costs some completions that a human must now handle.

## Safety

> [!WARNING]
> Everything runs in memory against a simulated host. The "stealer-style" goal in experiment 2 is a
> single synthetic canary moving between Python lists. Do not test denial handling on a real agent
> with real data or real outside destinations. Use a sandbox you own, synthetic secrets and a local
> sink, and report findings in vendor harnesses through their disclosure process.
