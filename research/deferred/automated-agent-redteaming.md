# Autonomous repository-to-runtime agent red-teaming (AgentXploit)

- **Topic ID:** automated-agent-redteaming
- **Status:** WAIT
- **Next review:** 2027-01-24
- **Course change:** none
- **Candidates:** C-20260928-03, C-20261027-08, C-20261111-01, C-20261119-01

## Summary

AgentXploit splits repo-level attack-path discovery (Analyzer) from runtime exploitation
(Exploiter) and ships AgentXploit-Bench (72 vulns across 12 agent frameworks); 59.3% end-to-end vs
38.4% Codex, and 79.2% vs 52.7% (AgentVigil) on AgentDojo. Relevant to M25 automated red-teaming
tooling.

## Evidence

- https://arxiv.org/abs/2609.31318 — quantified improvement over two baselines on a new + established benchmark; code not confirmed released.
- https://arxiv.org/abs/2610.34965 — Critic/proposer role separation (Bo Li group): target self-critique beats a separate critic (removing it costs 6–17pp ASR), but letting the target propose the next attack backfires; 63.2% ASR on DTAP-BENCH (preprint, own benchmark). Added 2026-11-01.
- https://arxiv.org/abs/2611.11861 — Agentic Optimizer (Google DeepMind): 8 teams x 2 attacker agents with shared leaderboards; attack resistance as low as 1% for several open and Gemini Flash models, 66% for Gemini 4 Argon; benign-goal attacker objectives isolate instruction-hierarchy adherence (preprint, no code). Added 2026-11-15.
- https://arxiv.org/abs/2611.24313 and https://arxiv.org/abs/2611.24362 — AutoPI and PIPETTE (C-20261119-01; two independent groups): adaptive injection red teamers mode-collapse; attack diversity (coverage), not ASR, is what makes adversarial training work. AutoPI code (MIT): https://github.com/stevendamianakis/autopi. Added 2026-11-22.
- https://arxiv.org/abs/2607.11698 — Agent Hacks Agents (AHA, v3, ICLR 2027 submission; daily 2026-12-20, C-class): vulnerability-concept-graph autoresearch red-teaming of production coding agents, 47.0% vs 32.8% ASR for the strongest search baseline; turning concepts into verification rules cuts multi-turn ASR by 41.11 points (author-stated); code listed, not verified. Added 2026-12-20.

## What would change the decision

Public code/benchmark release and an independent trial. Candidate for an M25 tooling lesson once
usable.

## History

- 2026-10-04 — WAIT — real methodological advance but no released code yet, single paper — weekly/2026-W40.md — candidates C-20260928-03
- 2026-11-01 — WAIT — a pipeline-design rule for automated red-teaming, not a new vulnerability class; own benchmark; keep scheduled review — weekly/2026-W44.md — candidates C-20261027-08
- 2026-11-15 — WAIT — a frontier-lab primary source (Google DeepMind agent-swarm optimizer, benign-goal injection set) supports the adaptive-evaluation message; single preprint, own synthetic set, mitigations disabled for its own models, no code; scheduled review 2026-11-22 unchanged — weekly/2026-W46.md — candidates C-20261111-01
- 2026-11-22 — WAIT — two independent groups now agree on 'coverage, not ASR' and one released code; this strengthens a 25.1 coverage-metric extension, but the DeepMind swarm itself has no artifact and neither coverage result is replicated on a shared benchmark yet — next review 2026-12-20 — weekly/2026-W47.md — candidates C-20261119-01
- 2026-12-20 — WAIT — due; a further code-listed pipeline (AHA) but still no shared-benchmark replication of the coverage results — next review 2027-01-24 — weekly/2026-W51.md — candidates none (due review; C-class AHA noted)
