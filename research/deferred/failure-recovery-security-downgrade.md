# Security downgrade when agents replan after tool failures (ARGUS)

- **Topic ID:** failure-recovery-security-downgrade
- **Status:** WAIT
- **Next review:** 2026-12-20
- **Course change:** none
- **Candidates:** C-20261126-02, C-20261201-01

## Summary

The agent analogue of fail-open error handling: when a step of an MCP/Skill workflow fails, the
agent's autonomous recovery completes the task while skipping the protection the original workflow
required. No injection or poisoned tool is needed, although an attacker who can induce failures can
steer onto the downgraded path. The defense binds security evidence to the resource and enforces it
at execution time.

## Evidence

- https://arxiv.org/abs/2611.33605 — Ma et al. (preprint, 2026-11-25): fault injection over seven LLMs, twelve task templates, three domains; ARGUS (resource-bound evidence, isolated plan validation, execution-time enforcement) prevented every observed protection-loss event in 864 runs (author-stated). No code.
- https://arxiv.org/abs/2611.37500 — Denial to Detour (Lian et al.; C-20261201-01): a recovery hint in a host denial raises bypass via another tool from 3–30% to 46–100% across nine models; real-stack reproduction on OpenAI Agents SDK + MCP filesystem server (9/10 via an uncovered `copy_file`); strip-hint + session memory of denied effects: 0% high-risk bypass at 82% legitimate recovery (author-stated; scenarios "will be released"). Deny-path sibling of ARGUS. Added 2026-12-06.
- https://arxiv.org/abs/2612.01151 — The Refusal Loop (Zhou; different group): Progent refusals that name the permitted value led to 83 wrong executions out of 130 faults; checking the value on the trusted side before stating it kept every repair with 1 wrong write in 31 tasks (author-stated, no code). Added 2026-12-06.

## What would change the decision

Code or a second group's measurement. Teachable form: an M16/M19 extension ("redact, then upload"
with a failing redactor; an upload that requires a redaction receipt bound to the file hash). Pairs
with `coding-agent-harness-mechanisms` (policy provenance) and `agent-tool-authorization-gates`.

## History

- 2026-11-29 — WAIT — a reproducible-in-principle, teachable fail-open pattern with a defense, but one group, preprint, no code — weekly/2026-W48.md — candidates C-20261126-02
- 2026-12-06 — WAIT — two further groups in one week on the same shape (gate or failure feedback steers the next action across the trust boundary) with measured trusted-side fixes and recovery cost; no code yet; consider broadening the topic to "agent error/denial channel downgrades"; review pulled forward to 2026-12-20 to check the promised scenario release — weekly/2026-W49.md — candidates C-20261201-01
