# Shared vector-index pages leak retrieval identity (Flush+Reload on ANN indices)

- **Topic ID:** shared-vector-index-side-channel
- **Status:** WAIT
- **Next review:** 2027-01-31
- **Course change:** none
- **Candidates:** C-20261219-02

## Summary

Production RAG shares read-only vector indices across co-located workers; query-dependent ANN routing
touches shared physical pages, so a co-resident process with read access learns which partition or
IVF probe set a query used, without seeing the query, embedding or response.

## Evidence

- https://arxiv.org/abs/2612.27538 — Fei et al. (preprint, 2026-12-16): set narrowing recovers the active partition at 0.98–1.00 top-1 on unmodified Qdrant and Milvus, the querying department at 0.97 from one retrieval; order pinning 0.33 top-1; randomizing IVF scan order removes the order signal at 2.5% latency, hiding the spatial footprint costs 14x–69x latency (author-stated, no code).

## What would change the decision

A vector-database vendor advisory or a second group. Then a "shared serving structures" extension
next to 15.2 (with the speculative-decoding corpus leak recorded on the prefix-cache topic): a
stdlib shared-IVF simulator with a page-touched oracle, scan-order randomization vs per-tenant indices.

## History

- 2026-12-20 — WAIT — new cross-tenant channel in the retrieval layer with measured mitigation costs; single preprint, no code — weekly/2026-W51.md — candidates C-20261219-02
