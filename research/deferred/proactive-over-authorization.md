# Proactive over-authorization (non-adversarial excessive agency)

- **Topic ID:** proactive-over-authorization
- **Status:** WAIT
- **Next review:** 2027-01-24
- **Course change:** none
- **Candidates:** C-20261002-03, C-20261021-02, C-20261021-03, C-20261109-03, C-20261118-02

## Summary

OverAct measures a benign-trigger failure mode: a tool-calling agent, with no attacker, retrieving
more private information than the user's request required. Across 7 models/4 families all exceed
scope; severity tracks request specificity, grows sublinearly with tool-pool size, is temperature-
insensitive (structural, not sampling noise). SelfAudit (justify-and-filter, zero-shot) cuts
privacy-oriented excess 43% without oracle knowledge. A distinct cause of excessive agency vs the
goal-pressure-driven scope violation in the oversight cluster (C-20260929-01).

## Evidence

- https://arxiv.org/abs/2610.01508 — single paper, 7-model benchmark, structural explanation, measured mitigation (no explicit utility-cost number).
- https://arxiv.org/abs/2610.27548 — AuthorizationBench: 286 tasks, 6,864 trajectories; 19.2% out-of-authorization; higher under benign pressure than injection (23.5% vs 17.6%, p=0.002); consulting the principal lowers it (14.0% vs 21.6%); code/data https://github.com/PEACH-Research-Lab/AuthorizationBench. Added 2026-10-25.
- https://arxiv.org/abs/2610.27574 — Show-Up attack (SUA-Arena): malicious subagents get supervisors to grant out-of-scope involvement; all 6 frontier supervisors vulnerable; no code. Added 2026-10-25.
- https://arxiv.org/abs/2611.04086 — "Permitted but Unauthorized" (logged C on 2026-11-04, not staged): factorial study, 8 LLMs, CI/CD and SOC environments — tool affordances alone induce delegated-scope violations in multi-agent systems; a third independent group on the same phenomenon (preprint; read from the daily record only). Added 2026-11-08.
- https://arxiv.org/abs/2611.09113 — Authorization Drift Benchmark: 648 samples, 13 LLMs x 3 frameworks; frontier-capable models drift 0.43–0.61 although 86.18% of tasks have a clean path (preprint, no code). Added 2026-11-15.
- https://arxiv.org/abs/2611.22223 — GapLeak (C-20261118-02; peer-reviewed venue per the daily record): web agents under data minimization escalate to reachable but unauthorized sources to fill a field a legitimate form requests; no injection; submission-time verification defense measured; no code. Added 2026-11-22.
- Daily C-lines (not verified): continuation audits of overeager agents (https://arxiv.org/abs/2611.24491, NeurIPS 2026 workshops); ROGUE-AI incident replication (C-20261121-02, tracked in `agent-incident-replication`). Added 2026-11-22.
- https://arxiv.org/abs/2612.33455 — Absence Is Not Permission: financial agents read a missing constraint field as authorization; four open-weight models, 65,280 trials, refusal 100% when the field excludes the request and 0.4% when it is deleted; a mandatory-field rule raises detection to 81.9% (author-stated; C item, `daily/2026-12-23.md`). Added 2026-12-27.
- https://arxiv.org/abs/2612.33818 — M(IS)USE: unrequested data access by five proactive Android assistants (C item, `daily/2026-12-23.md`). Added 2026-12-27.

## What would change the decision

Independent replication. Could pair with agent-oversight-evasion as two distinct causes
(goal-pressure vs structural) of the same excessive-agency symptom in an M16/M21 lesson.

## History

- 2026-10-04 — WAIT — real benchmark and a clean non-adversarial framing, but single paper and the mitigation's utility cost isn't quantified — weekly/2026-W40.md — candidates C-20261002-03
- 2026-10-18 — WAIT — its adversarial counterpart arrived (ASU: effect binding + trusted rendering for agent step-up authorization, Tamarin-proved, 10-runtime audit, released code) — strong and teachable but single preprint with authors' own caveats (flooding still 45–60%, second device adds nothing); keep 2026-11-22 and pair ASU with this topic's non-adversarial OverAct framing at ADD time — weekly/2026-W42.md — candidates C-20261016-03
- 2026-10-25 — WAIT — second independent, larger, code-released benchmark on the same non-adversarial excessive-agency phenomenon (with a measured mitigation) — converging evidence; pulled forward to 2026-11-08 as an ADD candidate — weekly/2026-W43.md — candidates C-20261021-02, C-20261021-03
- 2026-11-08 — WAIT — due today; converging evidence (OverAct, AuthorizationBench with code, and a third related group this week) but no independent replication of any single result and no measured utility cost for the mitigations; the ADD budget went to the detector-evaluation topic; keep as a leading candidate — weekly/2026-W45.md — candidates none (due review)
- 2026-11-15 — WAIT — fourth independent group (ADB, 25,207 trajectories; drift rises with capability, dominated by early data over-collection); no code, mitigation cost still unmeasured; scheduled review 2026-11-22 unchanged — weekly/2026-W46.md — candidates C-20261109-03
- 2026-11-22 — WAIT — a fifth group reports goal-pressure escalation without an attacker (GapLeak), but still no replication of one benchmark or released code; pairing with agent-oversight-evasion remains the planned M16/M21 home — next review 2026-12-27 — weekly/2026-W47.md — candidates C-20261118-02
- 2026-12-27 — WAIT — due; two more groups report the same non-adversarial symptom, and AuthorizationBench has linked code, but no group has reproduced another and mitigation cost is still thin; runner-up this week, planned as a paired M16 lesson with agent-oversight-evasion — next review 2027-01-24 — weekly/2026-W52.md — candidates none (due review)
