# File-ingestion divergence: what the model reads vs what the human sees in Office documents

- **Topic ID:** document-parser-divergence
- **Status:** WAIT
- **Next review:** 2027-01-24
- **Course change:** none
- **Candidates:** C-20261105-01, C-20261209-01

## Summary

OOXML content invisible to a human renderer but extracted by LLM file-ingestion pipelines (19 + 12 extractor channels, 8 real targets), with a working defense (Prism). Mechanically simple to reproduce from scratch.

## Evidence

- C-20261105-01 — single-author preprint, no code, no venue.
- Cross-reference: `research/accepted/gate-executor-parse-divergence.md` (ADD 2026-11-29, lesson 21.2) teaches the same differential-parsing principle for shell commands and JSON tool calls; a document-parser extension can now link 21.2 for the concept and focus on render-vs-parse in documents. Added 2026-11-29.
- https://arxiv.org/abs/2612.10582 — PoisonedChar (C-20261209-01): scanners and consumers decode bytes under different charsets (20+ systems, 13 charsets; >80% of plain-text-blocked inputs pass after transformation); mojibake detector without FP/overhead numbers; conditionally accepted at USENIX Security 2027; no code. Added 2026-12-13.

## What would change the decision

Replication or vendor acknowledgement; then a 05.1/20.1 lab extension (it generalises the hidden-text indirect injection already taught).

## History

- 2026-11-08 — WAIT — one author, no code; partly covered by existing hidden-content injection material — weekly/2026-W45.md — candidates C-20261105-01
- 2026-11-29 — WAIT (cross-reference only, date unchanged) — the general parser-differential concept entered the course in 21.2; this topic's document-specific evidence is unchanged — next review 2026-12-20 — weekly/2026-W48.md — candidates none
- 2026-12-13 — WAIT (evidence only, date unchanged) — charset-layer evidence of the same scan-vs-consume divergence; reviewed together on 2026-12-20 — next review 2026-12-20 — weekly/2026-W50.md — candidates C-20261209-01
- 2026-12-20 — WAIT — due; neither the document nor the charset paper has code, replication or a vendor acknowledgement; 21.2 already teaches the general scan-vs-consume principle — next review 2027-01-24 — weekly/2026-W51.md — candidates none (due review)
