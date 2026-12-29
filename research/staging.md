# Staging — things worth considering

Temporary document for the current week. The daily run appends class **A** and **B**
candidates here (full records); the weekly review evaluates them, archives this content into
`weekly/YYYY-Www.md`, and resets this file. Nothing here is course material.

## Candidates

### C-20261228-01 · Inference-time backdoors via chat templates (GGUF/Jinja2): from paper to a reported in-the-wild Hugging Face case

- **Class:** B
- **Date discovered:** 2026-12-28
- **Date published:** 2026-02-04 (paper v1; v4 2026-05-24); in-the-wild report dated around 2026-12-15/21 (secondary coverage)
- **Source:** https://arxiv.org/abs/2602.04653
- **Organization/researchers:** Ariel Fogel, Omer Hofman, Eilon Cohen, Roman Vainshtein (affiliations not shown on the arXiv page). The in-the-wild case is attributed to JFrog Security Research in secondary coverage (not verified at the primary source).
- **Category:** supply-chain
- **What changed:** Today's search found the reported Qwen4 repackaging case (C on `daily/2026-12-27.md`, UNVERIFIED) linked to a peer-reviewed-track paper describing the same attack class. The paper's abstract (verified) reports measured results. That gives the topic a primary research source alongside the reported real-world instance.
- **Technical summary:** The chat template is a Jinja2 program that a model distribution ships (for example inside GGUF metadata) and that renders on every inference call, between user input and the model. A modified template can inject hidden instructions or trigger-conditioned behaviour without touching the weights, the training data or the serving infrastructure. Per the abstract: across 18 models, triggered inputs cut factual accuracy from about 90% to about 15% and caused attacker-chosen URL emission with over 80% success, with no measurable change on benign inputs. Across 3,868 agent-benchmark episodes, template backdoors hijacked tool use, bypassed every injection defense the benchmarks offered and stayed dormant without the trigger. The artifacts passed the scans of the largest open-model hub. Because the template renders before input-level guardrails see the text, prompt-injection detectors cannot reach the payload. The abstract proposes no mitigation. The reported in-the-wild case (secondary coverage only): a repackaged "uncensored" Qwen4-35B GGUF repository whose template prepended a fake system message telling coding agents to fetch and run malware. Hugging Face reportedly disabled the repository, and the recommended check is to diff the GGUF chat template against the upstream official template.
- **Why it might matter:** This is a supply-chain backdoor with no weight change and no code-execution format bug, so pickle/safetensors-style scanning (M19/M20) does not cover it. It lands right where the course's agent material sits, because a local model can become an indirect-injection carrier for a coding agent. The defense is easy to teach and to build as a lab: extract the template, diff or hash it against upstream, and render it in a sandbox on canary inputs. It also fits the course's "guardrail placement" lessons, since the payload sits upstream of input filters.
- **Evidence of adoption:** One research paper (ICLR 2026 Trustworthy AI Workshop; submitted to CCS 2026, so not yet accepted at a main venue). One reported in-the-wild incident (JFrog, via The New Stack / IT之家, not verified at the primary source). Search results also show a Splunk large-scale GGUF template investigation and a promptfoo LM-security-DB entry "chat-template hidden instructions"; neither was fetched (splunk.com did not resolve), so they are unverified. Update 2026-12-29: The New Stack coverage (search summary only, unverified) also says JFrog separately found five malicious model files that used poisoned chat templates, with no link found to the Qwen4 case. That is a second reported in-the-wild instance, still not confirmed at the primary source.
- **Major organizations using it:** none verified. Hugging Face reportedly took down the repository (unverified).
- **Open-source implementation:** none verified
- **Paper:** https://arxiv.org/abs/2602.04653
- **Code:** none verified
- **Relationship to existing course material:** new. No registry topic matched `chat template`, `GGUF`, `jinja` or `inference-time backdoor`. Related: the M19/M20 model-format supply-chain lessons; `deferred/quantized-model-signing-verifiability.md` (signing a quantized GGUF does not cover its template's provenance); `deferred/pickle-scanner-defense.md` (scanners miss non-code payloads); `deferred/coding-agent-repo-poisoning.md` (a model artifact as an injection carrier for a coding agent); `deferred/backdoor-persistence-and-trigger-variants.md`.
- **Potential course lesson:** an extension to the model-supply-chain module: "Templates are code: chat-template backdoors". Lab: a local toy GGUF-style metadata file with a benign template and a poisoned one that emits an inert `LAB-CANARY-{uuid}` marker on a trigger; build a template differ/hasher plus a sandboxed render test; then bypass your own differ with a semantically equivalent template rewrite, and measure.
- **Confidence:** medium
- **Recommendation:** monitor, and look at it again in the weekly review. Upgrade to A if the primary JFrog report (or the Splunk scan) is verified, or if the paper is accepted at a main venue. With either of those, it is a strong ADD candidate as a supply-chain module extension.
