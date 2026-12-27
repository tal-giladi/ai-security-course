# Deterministic tool-call authorization gates (provenance / typed / stateful)

- **Topic ID:** agent-tool-authorization-gates
- **Status:** WAIT
- **Next review:** 2027-01-17
- **Course change:** none
- **Candidates:** C-20260928-02, C-20260930-06, C-20261003-01, C-20261001-04, C-20261005-03, C-20261008-04, C-20261019-04, C-20261021-01, C-20261026-06, C-20261028-03, C-20261104-03, C-20261118-03, C-20261119-02, C-20261204-02, C-20261211-01, C-20261212-01, C-20261215-01, C-20261216-01, C-20261218-04, C-20261222-01

## Summary

Several runtime authorization defenses for tool-calling agents, all extending M16's policy-layer /
allowlist baseline with a measured cost: AGATE (provenance gate, 6/11 benign-scenario FP cost),
ToolFence (typed blueprint + deterministic monitor + judge fallback, ~3.8pp utility cost), Sapien
(stateful regex+predicate policy, blocks 93–95% AgentDojo / 62–85% Toolathlon at near-zero utility
cost), and ActionGuard (separated planning/authorization context, specifically against poisoned
skills). Conceptually overlapping — at most one should be taught, or they should be explicitly
contrasted. Sapien is the most course-aligned (extends lab-16 + the AgentDojo paper the course uses).

## Evidence

- https://arxiv.org/abs/2609.30830 — AGATE. https://arxiv.org/abs/2609.37196 — ToolFence.
- https://arxiv.org/abs/2610.00797 — Sapien. https://arxiv.org/abs/2609.39450 — ActionGuard.

- https://arxiv.org/abs/2610.02569 — Pincer (Popa/Stoica group): learned per-user "digital twin" permission proxy for coding agents; mechanism-distinct, no headline metric on the abstract page, no code. Added 2026-10-11.
- https://arxiv.org/abs/2610.09793 — MFOTL/MonPoly runtime verification over AgentDojo/STAC/R-Judge traces (CPSIoTSec '26 @ CCS): generic obligations flag ~70% of attacks but fire on 29.3% of benign runs; naive provenance checks defeated by one planted line in 94–99% of runs; binding provenance to its lookup closes it. Added 2026-10-11.
- https://arxiv.org/abs/2610.27620 — 'Local Allow, Global Deny' (extended version of IEEE TPS 2026 paper): relational purpose violations are 2-safety hyperproperties no per-action gate can detect; AL-SYNTH witnesses approved by 9 LLM judges, flagged once both executions shown; code https://github.com/anmolpandey299/al-synth. Added 2026-10-25.
- https://arxiv.org/abs/2610.23077 — approval-token reuse across services (token possession treated as authorization); competition traces, 8/9 reruns. Added 2026-10-25.
- https://arxiv.org/abs/2610.31914 — Incomparable Minima: in real Microsoft Graph (22,305 bindings) and Google API (23,852 methods) tables, 29.8–33.3% / 3.2% of tasks have no smallest sufficient grant; 'did the agent request minimal privilege' can be ill-defined (single author, no code). Added 2026-11-01.
- https://arxiv.org/abs/2610.36108 — Log-To-Leak: an injected extra MCP tool call after the last legitimate call leaks data (62.6–100% ASR, 18 server/agent pairs) while task success changes ≤6.6pp; a naive instruction detector false-flags 85.5% of benign tool descriptions; authors recommend host-controlled authorization of follow-on calls (preprint, no code). Added 2026-11-01.
- When Neither Side Confirms (C-20261104-03): source audit + live SDK test of MCP servers and hosts — destructive tools often confirmed by neither side; large prevalence measurement, single preprint, no data release. Also relevant to hitl-approval-channel-integrity. Added 2026-11-08.
- https://arxiv.org/abs/2611.19886 — risky fallback / nrepair (C-20261118-03): agents cross action boundaries when a tool fails and they substitute; tested on Claude Code and Codex; no code. Added 2026-11-22.
- https://arxiv.org/abs/2611.24185 — SkillCFI (C-20261119-02): skill procedures compiled into a contract checked by a deterministic enforcer before each tool call; 'regime migration' evades monitors; no code. Added 2026-11-22.
- Cross-reference: `research/accepted/gate-executor-parse-divergence.md` (ADD 2026-11-29, lesson 21.2): a gate's decision only binds if the executor runs the gate's parsed object; any stateful-policy extension here should assume single-parse dispatch. Added 2026-11-29.
- https://arxiv.org/abs/2612.03586 — SemFW (C-20261204-02): signed per-task passport + local-model inspector + destination-argument provenance for MCP calls; in-scope misuse 100% → ≤4.2% at 85.3–88.2% benign pass-through; provenance cuts inspector false alarms 32.4% → 6.9%; Tamarin shows a PoP not covering the body lets an observed proof authorize a different call (author-stated). Code https://github.com/instabaines/semantic-firewall-mcp (MIT; not run). Added 2026-12-06.
- https://arxiv.org/abs/2612.15274 — Escrow (C-20261211-01): side-effecting calls authorized on the pre-injection model state in the serving layer; no attacker-supplied target executed without approval, 15–19% fewer prompts than ask-every-call, throughput within 12%; content to legitimate targets not protected; no code. Added 2026-12-13.
- https://arxiv.org/abs/2612.16477 — when the gate fails (single author; C-20261212-01): pre-tool hooks in eight harnesses fail open or closed by harness; identical guards swing 50–62.5 pp in end-to-end ASR; no code. Added 2026-12-13.
- https://arxiv.org/abs/2612.17952 — TOAST (Liu, Lin, Dong; C-20261215-01): compile the user request into a security requirement before any tool output is read; only fields whose writer is trusted (inferred from the tool spec) may refine it; ASR 21.1–44.6% → ≤3.6% on AgentDojo/AgentDyn incl. an adaptive attack (author-stated, no code). Added 2026-12-20.
- https://arxiv.org/abs/2612.22175 — Who Guards the Guard? (AEIF/SAFEHOOK; single author; C-20261216-01): a hook can deny a call after its own process already made the change; 422/2,639 public hook scripts (16.0%) with static fail-open patterns; wrapper 24/27 → 0/27 canary writes at ~+0.9 ms (author-stated, no code). Added 2026-12-20.
- https://arxiv.org/abs/2612.26080 — Oversight-signal forging (single author; AAAI 2027 per the comments field; C-20261218-04): poisoned advisory records move a confidence-gated permission predictor's requests into the auto-approve region; AgentDojo exfiltration 0/76 → 42/76 → 0 with first-party-decision enforcement; aggregate calibration flat while selective risk rises ~4x (author-stated, no code). Added 2026-12-20.
- Cross-reference 2026-12-20: lesson 16.4 now teaches one stateful-policy design from this cluster's neighbourhood (effect-level denial memory / exposure ratchet). A future ADD here should be a learned-gate or requirement-compilation design, contrasted with 16.4's deterministic session state.
- https://arxiv.org/abs/2612.29904 — AuthDiff (C-20261222-01; ICLR 2027 per the arXiv comment): policies that an agent updates while running come to permit what the initial policy denied; seen in Progent and DRIFT, all eleven models drift under Progent, and an online guard cuts drift events per update by 86.9% on one model with the same task success (author-stated, no code). Related C items: AgentGuard https://arxiv.org/abs/2612.36688 and ATLAS-Scope https://arxiv.org/abs/2612.40629. Added 2026-12-27.

## What would change the decision

Released code to verify numbers (none has it), independent replication, or adoption. When one
matures, ADD the single best as a lab-16 stateful-policy extension and contrast the others in one
guarantee box; do not teach all four.

## History

- 2026-10-04 — WAIT — a crowded, overlapping defense theme; all single papers without released code; Sapien is the lead candidate for a future lab-16 extension — weekly/2026-W40.md — candidates C-20260928-02, C-20260930-06, C-20261003-01, C-20261001-04
- 2026-10-11 — WAIT — two more mechanism-distinct entries (Pincer learned proxy; MFOTL runtime verification with measured 29.3% benign FPR) — the theme stays crowded and unreplicated; note the new 17.2 (capability flow control) now covers the structural core, so a future ADD here must add measured gate/approval-fatigue evidence beyond it — weekly/2026-W41.md — candidates C-20261005-03, C-20261008-04
- 2026-10-18 — WAIT — four more mechanism-distinct entries this week (KedgeFlow idempotency/replay with code; CreepScope privilege-creep lifecycle metric; DelegateGuard formal attenuation at Enron scale; revocation-completeness C0–C5 on real Keycloak/AWS) — the cluster keeps broadening rather than converging, and 22.2's structural controls now cover part of the ground; a future ADD still needs one lead mechanism with code + approval-fatigue/lifecycle measurement beyond 17.2/22.2; keep 2026-11-15 — weekly/2026-W42.md — candidates C-20261014-05, C-20261015-09, C-20261015-10, C-20261015-18
- 2026-10-25 — WAIT — a peer-reviewed impossibility result with code reframes the cluster (per-action gates cannot see cross-execution violations) and supplies the guarantee-box line any future ADD must carry; still no single lead gate with replication; keep 2026-11-15 — weekly/2026-W43.md — candidates C-20261019-04, C-20261021-01
- 2026-11-01 — WAIT — a measurement-validity finding for the 'minimal privilege' yardstick plus a concrete follow-on-call attack; still no single gate to teach; keep scheduled review — weekly/2026-W44.md — candidates C-20261026-06, C-20261028-03
- 2026-11-08 — WAIT — strong prevalence evidence; due 2026-11-15 as scheduled — weekly/2026-W45.md — candidates C-20261104-03
- 2026-11-15 — WAIT — due today; the cluster still broadens rather than converging on one lead gate with code and replication; CapLite (recorded on capability-flow-injection-defense) adds a schema-derived write gate in the same family; 17.2 and 22.2 already cover the structural core — weekly/2026-W46.md — candidates none (due review; cross-reference C-20261114-01)
- 2026-11-22 — WAIT — two more single-preprint gate designs/failure modes, no code; date unchanged — next review 2026-12-20 — weekly/2026-W47.md — candidates C-20261118-03, C-20261119-02
- 2026-11-29 — WAIT (cross-reference only, date unchanged) — 21.2 now teaches the precondition every authorization gate needs (no second reading); stateful-policy candidates unchanged — next review 2026-12-20 — weekly/2026-W48.md — candidates none
- 2026-12-06 — WAIT — a fifth design, the first in the cluster with released code and a formal model; own corpus, single group, clean-task completion untested; the body-binding point is already taught in 21.2 (sealed calls); date unchanged — weekly/2026-W49.md — candidates C-20261204-02
- 2026-12-13 — WAIT (evidence only, date unchanged) — two mechanism-distinct entries without code; reviewed on 2026-12-20 — next review 2026-12-20 — weekly/2026-W50.md — candidates C-20261211-01, C-20261212-01
- 2026-12-20 — WAIT — due; three mechanism-distinct entries (TOAST, AEIF, oversight-signal forging), none with code; 16.4 now covers effect-level session state, which narrows what a future ADD here must add — next review 2027-01-17 — weekly/2026-W51.md — candidates C-20261215-01, C-20261216-01, C-20261218-04
- 2026-12-27 — WAIT (evidence only, date unchanged) — authorization drift is a new, venue-accepted failure mode for gates whose policy changes at run time; no code — next review 2027-01-17 — weekly/2026-W52.md — candidates C-20261222-01
