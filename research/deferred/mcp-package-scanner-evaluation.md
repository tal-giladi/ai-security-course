# MCP server package scanners measured on labelled malicious and benign packages

- **Topic ID:** mcp-package-scanner-evaluation
- **Status:** WAIT
- **Next review:** 2027-01-24
- **Course change:** none
- **Candidates:** C-20261212-03

## Summary

A labelled set of 264 Python MCP server packages (134 malicious, 130 benign) with 86 features, and the first measurement found of MCP scanners' recall *and* specificity: one configuration flags everything (100% recall, 0% specificity), one catches almost nothing (3.05% recall), and package-level alerts often do not identify the actual indicator or sink.

## Evidence

- https://arxiv.org/abs/2612.16868 — Do Thi et al., submitted to CODASPY 2027 (C-20261212-03): Cisco MCP Scanner (source-code mode) 100% recall / 0% specificity; MCP Shield 3.05% recall; Snyk Agent Scan 71.76% recall / 25.97% specificity; capabilities alone do not establish intent; dataset availability not stated, no code (author-stated; scanner names as given in the paper).

## What would change the decision

Release of the labelled dataset, or a second evaluation of the same scanners. Then: a 19.1 / 22.1 exercise building a tiny feature scanner over synthetic benign and inert "malicious" servers and reporting recall and specificity, parallel to pickle-scanner-defense.

## History

- 2026-12-13 — WAIT — a useful scanner recall/specificity example for the "scanner output is a signal, not a verdict" rule, but one preprint with no released dataset — weekly/2026-W50.md — candidates C-20261212-03
