# Statistical detection of weight exfiltration via covert token choices on a compromised inference server

- **Topic ID:** weight-exfiltration-detection
- **Status:** REJECT
- **Next review:** n/a
- **Course change:** none
- **Candidates:** C-20261009-06

## Summary

An anytime-valid e-process over prompt-level evidence, calibrated on trusted traffic, detects a compromised server that hides weight bits in sampling choices (seed-blind and seed-aware attackers), with formal false-alarm control under a calibration-transfer assumption.

## Evidence

- https://arxiv.org/abs/2610.11843 — single preprint; no quantitative results on the abstract page; no code.

## What would change the decision

Reopen on detection-rate and capacity numbers, released code, or a second group working the compromised-inference-server threat model.

## History

- 2026-10-11 — WAIT — elegant guarantee framing but no numbers yet and a niche threat model — weekly/2026-W41.md — candidates C-20261009-06
- 2026-12-06 — REJECT — eight weeks with no quantitative results, code or second group; a niche threat model; the covert-channel class itself is taught via the accepted egress topic — weekly/2026-W49.md — no new candidate
