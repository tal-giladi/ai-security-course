# Recursive red-team-then-align training loops (ReSI)

- **Topic ID:** automated-safety-training-loop
- **Status:** REJECT
- **Next review:** n/a
- **Course change:** none
- **Candidates:** C-20261011-02

## Summary

Each round red-teams the current model, fine-tunes on what broke it and keeps only Pareto-improving updates gated on capability retention: mean X-Teaming ASR 86.01%→31.45% across 4 dense/MoE models.

## Evidence

- https://arxiv.org/abs/2610.12233 — single preprint; no code confirmed. (Daily class B 2026-10-11; not copied into staging — reviewed here from daily/2026-10-11.md.)

## What would change the decision

Reopen only on released code plus an independent evaluation showing the loop generalises beyond the authors' four models; even then it is a model-developer topic, a short 25.1 note at most.

## History

- 2026-10-11 — WAIT — model-training-side defense, single preprint, overlaps 25.1's automated red-teaming loop — weekly/2026-W41.md — candidates C-20261011-02
- 2026-12-06 — REJECT — eight weeks without code, replication or a second group; relevance is mostly to model developers and 25.1 already teaches the automated red-teaming loop that feeds training — weekly/2026-W49.md — no new candidate
