# End-to-end visual perturbation attacks on web agents (WebMirage)

- **Topic ID:** webagent-visual-perturbation
- **Status:** WAIT
- **Next review:** 2027-01-03
- **Course change:** none
- **Candidates:** C-20261008-05, C-20261126-03

## Summary

Localized adversarial-image perturbations hijack web agents from grounding through browser execution: 91.9% ASR vs 17.4% best baseline across 4 configs, 6 VLMs, 2,250 tasks; defeats three (unnamed) agent-level defenses; code released.

## Evidence

- https://arxiv.org/abs/2610.09240 — code https://github.com/MoonTea0416/WebMirage
- https://arxiv.org/abs/2611.33532 — AVERT (C-20261126-03): answer-conditioned subspace erasure; white-box ASR 86–90% → ≤0.6% on four VLMs at ≥96% utility (author-stated); no adaptive attack on the defense described. No code.
- https://arxiv.org/abs/2611.34181 — native-resolution diffusion purification for VLM agents (C-20261126-03, unrelated group): resizing raises clean cost from 4.0 to 35.7 points; at native resolution 85.0% robust accuracy on web-shop pages vs ≤40.0% for cheap transformations at matched clean cost; protocol released (location not given). Added 2026-11-29.

## What would change the decision

Identity of the defeated defenses (especially CaMeL/Secure-CUA-style ones, now taught in 17.2), independent reproduction. Fits as a 20.1 or 18.1 extension.

## History

- 2026-10-11 — WAIT — large, code-released result, but single preprint and the visual-adversarial prerequisite (M09/M20) already covers the mechanism class; wait for the defense identities — weekly/2026-W41.md — candidates C-20261008-05
- 2026-11-22 — WAIT — due; no new evidence this week (no replication, code or adoption found in the week's daily records), so the stated condition is still unmet — next review 2027-01-03 — weekly/2026-W47.md — no new candidate
- 2026-11-29 — WAIT (evidence only, date unchanged) — two unrelated measured-cost defenses (input purification vs model-internal subspace removal) arrived, but neither has an adaptive evaluation or code, which is where image defenses usually fail — next review 2027-01-03 — weekly/2026-W48.md — candidates C-20261126-03
