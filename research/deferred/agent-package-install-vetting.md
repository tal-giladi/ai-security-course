# Vetting what coding agents install (dependency-tree guard at the tool boundary)

- **Topic ID:** agent-package-install-vetting
- **Status:** WAIT
- **Next review:** 2027-01-31
- **Course change:** none
- **Candidates:** C-20261217-03

## Summary

A deterministic, non-LLM guard queried before every package install an agent issues: it checks the
whole dependency tree against registry data and public advisory and malware records and returns
allow / warn / block (OWASP Agentic ASI04).

## Evidence

- https://arxiv.org/abs/2612.23238 — Alhanahnah, Boshmaf (preprint, 2026-12-14): 21 tasks, 630 runs, two models; 100% recall on risky install commands vs 12.5% and 9.1% for Claude Code auto mode on two models; 14 false alarms in 252 guarded runs (78.5% precision); median uncached check 1.25–1.42 s (author-stated). The ECMA-434 clause is the authors' proposal, not an adopted standard. Reference implementation named, not linked.

## What would change the decision

Published code or a second measurement of install-time vetting (including hallucinated-package
registration). Then an M19/M22 lab step: a pre-install hook over a toy dependency tree and a local
advisory list, measured for recall, false alarms and latency.

## History

- 2026-12-20 — WAIT — deterministic gate with recall, precision and latency stated, but a single preprint without linked code — weekly/2026-W51.md — candidates C-20261217-03
