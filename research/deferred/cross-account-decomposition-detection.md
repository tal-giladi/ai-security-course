# Cross-account split-task misuse detection (rare semantic tag pairs across unlinked accounts)

- **Topic ID:** cross-account-decomposition-detection
- **Status:** WAIT
- **Next review:** 2027-01-31
- **Course change:** none
- **Candidates:** C-20261215-03

## Summary

A provider-side, population-level detector for decomposition attacks spread across unlinked accounts:
tag each request by meaning (topic cluster plus a rare word) and alert when several distinct accounts
share a rare tag pair within a time window. It detects coordination, not harm, so benign coordinated
tasks fire too; long padding evades it.

## Evidence

- https://arxiv.org/abs/2612.17753 — Aqrawi, Abbasi (preprint, 2026-12-10): 190,876 WildChat requests with 62 planted harmful and 59 harmless split tasks; 87% of harmful tasks caught (81% at 34x traffic) vs 19–39% for a per-request guard; fires on 97% of harmless coordinated tasks; 29 pre-registered verdicts reported, 13 failed (author-stated, no code).

## What would change the decision

A second group or a provider report of cross-account decomposition detection in production, or code
with the planted-task set. Then an M23 detection-engineering exercise (rare co-occurrence across
identities, benign-coordination false positives, padding adaptation).

## History

- 2026-12-20 — WAIT — new population-level detection idea with an honest false-positive structure, but one preprint on planted tasks without code — weekly/2026-W51.md — candidates C-20261215-03
