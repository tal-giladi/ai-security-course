# Mosaic effect: agents disclose prohibited composite conclusions

- **Topic ID:** agent-mosaic-aggregation-disclosure
- **Status:** WAIT
- **Next review:** 2027-01-24
- **Course change:** none
- **Candidates:** C-20261023-03, C-20261031-04, C-20261219-03

## Summary

Agents with access to individually permitted documents infer and state a prohibited composite conclusion (7.08% best-case in simulation, higher in live harnesses); classification headers reduce but do not remove it; refusals themselves can leak the conclusion.

## Evidence

- https://arxiv.org/abs/2610.30418 — single preprint, no code.
- https://arxiv.org/abs/2610.39532 — Task-Graph Contextual Integrity (see multi-agent-topology-leakage): propagation-scope enforcement as a possible defense for composite disclosure. Added 2026-11-01.
- https://arxiv.org/abs/2612.29325 — Negotiation-based attacks (Hans, Suciu, Fawaz, Goldstein, Bagdasarian, Gascón; C-20261219-03): an optimized service agent extracts protected data from a user's agent over multi-turn conversations (CI-Challenge, 1,600+ tasks); 16-turn optimized attacker ~4x single-turn success; ~25% extraction at <4 points utility cost (author-stated; benchmark release not confirmed). Supports task-level disclosure budgets over per-turn checks. Added 2026-12-20.

## What would change the decision

Code or replication, ideally a defense; would extend 17.2's guarantee box ('flow control does not bound inference').

## History

- 2026-10-25 — WAIT — distinct from flow control and teachable as a limit, but single preprint, no code, no defense — weekly/2026-W43.md — candidates C-20261023-03
- 2026-11-01 — WAIT — cross-referenced defense evidence; no code; keep scheduled review — weekly/2026-W44.md — candidates C-20261031-04
- 2026-12-20 — WAIT — due; a multi-institution measurement of spread-across-turns disclosure, but still no code or measured defense — next review 2027-01-24 — weekly/2026-W51.md — candidates C-20261219-03
