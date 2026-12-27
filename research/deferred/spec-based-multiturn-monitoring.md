# SpecGuard: LTL-specified, automaton-compiled multi-turn jailbreak monitoring

- **Topic ID:** spec-based-multiturn-monitoring
- **Status:** WAIT
- **Next review:** 2027-02-14
- **Course change:** none
- **Candidates:** C-20261028-04

## Summary

Natural-language observations become evidence-backed propositions. Forbidden multi-turn patterns are written in LTL and compiled to automata that process the dialogue incrementally and produce a replayable witness. The method is training-free and reportedly beats open guard models at controlled FPR.

## Evidence

- https://arxiv.org/abs/2610.36258 — Li et al. (preprint, no code, numbers not given in the abstract).

## What would change the decision

Code and baseline numbers. Could become a 23.1 detection-engineering extension.

## History

- 2026-11-01 — WAIT — single fresh source without independent replication or adoption; promising but not yet mature enough to teach (see weekly report for the six answers) — weekly/2026-W44.md — candidates C-20261028-04
- 2026-12-27 — WAIT — due; arXiv page re-checked 2026-12-27: still v1, no code, no baseline numbers in the abstract — next review 2027-02-14 — weekly/2026-W52.md — candidates none (due review)
