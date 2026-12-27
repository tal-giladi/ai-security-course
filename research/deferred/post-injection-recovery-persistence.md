# Injection that survives recovery: harm placed where undo and restore cannot reach

- **Topic ID:** post-injection-recovery-persistence
- **Status:** WAIT
- **Next review:** 2027-02-07
- **Course change:** none
- **Candidates:** C-20261223-03

## Summary

Deployments answer a detected injection by clearing the conversation, undoing logged calls or restoring a snapshot. A recovery-aware attacker plants delayed or external effects that fire after the cleanup.

## Evidence

- https://arxiv.org/abs/2612.31782 — Hossain & Shayoni (AAAI 2027 workshop per the arXiv comment): 40 recovery-aware tasks on AgentDojo; full snapshot restore leaves harm for 24–34% of successful attacks; a persistence audit lowers residual harm from 47% to 38% (author-stated, no code).

## What would change the decision

Code, a second group, or a stronger defense. It would extend 16.2 or 23.1 with a "restore, then advance the clock" step.

## History

- 2026-12-27 — WAIT — adds the missing recovery step to the purple-team cycle, but it is a single workshop preprint without code, and its defense gain is modest — next review 2027-02-07 — weekly/2026-W52.md — candidates C-20261223-03
