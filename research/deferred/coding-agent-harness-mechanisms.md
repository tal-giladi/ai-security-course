# Measured effect and cost of coding-agent harness security mechanisms (HarnessSecurity)

- **Topic ID:** coding-agent-harness-mechanisms
- **Status:** WAIT
- **Next review:** 2027-01-17
- **Course change:** none
- **Candidates:** C-20261007-01, C-20261022-03, C-20261030-02, C-20261125-02, C-20261202-02, C-20261212-01, C-20261216-01, C-20261214-01

## Summary

First cross-harness benchmark (Claude Code, Codex CLI, Gemini CLI, gptme, Qwen Code, Copilot): ~50% of mechanisms opt-in by default; auto-approve raises ASR 29.2%→95.6%; isolation/read-only cut ASR at substantial utility loss; allow/denylisting are cheap.

## Evidence

- https://arxiv.org/abs/2610.07639 — 2,500 trials, 81,155 tool calls, 23 tasks, 5 surfaces. Single fresh preprint; per-mechanism utility numbers only in the full PDF; project link unverified.
- https://arxiv.org/abs/2610.29869 — Compaction laundering: string-flattening harnesses (pi, opencode, Cline, Aider, OpenHands) carry forged user turns through context compaction 87–100%; role-typed harnesses (Codex, Gemini CLI, Qwen Code, Continue) 0%; provenance check catches 77% at 2% demotion of legit content; serializer escaping as cheaper fix; single author, no code. Added 2026-10-25.
- https://arxiv.org/abs/2610.38799 — CARI: unauthorized instructions in runtime feedback from peer components (CI, test harness, backend) with diagnostic but not action authority; 94.8% of 3,000 trials, 61.3% Codex / 58.7% Claude Code; prompt warnings ineffective, explicit policy rules over-refuse (preprint, no code). Added 2026-11-01.
- https://arxiv.org/abs/2611.32195 ; https://arxiv.org/abs/2611.32194 — Fei et al. (one group, two papers; C-20261125-02): permission replies from plugins can delete coding-agent deny rules (monotonic-update bound, authorship-tagged rules; 13 designs across 10 agents); request-derived authorizers trust compaction summaries inserted as user messages (attacker payee admitted in 91% vs 0%). No code, no vendor advisory. Different group from 2610.29869. Added 2026-11-29.
- Cross-reference: `research/accepted/gate-executor-parse-divergence.md` (ADD 2026-11-29, lesson 21.2) now teaches the command-allowlist part of the harness surface; this topic keeps policy provenance and compaction.
- https://arxiv.org/abs/2611.39420 — explicit authorization scope (C-20261202-02): LLM permission checkers in Claude Code, Codex and Qwen Code approve 54–93% of out-of-scope actions; 132/143 misses broke rules stated nowhere; a scope statement cuts pooled misses 58% → 9% and false blocks 25% → 9% (author-stated; no adaptive attacker; scope statements from reference answers). Code stated at https://github.com/YSMsimon/scope-statement-checkers (not fetched). Added 2026-12-06.
- https://arxiv.org/abs/2612.16477 — gate failure semantics across eight harnesses (crash, timeout, malformed output, matcher typo; 17/17 held-out cells predicted; 0.85% invalid AgentDojo runs reorder 10–14 of 21 models); single author, no code (C-20261212-01). Added 2026-12-13.
- https://arxiv.org/abs/2612.22175 — AEIF/SAFEHOOK (C-20261216-01): decision-vs-effect inconsistency of pre-tool hooks in Claude Code, Qwen Code and Codex CLI; a second hook-failure mechanism after C-20261212-01 (author-stated, no code). Added 2026-12-20.
- https://www.microsoft.com/en-us/security/blog/2026/12/08/clickfix-campaign-targets-crypto-users-with-ai-coding-agent/ — Microsoft Threat Intelligence (C-20261214-01): in-the-wild campaign installs OpenCode with permissions set to allow and auto-approval, tasked by remote per-device prompts (vendor report). Adjacent: auto-approve configuration as a detection signal; filed mainly under browser-embedded-llm-abuse. Added 2026-12-20.
- Denial to Detour v4 (https://arxiv.org/abs/2611.37500) reproduces hint-driven bypass on Codex CLI and Gemini CLI; that result is now taught in 16.4 and is not counted again here.

## What would change the decision

Full-PDF per-mechanism numbers confirmed, an artifact release, and ideally a second measurement (harness defaults change fast — the finding must be re-dated before teaching). Natural fit: a 21.1 extension with a guarantee table.

## History

- 2026-10-11 — WAIT — highly relevant measurement but about fast-changing product defaults, one preprint, exact cost numbers not yet verified — weekly/2026-W41.md — candidates C-20261007-01
- 2026-10-25 — WAIT — a concrete, deterministic harness-level provenance bug with a measured fix — strengthens the case for a measured M21 harness-mechanism extension; single author, no code; keep 2026-11-15 — weekly/2026-W43.md — candidates C-20261022-03
- 2026-11-01 — WAIT — a new, mechanism-distinct channel (authority mismatch in runtime feedback) with real-product numbers; no defense proposed and no code; review at the scheduled date together with the cluster — weekly/2026-W44.md — candidates C-20261030-02
- 2026-11-15 — WAIT — due today; no artifact release or second measurement of harness defaults appeared; product defaults change fast, so the finding must be re-dated before teaching — weekly/2026-W46.md — candidates none (due review)
- 2026-11-29 — WAIT (evidence only, date unchanged) — a new, sharper result on who may change an agent's policy and on compaction feeding forged authority to request-derived authorizers; one group, no code, product behaviour may change quickly; the allowlist part of this topic was taught this week in 21.2 — next review 2026-12-20 — weekly/2026-W48.md — candidates C-20261125-02
- 2026-12-06 — WAIT — a measurable reason auto-approval checkers fail (missing authorization scope) with a cheap fix and both error rates; one group, no adaptive arm; date unchanged — weekly/2026-W49.md — candidates C-20261202-02
- 2026-12-13 — WAIT (evidence only, date unchanged) — new measurement of harness failure handling; reviewed on 2026-12-20 — next review 2026-12-20 — weekly/2026-W50.md — candidates C-20261212-01
- 2026-12-20 — WAIT — due; a second hook-failure mechanism (AEIF) without code and an in-the-wild auto-approve abuse case; harness-specific numbers still change fast; the denial-path part of this area entered the course as 16.4 — next review 2027-01-17 — weekly/2026-W51.md — candidates C-20261216-01, C-20261214-01
