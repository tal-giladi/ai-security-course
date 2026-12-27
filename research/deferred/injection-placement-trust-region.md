# The trust-region effect: where an injection is placed changes compliance

- **Topic ID:** injection-placement-trust-region
- **Status:** WAIT
- **Next review:** 2027-01-31
- **Course change:** none
- **Candidates:** C-20261030-06

## Summary

With content held fixed, a GPT-5.4 agent followed an unsafe instruction placed in README/TODO files about 2.6× more often than the same instruction in code or data files. Learned attackers optimize content and placement jointly.

## Evidence

- https://arxiv.org/abs/2610.38867 — Guo et al. (Bo Li, Jianfeng Gao co-authors), preprint, no code.
- https://arxiv.org/abs/2612.04309 — Multi Surface Attack (University of Florida; C item in `daily/2026-12-04.md`): requests refused in chat are executed when placed in a plan, an approval or memory. Second group on placement; read from the daily record only. Added 2026-12-27.

## What would change the decision

Code or replication. It would serve as a measurement input to 05.1 / 21.1 rather than a lesson of its own.

## History

- 2026-11-01 — WAIT — single fresh source without independent replication or adoption; promising but not yet mature enough to teach (see weekly report for the six answers) — weekly/2026-W44.md — candidates C-20261030-06
- 2026-12-27 — WAIT — due; a second group points the same way (where text sits changes compliance), but neither has code and the two setups differ — next review 2027-01-31 — weekly/2026-W52.md — candidates none (due review)
