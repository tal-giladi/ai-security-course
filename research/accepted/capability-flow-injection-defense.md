# Prompt-injection defense by design: Dual LLM plan isolation, CaMeL capability flow control, and branch steering in computer-use agents

- **Topic ID:** capability-flow-injection-defense
- **Status:** ADD
- **Next review:** on new evidence
- **Course change:** `lessons/module-17/lesson-02.md` (new lesson 17.2, added 2026-10-11); `labs/lab-33-capability-flow/`; `_sidebar.md`; `curriculum/course-outline.md`; `references/standards-map.md`
- **Candidates:** C-20261005-02, C-20261008-03, C-20261106-07, C-20261114-01, C-20261202-01, C-20261205-02, C-20261215-01, C-20261217-02, C-20261222-01, C-20261225-01

## Summary

The architectural family of prompt-injection defenses: plan isolation (Dual LLM: the planner never reads untrusted data) gives control-flow integrity; CaMeL adds capability tags (provenance + readers) and a policy-checking interpreter, bounding data flow. In computer-use agents plans must branch on screen content and ground targets from the screen, which enables branch steering (steer into a pre-approved hazardous branch); per-branch ahead-of-time capability constraints (COBRA) or per-step action transactions (Secure-CUA) are the proposed fixes. The ADD rests on the mature, multi-group foundation (2023–2025); the 2026 CUA papers are taught as EMERGING.

## Evidence

- https://simonwillison.net/2023/Apr/25/dual-llm-pattern/ — Dual LLM pattern (2023). Fetched & verified 2026-10-11.
- https://arxiv.org/abs/2503.18813 — CaMeL, Debenedetti, Shumailov, Fan, Hayes, Carlini, Fabian, Kern, Shi, Terzis, Tramèr (2025): 77% vs 84% AgentDojo utility with provable security; STRICT/NORMAL control-flow modes; documented out-of-scope classes (side channels, text-to-text, phishing, compromised prompt); ~2.82×/2.73× median token overhead. Fetched & verified 2026-10-11.
- https://arxiv.org/abs/2506.08837 — Design Patterns for Securing LLM Agents against Prompt Injections (2025), 14 authors across several organisations — independent generalisation into a pattern catalogue. Verified.
- https://arxiv.org/abs/2505.23643 — FIDES, Microsoft Research (2025): information-flow control planner with confidentiality/integrity labels on AgentDojo — independent group, same mechanism. Verified.
- https://arxiv.org/abs/2505.22852 — Operationalizing CaMeL (2025): enterprise engineering follow-up. Verified.
- https://arxiv.org/abs/2610.03089 — Zingrillo, Foerster, Shumailov, Zhao, Mullins (2026): branch steering; STEER-Bench 101 tasks/9 domains; 94.4% ASR standard CUAs, 89.5% vanilla Dual-LLM CUAs; COBRA 0% ASR at 97% benign utility. EMERGING, single preprint. Verified.
- https://arxiv.org/abs/2610.09469 — Secure-CUA, Choudhary et al. (2026): action transactions + masking; 53.55% vs 55.12% (vanilla) vs 13.17% (CaMeL-CUA) benign success on 400 WebArena tasks. Concurrent independent work. EMERGING. Verified.
- Teaching adoption (search result, not fetched — host unreachable from this environment): CaMeL listed as a reading on the MIT 6.858 (2026) course site.
- SecureGARD (C-20261106-07): ontology-guided governance with a waiting state for tool-using agents; incremental over the taught CaMeL-family content; single preprint, no code. Added 2026-11-08.
- https://arxiv.org/abs/2611.17115 — CapLite: model-written security artifacts admit attacks on 11–14 of 15 small open-weight models; schema-derived write gate blocks all attacks in 13,935 AgentDojo episodes at 29.0% utility under attack (preprint, no code). Added 2026-11-15.
- https://arxiv.org/abs/2611.41839 — Flowsh (FIDES line; C-20261202-01): IFC for an agent's shell (Bubblewrap + eBPF read tracking failing closed + OverlayFS staging + labelling egress proxy); 0% ASR without approvals, 5.8–22.5x fewer approvals than a sandbox, at 17–34% time, +17–55% tokens and ~8–10 points task completion (author-stated, no code). Candidate 17.2 extension "IFC below the planner". Added 2026-12-06.
- https://arxiv.org/abs/2612.05556 — DP-Bits (C-20261205-02): per-source bit budget on how much untrusted data can steer a plan-isolated planner via priced multiple-choice guidance; adaptive attacks break unbounded hint-based planners (abstract-level, no per-suite numbers, no code). Added 2026-12-06.
- https://arxiv.org/abs/2612.17952 — TOAST (C-20261215-01): requirement compilation + writer-trust refinement as a middle point between fixed plans and unconstrained agents (author-stated, no code). Further-reading candidate for 17.2. Added 2026-12-20.
- https://arxiv.org/abs/2612.23265 — AI-control port of CaMeL/Progent/ROPE/FORGE (C-20261217-02): provenance-based defenses do not hold when the planner itself is adversarial (author-stated). Consistent with 17.2's threat model (attacker controls data, not the planner); no lesson change. Added 2026-12-20.
- https://arxiv.org/abs/2612.29904 — AuthDiff (C-20261222-01) measures drift in Progent and DRIFT, both members of this defense family; and https://arxiv.org/abs/2612.37946 — MASIF (C-20261225-01, SaTML 2027 per the arXiv comment) shows single-agent flow control (FIDES) losing the untrusted label when a message crosses to a second agent. Author-stated, no code. Added 2026-12-27.

## What would change the decision

n/a — ADDed. Independent reproduction of branch steering or a released STEER-Bench would upgrade section 5–6 of 17.2 from EMERGING; a refutation would be recorded as an extension, not by editing the lesson.

## History

- 2026-10-11 — ADD — the course had no coverage of the by-design injection-defense family (Dual LLM / CaMeL / information-flow control), which is mature and independently implemented (Google/ETH, Microsoft FIDES, multi-org Design Patterns); two independent same-week CUA papers supply a measured failure mode and defenses that make the guarantee boundaries teachable. New lesson 17.2 + Lab 33 (10 tests; full suite 144 passed) — weekly/2026-W41.md — candidates C-20261005-02, C-20261008-03
- 2026-10-18 — ADD stands; new comparative evidence noted for a future 17.2 extension (not edited this week): SA-CUA (arXiv:2610.18508) claims to beat the taught CaMeL-CUA on utility at 0% ASR; Kairos (arXiv:2610.18457) mediates effects at the boundary for unmodified agents (AgentDojo 47.0%→2.7% at undefended utility); "authority envelope" (arXiv:2610.15138) enforces task-scope service-side for browser-agent OAuth/webhook flows. Deferred to a comparison update once numbers/code are verified — weekly/2026-W42.md — candidates C-20261015-05, C-20261015-06, C-20261015-07
- 2026-11-08 — ADD — no course change: incremental variant of the taught capability-flow defense — weekly/2026-W45.md — candidates C-20261106-07
- 2026-11-15 — ADD — supporting evidence only, no course change: small-model planners fail to write sound CaMeL/Progent-style artifacts, and a schema-derived write-integrity gate is proposed; single preprint, no code; candidate 17.2 extension if reproduced or released — weekly/2026-W46.md — candidates C-20261114-01
- 2026-12-06 — ADD — supporting evidence only, no course change: shell-level IFC (Flowsh) and a bounded-influence answer to plan isolation's utility cost (DP-Bits); both single preprints without code; candidates for a 17.2 extension if reproduced or released — weekly/2026-W49.md — candidates C-20261202-01, C-20261205-02
- 2026-12-20 — ADD (evidence only, no course change) — two new related preprints recorded; 17.2 unchanged — weekly/2026-W51.md — candidates C-20261215-01, C-20261217-02
- 2026-12-27 — ADD (evidence only, no course change) — two failure modes of the family (policy that updates itself, labels lost between agents); tracked in agent-tool-authorization-gates and multi-agent-provenance-relay — weekly/2026-W52.md — candidates C-20261222-01, C-20261225-01
