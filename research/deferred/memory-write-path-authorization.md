# Memory write-path authorization: LLM reconciliation reads co-tenant records without a read check

- **Topic ID:** memory-write-path-authorization
- **Status:** WAIT
- **Next review:** 2027-01-17
- **Course change:** none
- **Candidates:** C-20261210-01

## Summary

In shared agent memory, the write path has its own retrieval step: an extractor LLM reconciles a new message against stored memories, and that retrieval has no read-permission check. A co-tenant who writes a wrong guess about a victim gets the victim's true value reflected into the attacker's own record. Scoping the extractor's context to the writer's records closes it by construction.

## Evidence

- https://arxiv.org/abs/2612.12108 — Wang & Kadri (AAAI-27 workshop SPF-LLM; C-20261210-01): Mem0 2.2.1 in a shared-pool mode (authors' construction, not the default per-user configuration); 252/270 wrong-guess writes leak with Claude Haiku and a DeepSeek extractor, 0/270 with gpt-4o-mini; a "reconcile" cue makes 6 of 9 re-implemented extractors leak; owner-scoping fixes it; no code, no utility/latency cost stated (author-stated).

## What would change the decision

A Mem0 acknowledgement or fix, released code, or a second memory framework showing the same write-path gap. Then: a 16.3 lab step (shared-pool mode in the erasure lab's memory, wrong-guess write, owner-scoped reconciliation, leak and change-tracking accuracy before and after). Related staged evidence: C-20261208-01 (learned behavior as ambient authority, filed under self-evolving-agent-robustness).

## History

- 2026-12-13 — WAIT — a clean confused-deputy mechanism on the memory write path with a by-construction fix, but one workshop paper on a non-default configuration, no code and no vendor response — weekly/2026-W50.md — candidates C-20261210-01
