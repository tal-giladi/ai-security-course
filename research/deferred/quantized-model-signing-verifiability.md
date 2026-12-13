# Quantized-artifact signing verifiability (what you sign is not what you run)

- **Topic ID:** quantized-model-signing-verifiability
- **Status:** WAIT
- **Next review:** 2027-01-03
- **Course change:** none
- **Candidates:** C-20261015-02, C-20261113-02, C-20261210-02

## Summary

Model signing authenticates full-precision release weights, but the artifact users actually run (a
quantized GGUF) is a different object whose production is not reproducible from what is signed or
documented. Defines an Independent Verifiability Rate (IVR); across the 200 most-downloaded Hugging
Face GGUF repos, no card records the build environment (IVR 0/198), but two extra disclosed
coordinates (fp-contraction setting; per-tensor quant recipe) re-derive 7/8 target files bit-for-bit
on x86. Directly extends M22's "signed-but-malicious / verify the whole graph" theme to the
quantization step. Adversarial-fp16 edits lie explicitly outside the protocol's guarantee.

## Evidence

- https://arxiv.org/abs/2610.19498 — Liu, Tsai; real-scale measurement; audit data + re-runnable harness stated as released (location unconfirmed from the abstract); single preprint, affiliations unconfirmed.
- https://arxiv.org/abs/2611.14978 — QHijack-LoRA: quantization-conditioned adapter hijacking on an untouched trusted base; extends Egashira et al. https://arxiv.org/abs/2405.18137 (preprint, submitted to IEEE TIFS author-stated, no numbers in abstract, no code). Added 2026-11-15.
- https://arxiv.org/abs/2612.13071 — imatrix control in llama.cpp (same authors as 2610.19498; C-20261210-02): an undeclared importance matrix restores 18–46% of an unlearning drop at Q4_K_M; recomputing it from a declared calibration text exposes non-evasive attacks, evasive ones gain ≤2.6 pp; code linked, not inspected. Added 2026-12-13.

## What would change the decision

Confirmed public harness; independent reproduction of the 7/8 re-derivation; a CPU-feasible toy
(quantize → sign full-precision → attempt bit-exact re-derivation) for a M22.1 extension.

## History

- 2026-10-18 — WAIT — concrete real-scale finding that cleanly extends M22.1, with a stated fix and an explicit out-of-scope limit, but single preprint, unconfirmed code and affiliations; ADD budget used on skill-trust-boundary (a more mature M22 node) — weekly/2026-W42.md — candidates C-20261015-02
- 2026-11-15 — WAIT — new instance of the artifact-vs-deployed-form gap (adapter benign at full precision, hijacks once the base is quantized), with a proposed cross-precision paired audit; no numbers or code; not the stated reopen condition; scheduled review 2026-11-22 unchanged — weekly/2026-W46.md — candidates C-20261113-02
- 2026-11-22 — WAIT — due; no new evidence this week (no replication, code or adoption found in the week's daily records), so the stated condition is still unmet — next review 2027-01-03 — weekly/2026-W47.md — no new candidate
- 2026-12-13 — WAIT (evidence only, date unchanged) — a demonstrated adversarial packager attack with a measured check, but from the same group; independent replication still missing — next review 2027-01-03 — weekly/2026-W50.md — candidates C-20261210-02
