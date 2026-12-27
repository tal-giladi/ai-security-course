# Self-evolving / continual-learning agents: robustness decay and misinformation absorption

- **Topic ID:** self-evolving-agent-robustness
- **Status:** WAIT
- **Next review:** 2027-02-07
- **Course change:** none
- **Candidates:** C-20261030-05, C-20261031-06, C-20261208-01

## Summary

Two code-released results: (1) personal agents that evolve skills or learn by RL from feedback become more susceptible to indirect injection, by +14.0 to +48.8pp and +3.0 to +39.3pp ASR respectively; (2) 'surprise'-driven continual learners absorb planted lies about known facts at roughly random-selection rates, and the best combined defense degrades when an attacker can plant matching sources.

## Evidence

- https://arxiv.org/abs/2610.39122 — Evolve-IPI (Xiao lab), code github.com/SaFo-Lab/Evolve-IPI (not inspected).
- https://arxiv.org/abs/2610.39840 — Metales & Grabenheinrich, code github.com/Metalesaek/sura-metales (not inspected).
- https://arxiv.org/abs/2612.07857 — EvoPrivacy (El Yagoubi, Quintero, Al Mallah; C-20261208-01): attacker-free cross-context leakage from self-learned procedures and memory notes (1.7–3.2x policy-denied releases after six generations); label-scoped artifacts filtered before ranking restore the pre-learning baseline, prompt-stated scope removes only 30–64%; preregistered; code linked but not inspected (author-stated). Added 2026-12-13.

## What would change the decision

Independent replication, or the evolving agent named. A natural future companion to 16.2 (memory) and 11.1 (poisoning).

## History

- 2026-11-01 — WAIT — single fresh source without independent replication or adoption; promising but not yet mature enough to teach (see weekly report for the six answers) — weekly/2026-W44.md — candidates C-20261030-05, C-20261031-06
- 2026-12-13 — WAIT (evidence only, date unchanged) — a third group and a measured enforcement defense; reviewed on the existing date — next review 2026-12-27 — weekly/2026-W50.md — candidates C-20261208-01
- 2026-12-27 — WAIT — due; arXiv page re-checked 2026-12-27: three groups now link code (Evolve-IPI, sura-metales, EvoPrivacy), but github.com is unreachable from this session, so no repository was inspected, and nobody has reproduced another group — next review 2027-02-07 — weekly/2026-W52.md — candidates none (due review)
