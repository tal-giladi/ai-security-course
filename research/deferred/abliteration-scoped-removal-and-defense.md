# Scoped guardrail removal vs abliteration-resistant fine-tuning (Cleave / INSEP)

- **Topic ID:** abliteration-scoped-removal-and-defense
- **Status:** WAIT
- **Next review:** 2027-01-10
- **Course change:** none
- **Candidates:** C-20261123-03, C-20261124-03

## Summary

The next round after refusal-direction abliteration (Lab 34): an attacker removes refusal for one
category only, so behavioural spot-checks on other categories pass and static weight audits see no
rank collapse (Cleave, with a weight-coupling audit defense); a defender fine-tunes so the refusal
direction is no longer separable by a difference of means (INSEP, evaluated on harm + over-refusal +
utility). A natural paired attack/defense extension to 34.2.

## Evidence

- https://arxiv.org/abs/2611.27426 — Cleave (preprint, 2026-11-20): training-free edit of residual-writing weights; up to 99% refusal kept on other harmful categories; defense: subspace diagnostics + weight-coupling audit, 100% recall at 1% FPR (author-stated). No code; defense is the authors' own against their own attack.
- https://arxiv.org/abs/2611.28314 — INSEP (Brugere, Jiang, Mishra, Ganesh; preprint, 2026-11-20): separability penalty via LoRA; first on a composite score vs six defenses under five attacks on eight models (1B–14B) (author-stated). No code. Different group.

## What would change the decision

Code for either, or an independent evaluation of INSEP against a per-category or differently
estimated direction (the attacker's obvious next move), or of the weight-coupling audit on benign
fine-tunes.

## History

- 2026-11-29 — WAIT — a clean attack/defense pair that extends Lab 34 in the guarantee/attacker-adapts pattern, from two unrelated groups, but both preprints without code and neither tested against the other — weekly/2026-W48.md — candidates C-20261123-03, C-20261124-03
