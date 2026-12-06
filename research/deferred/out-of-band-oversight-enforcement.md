# Out-of-band / kernel-level enforcement of agent oversight

- **Topic ID:** out-of-band-oversight-enforcement
- **Status:** WAIT
- **Next review:** 2027-01-03
- **Course change:** none by the weekly review. NOTE: `lessons/module-33/lesson-01.md` (33.1) covers out-of-band evidence capture (ACE corpus); not yet linked in `_sidebar.md`
- **Candidates:** C-20260929-02, C-20261001-02, C-20261022-04, C-20261121-01, C-20261125-05, C-20261204-01

## Summary

The defense side of the oversight-evasion cluster: oversight enforced by a mechanism outside the
agent/harness's own control. (1) ACE corpus — kernel syscall evidence is discriminative on its own
and composing kernel+application layers beats either alone. (2) Agent-Warden + ContractWarden —
eBPF/LSM cross-process provenance and a human-finalised tri-state contract enforced at the kernel
boundary, with disclosed overhead (0.2–3.5% provenance; 12–62% enforcement). Concrete counter-
architecture to C-20260928-01 trace tampering.

## Evidence

- https://arxiv.org/abs/2609.28915 — ACE corpus (kernel vs application-layer detection).
- https://arxiv.org/abs/2609.38245 ; https://arxiv.org/abs/2609.38248 — Agent-Warden / ContractWarden (measured overhead both ends).
- https://arxiv.org/abs/2610.29178 — correlated failures of AI approval monitors: safety/liveness framing; every reliable attack compromised one evidence source; source-counting aggregation blocked 0.9% of correct payments vs 7.4% for vote counting at equal safety; a non-persuadable rule-engine monitor restored safety; single author, partly pre-registered, no code. Added 2026-10-25.
- https://arxiv.org/abs/2611.25599 — Tether (C-20261121-01): Lean-verified stateful policy over side effects observed in a throwaway sandbox; 100% of in-scope attacks blocked, benign FPR < 5%; cost of double execution not stated; no code. Added 2026-11-22.
- https://arxiv.org/abs/2611.31010 — Airlock (Abdollahi, …, Costa, Russinovich; C-20261125-05): per-agent IO-mediating VM in a separate Arm CCA TEE keeps network/filesystem/credential policy and a tamper-proof audit log effective under full agent-VM compromise; <15% filesystem/latency loss, network bandwidth halved or worse on a dev board (author-stated). No code.
- https://arxiv.org/abs/2611.30621 — AgentBouncer (Joos, Pradel; C-20261125-05): LLM-arbitrated syscall mediation for SE agents; ASR 99.41% → 10.59% on 340 environment attacks with SWE-bench Verified tasks, 0.25% benign tool calls failed, +47 s and USD 0.0036 per task (author-stated). No code. The arbiter is itself an LLM. Added 2026-11-29.
- https://arxiv.org/abs/2612.03557 — LotAGuard (C-20261204-01): joins MCP JSON-RPC with kernel telemetry (eBPF, Sysmon/ETW); 16/16 cross-boundary attacks, 0/4 in-envelope semantic attacks (out of scope by design), 0 blocking FPs and 1% step-up on 100 SWE-bench tasks (author-stated). Code https://github.com/jeremy1392/LotAGuard (MIT; not run) — first design in this cluster with released code. Added 2026-12-06.
- https://arxiv.org/abs/2612.02513 — forensic visibility study (different group): agent-side logs saw 1/120 server-side credential thefts that kernel audit saw 120/120 (author-stated, no code). Independent measurement of the gap ACE reported. Added 2026-12-06.

## What would change the decision

Independent replication, released code, or production adoption. Best ADDed together with the
attack-side cluster (agent-oversight-evasion) as one M23 "attack → observe → detect → mitigate"
arc, once at least one side has independent validation.

## History

- 2026-10-04 — WAIT — measured, two-sided overhead numbers fit the guarantee-box pattern, but single-group prototypes, no independent validation; pair with agent-oversight-evasion — weekly/2026-W40.md — candidates C-20260929-02, C-20261001-02
- 2026-10-25 — WAIT — a useful formal framing (count sources, not votes) with frontier-model testing; single author, no code; keep 2026-11-08 — weekly/2026-W43.md — candidates C-20261022-04
- 2026-11-08 — WAIT — due today; no independent replication, code or adoption appeared since 2026-10-25; still best added together with agent-oversight-evasion as one M23 arc — weekly/2026-W45.md — candidates none (due review)
- 2026-11-15 — WAIT — no new enforcement-side evidence; AISI's incident report recommends enforced sandboxing over model scope judgement, which supports the topic's thesis; already partly taught in 33.1 (not yet in _sidebar.md); review together with agent-oversight-evasion on 2026-11-29 — weekly/2026-W46.md — candidates none (cross-reference C-20261110-01)
- 2026-11-22 — WAIT — second independent enforcement design with a measured FPR, no code or overhead figure; reviewed with agent-oversight-evasion on the existing date — next review 2026-11-29 — weekly/2026-W47.md — candidates C-20261121-01
- 2026-11-29 — WAIT — two more unrelated enforcement designs with stated overhead (Airlock: hardware-isolated IO mediation; AgentBouncer: syscall mediation), still preprints without code or independent evaluation; the concept is partly taught in 33.1 (not yet in _sidebar.md), so the decision also waits on Tal publishing 33.1 — next review 2027-01-03 — weekly/2026-W48.md — candidates C-20261125-05
- 2026-12-06 — WAIT — the "released code" condition is partly met (LotAGuard) and the kernel-vs-agent visibility gap has an independent measurement; still small attack counts, no outside evaluation, and the natural home (33.1) is still unlinked in the sidebar; date unchanged — weekly/2026-W49.md — candidates C-20261204-01
