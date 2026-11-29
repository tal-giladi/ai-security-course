# Execution-validated auditing of agent applications (AgentLens)

- **Topic ID:** agent-app-audit-kg
- **Status:** WAIT
- **Next review:** 2027-01-24
- **Course change:** none
- **Candidates:** C-20261127-02

## Summary

A pre-deployment audit method for agent codebases: build a knowledge graph of code, component
interactions and built-in defenses, derive attack paths reachable through the model's decisions,
then count only weaknesses that trigger during execution with path-specific payloads.

## Evidence

- https://arxiv.org/abs/2611.34380 — AgentLens (preprint, 2026-11-25): 44 execution-validated vulnerabilities in five agent applications with 24k+ stars each, 3.67x AgentFuzz, 12 CVEs assigned (author-stated; apps and CVE IDs not named in the abstract). No code.

## What would change the decision

Public CVE IDs (so the findings can be checked) or released code. Teachable form: an M16/M24
exercise building the attack-path graph for the course's local vulnerable agent and validating one
path with a canary.

## History

- 2026-11-29 — WAIT — the course's purple loop applied systematically to real codebases with CVEs as impact evidence, but the CVEs and targets are not yet public and there is no code — weekly/2026-W48.md — candidates C-20261127-02
