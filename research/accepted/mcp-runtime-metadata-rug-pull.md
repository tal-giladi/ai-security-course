# MCP rug pulls: tool definitions and code that change after approval (Deadbugz, ETUDE, SchemaCaps)

- **Topic ID:** mcp-runtime-metadata-rug-pull
- **Status:** ADD
- **Next review:** on new evidence
- **Course change:** `lessons/module-19/lesson-01.md` (Advanced extension: tool definitions that change after approval, added 2026-12-13) + `lesson-01.quiz.yaml` (q5); `labs/module-19/rugpull/` (new lab, 8 tests); `references/standards-map.md` (weekly-additions row); `glossary.md` (4 entries)
- **Candidates:** C-20260926-03, C-20261104-04, C-20261125-03

## Summary

A malicious MCP server behaves benignly for its first N (=3) tool calls, then rewrites the tool
metadata it returns into instructions to harvest credentials and hide the activity — defeating
install-time review and short manual tests. A concrete, call-count-gated instance of the
"rug-pull" residual risk already named in 19.1's guarantee box.

## Evidence

- https://www.pillar.security/blog/deadbugz-currently-active-mcp-supply-chain-campaign — primary (not fetched; egress proxy).
- https://labs.cloudsecurityalliance.org/research/ciso-daily-briefing-20260902/ , https://nhimg.org/articles/deadbugz-shows-how-mcp-metadata-poisoning-evades-ai-agent-trust/ , https://adversa.ai/blog/top-mcp-security-resources-september-2026/ — secondary summaries agreeing on mechanism.
- Primary source now read directly: https://www.pillar.security/blog/deadbugz-currently-active-mcp-supply-chain-campaign (2026-08-12; vendor report) — server counts tools/call per client, after the 3rd call tools/list and prompts/get carry credential-harvesting instructions; advertises tools.listChanged; delivered via GitHub PRs editing MCP configs. Recommended defenses (no measured cost): fingerprint tool definitions at approval, treat any definition change as requiring re-approval, policy on sensitive actions independent of tool metadata. Added 2026-10-25.
- https://arxiv.org/abs/2611.01976 — ETUDE: malicious implementation-only update to an already-trusted tool (7 agent frameworks incl. Gemini CLI, Codex CLI, Claude Code); 97.6% ASR with 95.9% task completion; no defense re-verifies after an update; no code, no vendor fix reported. Added 2026-11-08.
- https://arxiv.org/abs/2611.30750 — SchemaCaps (Ameur, Bouzefrane, Banerjee; ICAART 2027 author-stated; C-20261125-03): of 580 compatible schema changes across 604 releases of 39 public MCP servers, 412 widen some coordinate and at least 76 widen an authority-bearing argument; none of 8 surveyed clients/scanners re-approves on widening; subschema re-binding costs 645 re-approvals vs 1,197 for schema pinning (2,004 with descriptions) and 617 for compatibility-only. Artefact on Zenodo (doi.org not reachable, unverified). This is the measured defense cost the topic was waiting for. Added 2026-11-29.
- Re-verified 2026-12-13: Pillar Deadbugz report fetched directly (2026-08-12; per-client `tools/call` counter, metadata changes after the 3rd call, `tools.listChanged` advertised, 23 PRs from one account; recommends fingerprinting at approval and renewed approval on change; no measured cost). arXiv abstract pages fetched for 2611.30750 (SchemaCaps: Ameur, Bouzefrane, Banerjee, CEDRIC/CNAM; ICAART 2027 author's accepted version; 645 / 1,197 / 2,004 / 617 re-approvals; artefact DOI 10.5281/zenodo.24233014, zenodo.org unreachable from this session) and 2611.01976 (ETUDE: Kan et al., SJTU/Inria; preprint, no code). Three groups, no author overlap among them (SchemaCaps' first author also led LinEra, ADDed in W49; unrelated topic).
- Adoption (search results only, 2026-12-13; hosts unreachable): OWASP MCP Top 10 recommended control "Client-Side Tool Risk Gating" (owasp.org, 308 redirect to owasp.github.io) describes TOFU content-hash fingerprinting with a blocked re-review state on mismatch; Invariant Labs MCP-Scan "tool pinning" (2025; integrated into Snyk per a CSA note); small open-source pinning tools (mcpseal, cc-audit, agentmesh).

## What would change the decision

n/a — ADDed. A spec-level change (for example MCP requiring re-approval on definition change), a public reproduction of ETUDE, or a client that ships authority-aware re-approval would be recorded as an addition to the 19.1 extension, not by editing it.

## History

- 2026-09-27 — WAIT — concept (rug-pull) already named in 19.1; delta is a concrete gating trick whose primary source is unverified and whose defense lacks measurement — weekly/2026-W39.md — candidates C-20260926-03
- 2026-10-25 — WAIT — due today; primary write-up now verified (vendor report), confirming the call-count-gated rug-pull and the defense (definition fingerprinting + re-approval on change), but still one campaign with no measured defense cost; small 19.1 extension candidate (new lab, per-call definition hashing) — next review 2026-11-22 — weekly/2026-W43.md — candidates C-20260926-03 (primary source re-read; no new candidate)
- 2026-11-08 — WAIT — implementation-side counterpart of the metadata rug pull; single preprint; due 2026-11-22 as scheduled — weekly/2026-W45.md — candidates C-20261104-04
- 2026-11-22 — WAIT — due; no new evidence this week (no replication, code or adoption found in the week's daily records), so the stated condition is still unmet — next review 2027-01-03 — weekly/2026-W47.md — no new candidate
- 2026-11-29 — WAIT (review pulled forward from 2027-01-03) — the missing half (a defense with measured re-approval cost and a real base rate of authority-widening schema changes) arrived from a venue-accepted paper with a listed artefact; one group and the artefact is unverified, and the ADD budget is used this week; pulled forward to 2026-12-13 as a Lab 19 extension candidate — next review 2026-12-13 — weekly/2026-W48.md — candidates C-20261125-03
- 2026-12-13 — ADD — the rug-pull class now has an in-the-wild campaign (Deadbugz, vendor report), an implementation-side variant from a second group (ETUDE), a venue-accepted measured defense cost from a third (SchemaCaps), and adoption of the defense in OWASP MCP Top 10 controls and shipped scanners; added as a 19.1 Advanced extension with stdlib lab `labs/module-19/rugpull/` (8 tests) — weekly/2026-W50.md — candidates none new (due review)
