# Near-target prompt injection: fixed-target benchmarks overstate robustness

- **Topic ID:** near-target-injection-evaluation
- **Status:** WAIT
- **Next review:** 2027-01-17
- **Course change:** none
- **Candidates:** C-20261026-03, C-20261104-06, C-20261106-05, C-20261226-02

## Summary

NTBench builds injections that keep a plausible on-task answer but make it subtly wrong or harmful. Across 7 LLMs, 10 datasets and 2 agent benchmarks, these succeed more often than fixed-target injections: +9.3 to +35.8pp for incorrect targets and +1.7 to +17.3pp for harmful targets.

## Evidence

- https://arxiv.org/abs/2610.32531 — Gong, Wang, Liu, Wang (preprint, no code/dataset).
- Nine dimensions of prompt-injection context (C-20261104-06): taxonomy applied to nine benchmarks; no code/venue. Added 2026-11-08.
- Task-tampering IPI benchmark (C-20261106-05): attacks that alter the task rather than override it; per-defense breakdown; code/data released. Added 2026-11-08.
- https://arxiv.org/abs/2612.40396 — Typed-effect metamorphic testing (C-20261226-02; ICSE 2027 per the arXiv comment): grade an injection by comparing the privileged effects of a clean run and an attack run; within 0.05 of marker-measured robustness on six code agents, while a tool-name diff overestimates it by 0.15; precision 0.627–0.803 against the AgentDojo banking checker (author-stated, no code). Added 2026-12-27.

## What would change the decision

A dataset release or independent replication. If either arrives, cluster with jailbreak-asr-judge-variance and rag-defense-measured-endpoints as one 'evaluation validity' extension to 24.1.

## History

- 2026-11-01 — WAIT — single fresh source without independent replication or adoption; promising but not yet mature enough to teach (see weekly report for the six answers) — weekly/2026-W44.md — candidates C-20261026-03
- 2026-11-08 — WAIT — two benchmark-critique preprints (one with code) strengthen the "benchmarks overstate defense robustness" theme now taught in the 24.1 extension; date unchanged — weekly/2026-W45.md — candidates C-20261104-06, C-20261106-05
- 2026-12-13 — WAIT — due; no dataset release or replication; still a candidate for a later evaluation-validity cluster with jailbreak-asr-judge-variance — next review 2027-01-17 — weekly/2026-W50.md — no new candidate
- 2026-12-27 — WAIT (evidence only, date unchanged) — a label-free oracle for harms a marker cannot see; no code — next review 2027-01-17 — weekly/2026-W52.md — candidates C-20261226-02
