# Certified recall thresholds for injection detectors (Learn then Test)

- **Topic ID:** certified-detector-thresholds
- **Status:** WAIT
- **Next review:** 2027-01-24
- **Course change:** none
- **Candidates:** C-20261216-04

## Summary

Detector thresholds picked empirically often miss their recall target after deployment. A
distribution-free Learn-then-Test threshold bounds the miss rate with high probability, including
for two-stage cheap-then-full screening, shown on visual prompt-injection detection.

## Evidence

- https://arxiv.org/abs/2612.19168 — Javadli, Zimina, Javadov (preprint, 2026-12-09): empirical thresholds miss the recall target in nearly a third of resampled splits (up to two-thirds for cheaper procedures), certified thresholds almost never; low-resolution pre-screening cuts cost by up to a quarter without weakening the guarantee (author-stated). Code, prompts and outputs in arXiv ancillary files (listed, not downloaded or run).

## What would change the decision

A second group applying certified thresholds to injection or jailbreak detectors, or a review that
opens a module-20 / 24.1 detector-evaluation extension; the method (Learn then Test) itself is
established conformal-risk-control statistics, so a lab could be built from it once the placement is
decided.

## History

- 2026-12-20 — WAIT — highly teachable (turns threshold choice into a stated miss-rate bound) with released artefacts, but a single, ten-day-old preprint; the budget went to 16.4 — weekly/2026-W51.md — candidates C-20261216-04
