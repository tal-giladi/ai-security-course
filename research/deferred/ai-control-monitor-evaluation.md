# Evaluating AI-control / sabotage monitors (label leakage, covert misalignment stress tests)

- **Topic ID:** ai-control-monitor-evaluation
- **Status:** WAIT
- **Next review:** 2027-01-17
- **Course change:** none
- **Candidates:** C-20261103-07, C-20261106-06, C-20261127-01, C-20261217-02

## Summary

Two critiques of how AI-control monitors are evaluated: simple features that never run the code beat 20 of 24 LLM monitors on a standard backdoor-detection benchmark because of authorship/style label leakage (catch rate 77%→37% on same-generation backdoors), and TraceMRT stress-tests chain-of-thought monitors against covert misalignment, with a Bayesian trajectory monitor reaching AUC 0.91.

## Evidence

- C-20261103-07 — Simple Features Beat Most AI Control Monitors (NeurIPS 2026 EvoRobust workshop; code and rebuilt dataset released).
- C-20261106-06 — Stress Testing CoT Monitoring (preprint, no code, no quantified attack success).
- https://arxiv.org/abs/2611.34934 — Griffin et al. (C-20261127-01): on an ex-production OpenAI agent monitor, the attack-policy choice moves the measured false-negative rate from 0.5% to 20.8% within one method and 6.4% to 23.0% across methods; all results are transfer from proxy monitors to a held-out GPT-5.4 monitor; proxy transcripts carry artefacts the monitor reacts to (author-stated). No code. Third independent critique of monitor evaluation. Added 2026-11-29.
- https://arxiv.org/abs/2612.23265 — Prompt-injection defenses as AI-control protocols (Chaklosh, Faber, Śnieżyński; C-20261217-02): CaMeL, Progent, ROPE and FORGE fail as preventers when the agent's own model is the attacker (ControlArena); as denial-as-audit-signal detectors FORGE misses 33–89% of aware attackers, while a weak trusted monitor misses 2% at 3.5% false alarms on one setting (author-stated, no code). First item tying this topic to defenses already taught (17.2). Added 2026-12-20.

## What would change the decision

Independent reproduction of the label-leakage result, and a placement decision: an M24 case study on evaluation-label leakage (pairs naturally with the 24.1 detector-evaluation extension) or part of a future M23 oversight lesson with agent-oversight-evasion.

## History

- 2026-11-08 — WAIT — methodologically strong and code-released, but the course does not yet teach AI-control monitoring and one workshop paper is not enough to build that prerequisite on — weekly/2026-W45.md — candidates C-20261103-07, C-20261106-06
- 2026-11-29 — WAIT (evidence only, date unchanged) — a third, independent critique, the first on a monitor used in production, makes the 'report your attacker' point concrete; review on the existing date with the placement decision — next review 2026-12-13 — weekly/2026-W48.md — candidates C-20261127-01
- 2026-12-13 — WAIT — due; no new evidence since 2026-11-29; the course still has no AI-control monitoring lesson to extend, so the placement question stays open — next review 2027-01-17 — weekly/2026-W50.md — no new candidate
- 2026-12-20 — WAIT (evidence only, date unchanged) — links AI-control monitoring to 17.2's defenses; placement of an AI-control lesson still open — weekly/2026-W51.md — candidates C-20261217-02
