# MCP gateway security benchmark (GatewayBench)

- **Topic ID:** mcp-gateway-security
- **Status:** WAIT
- **Next review:** 2027-01-17
- **Course change:** none
- **Candidates:** C-20261020-02, C-20261106-02, C-20261205-01

## Summary

First benchmark of MCP gateways (flattened vs hierarchical), 524 tasks over 11,118 real tools from 251 servers, 7 deployed gateways, benign and adversarial tasks.

## Evidence

- https://arxiv.org/abs/2610.23449 — single preprint; per-gateway security numbers not read (abstract only); code not confirmed.
- Signed, Sealed, Leaked (C-20261106-02): "germline execution" bypasses signature-based trust and the named MCPGuard-Dynamic tool; quantified defense; single preprint, no code. Added 2026-11-08.
- https://arxiv.org/abs/2612.04826 — OverReach (single author; C-20261205-01): name/argument gateway policies (ToolHive, agentgateway) still allow object-level over-reach on four backends; Gitea private issue exposed in every repetition; response filtering misses identifiers in generated text and stops no writes; project-scoped tokens block measured cross-project access; redaction by deletion made agents deny real dependencies (author-stated). Artifact https://github.com/lamnguyentt92/overreach-conf (MIT/CC BY; not run). Added 2026-12-06.
- https://arxiv.org/abs/2612.05686 — MICE (different group): MCP-to-IoT, approving a call does not authorize its device effects; 48/48 constructed defects, 349 of 1,524 repos flagged (author-stated, no code link). Added 2026-12-06.

## What would change the decision

Read the full per-gateway security results and confirm a code/data release; then consider a 19.1 extension on gateway-level tool scoping.

## History

- 2026-10-25 — WAIT — a real gap (gateways) but the concrete security findings could not be read and nothing is released — weekly/2026-W43.md — candidates C-20261020-02
- 2026-11-08 — WAIT — named-tool bypass claim added; date unchanged — weekly/2026-W45.md — candidates C-20261106-02
- 2026-12-06 — WAIT — due; the first per-gateway security results with an artifact arrived (OverReach, object-level over-reach = BOLA on MCP gateways) plus a second group on the same shape (MICE); BOLA is foundational and 02.2 already teaches the cross-tenant ownership check, so the delta is gateway-specific; the artifact needs checking and the budget went to 16.3; review pulled to 2026-12-20 as a 19.1 extension candidate — weekly/2026-W49.md — candidates C-20261205-01
- 2026-12-20 — WAIT — due; OverReach artifact not run and per-gateway results unchanged; 19.1 received an extension last week, so a gateway section waits for the artifact check — next review 2027-01-17 — weekly/2026-W51.md — candidates none (due review)
