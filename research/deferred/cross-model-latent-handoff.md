# Cross-model KV-cache / latent handoffs as an unfiltered channel in multi-agent systems (Chasm)

- **Topic ID:** cross-model-latent-handoff
- **Status:** WAIT
- **Next review:** 2027-01-24
- **Course change:** none
- **Candidates:** C-20261126-01

## Summary

When heterogeneous agents exchange KV caches through a learned mapper instead of text, the target
model consumes context it never encoded, and its alignment and injection resistance do not hold on
those representations; text filters cannot see the payload at all.

## Evidence

- https://arxiv.org/abs/2611.34278 — Chasm (preprint, 2026-11-25): injection-following 0.4% natively vs up to 44.2% through a mapper; white-box optimization through the mapper 92.5% vs 37.5% for GCG; target-side cache guard proposed without FP/latency figures (author-stated). No code. The handoff pattern itself is not a documented production pattern.

## What would change the decision

A major multi-agent framework shipping cross-model KV/latent exchange, code, or a second group. Until
then the course principle it illustrates (every new channel into a model is a new trust boundary) is
already taught in M06/M28.

## History

- 2026-11-29 — WAIT — a clean generalisation of an existing principle to a sub-text channel, but single preprint, no code, and the deployment pattern is itself emerging — weekly/2026-W48.md — candidates C-20261126-01
