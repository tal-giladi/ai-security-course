# Security downgrade when agents replan after tool failures (ARGUS)

- **Topic ID:** failure-recovery-security-downgrade
- **Status:** WAIT
- **Next review:** 2027-01-10
- **Course change:** none
- **Candidates:** C-20261126-02

## Summary

The agent analogue of fail-open error handling: when a step of an MCP/Skill workflow fails, the
agent's autonomous recovery completes the task while skipping the protection the original workflow
required. No injection or poisoned tool is needed, although an attacker who can induce failures can
steer onto the downgraded path. The defense binds security evidence to the resource and enforces it
at execution time.

## Evidence

- https://arxiv.org/abs/2611.33605 — Ma et al. (preprint, 2026-11-25): fault injection over seven LLMs, twelve task templates, three domains; ARGUS (resource-bound evidence, isolated plan validation, execution-time enforcement) prevented every observed protection-loss event in 864 runs (author-stated). No code.

## What would change the decision

Code or a second group's measurement. Teachable form: an M16/M19 extension ("redact, then upload"
with a failing redactor; an upload that requires a redaction receipt bound to the file hash). Pairs
with `coding-agent-harness-mechanisms` (policy provenance) and `agent-tool-authorization-gates`.

## History

- 2026-11-29 — WAIT — a reproducible-in-principle, teachable fail-open pattern with a defense, but one group, preprint, no code — weekly/2026-W48.md — candidates C-20261126-02
