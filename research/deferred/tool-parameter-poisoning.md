# Tool-parameter poisoning (right tool, wrong arguments)

- **Topic ID:** tool-parameter-poisoning
- **Status:** WAIT
- **Next review:** 2027-01-24
- **Course change:** none
- **Candidates:** C-20261104-05, C-20261123-02

## Summary

Injection that leaves the tool choice intact and corrupts its arguments; a defense with a measured ASR reduction and stated utility cost, on a new benchmark from the same paper.

## Evidence

- C-20261104-05 — preprint, no code or benchmark release found.
- https://arxiv.org/abs/2611.27041 — GRAFT (Dai, Sun, Zhang, Zhong, Tao; C-20261123-02): optimized tool-description mutations that steer tool-call *arguments* while evading five filter defenses and an adaptive defense (no numbers in the abstract, no code). Second, unrelated group on the argument-level variant; attack side only. Added 2026-11-29.

## What would change the decision

Benchmark/code release or replication; then a 17.1/17.2 extension (capability flow already bounds some arguments).

## History

- 2026-11-08 — WAIT — one preprint, own benchmark, no release — weekly/2026-W45.md — candidates C-20261104-05
- 2026-11-29 — WAIT (evidence only, date unchanged) — a second group shows argument-level tool-description poisoning as an optimization that evades description filters; no code or numbers yet; supports argument-level controls (taught in 17.2) over description scanning — next review 2026-12-20 — weekly/2026-W48.md — candidates C-20261123-02
- 2026-12-20 — WAIT — due; no benchmark/code release or replication — next review 2027-01-24 — weekly/2026-W51.md — candidates none (due review)
