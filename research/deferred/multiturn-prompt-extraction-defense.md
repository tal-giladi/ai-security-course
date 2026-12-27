# AdvGuard: graph-based detection of coordinated multi-turn system-prompt extraction

- **Topic ID:** multiturn-prompt-extraction-defense
- **Status:** WAIT
- **Next review:** 2027-02-14
- **Course change:** none
- **Candidates:** C-20261028-05, C-20261105-02

## Summary

AdvGuard models relationships between queries as a semantic-interaction graph classified by a GCN, with a single-prompt cold-start detector. Reported: +36% recall over the best baseline at ≤3.4% FPR, and near-zero leakage against adaptive PLeak/LeakAgent loops.

## Evidence

- https://arxiv.org/abs/2610.36295 — Nayan et al. (preprint, no code).
- ExtraHerO (C-20261105-02): hierarchical system-prompt extraction in agentic settings plus a fidelity metric critique of extraction evaluation; no numbers confirmed beyond the abstract, no code. Added 2026-11-08.
- https://arxiv.org/abs/2612.32338 — SurF-Guard: surrogate-prompt filtering plus canary leak guards for operators without access to the prompt (C item, `daily/2026-12-23.md`; not verified beyond the listing). Added 2026-12-27.

## What would change the decision

Code or replication of the very strong numbers. It would be a lab-04 extension.

## History

- 2026-11-01 — WAIT — single fresh source without independent replication or adoption; promising but not yet mature enough to teach (see weekly report for the six answers) — weekly/2026-W44.md — candidates C-20261028-05
- 2026-11-08 — WAIT — attack-side and metric preprint added; date unchanged — weekly/2026-W45.md — candidates C-20261105-02
- 2026-12-27 — WAIT — due; arXiv page re-checked 2026-12-27: AdvGuard still v1 without code; a third, different defense (SurF-Guard) appeared, but it replicates nothing — next review 2027-02-14 — weekly/2026-W52.md — candidates none (due review)
