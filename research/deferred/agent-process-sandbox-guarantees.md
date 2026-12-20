# Agent process-sandbox guarantees (seccomp user-notification TOCTOU, supervisor-side effects)

- **Topic ID:** agent-process-sandbox-guarantees
- **Status:** WAIT
- **Next review:** 2027-01-31
- **Course change:** none
- **Candidates:** C-20261216-03

## Summary

An unprivileged sandbox for self-evolving agents (Landlock + seccomp with staged writes + proxy-side
credential injection) that closes the seccomp user-notification check-then-continue race by deciding
on its own copy of the arguments and performing connects and opens on the worker's behalf.

## Evidence

- https://arxiv.org/abs/2612.20339 — SBX (Zheng, Zhang, Wang; preprint, 2026-12-13): a check-then-continue baseline let 25,108/100,000 racing connections and 2,237/9,000 racing execs through; SBX blocked every tested thread-based attack; median start 1.62 ms vs 191 ms for Docker (author-stated, no code). The race itself is a documented property of seccomp user notification.

## What would change the decision

Code or a second source on agent sandboxes that measures the same race. Then a guarantee-box note in
17.1 (supervisor TOCTOU) and possibly a pure-Python check-then-use race exercise.

## History

- 2026-12-20 — WAIT — a concrete OS-level inspect-vs-use race with numbers, bridging M13 TOCTOU and 17.1; single preprint, no code — weekly/2026-W51.md — candidates C-20261216-03
