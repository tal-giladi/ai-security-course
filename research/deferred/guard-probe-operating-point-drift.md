# Guardrail probes change operating point when the backbone model is updated

- **Topic ID:** guard-probe-operating-point-drift
- **Status:** WAIT
- **Next review:** 2027-01-17
- **Course change:** none
- **Candidates:** C-20261117-01, C-20261223-01

## Summary

A frozen guard/probe keeps its AUC across backbone updates while its false-positive rate at the shipped threshold drifts by up to 15x; the fix is recalibrating the threshold per backbone version.

## Evidence

- https://arxiv.org/abs/2611.19216 — single preprint, two authors; code link unconfirmed.
- https://arxiv.org/abs/2612.31553 — Mahmoudi & Liu (C-20261223-01): a second group shows shipped false-positive targets failing after deployment (pooled 1% thresholds block 35–66% of unseen role-play prompts; one guard drifts from 5% to 54% FPR over three quarters); label-free recalibration holds the target in 960 settings (author-stated). The abstract says code is public, but no link is given. Added 2026-12-27.

## What would change the decision

Confirmed code, or a second group showing AUC-stable / FPR-drift on deployed guard classifiers. Would be a short 24.1 or 23.1 extension (re-measure FPR at the threshold after every model update).

## History

- 2026-11-22 — WAIT — methodologically important and cheap to teach, but single preprint with unconfirmed code; 23.1/24.1 already teach operating-point evaluation, so the delta is small — weekly/2026-W47.md — candidates C-20261117-01
- 2026-12-27 — WAIT (evidence only, date unchanged) — the "second group" half of the condition is met; the code link is still missing; review together with certified-detector-thresholds — next review 2027-01-17 — weekly/2026-W52.md — candidates C-20261223-01
