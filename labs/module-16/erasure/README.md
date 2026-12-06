# Lab 16.3 — Deletion that does not erase (agent memory lineage and cryptographic erasure)

**Module:** 16 (Stage 7), lesson 16.3. **Time:** about 1.5 h. **Hardware:** CPU, offline, Python
3.10+ standard library only. **Runtime:** about 5 s for the evaluation, about 10 s for the tests.
**Targets:** an in-memory simulation in this folder. No model, no network, no files written. The
secrets are synthetic `LAB-CANARY-…` values.

## Goal

Reproduce the purple-team loop lesson 16.3 teaches on a mem0-style memory: a writer turns user turns
into derived records (facts, split components, a running profile summary), the user asks the agent to
forget some turns, and an attacker later gets everything the operator still holds.

1. **Attack.** Delete the source turns (logical delete) and recover every forgotten secret anyway,
   verbatim from a summary or rebuilt from two separately stored halves.
2. **Defend, step 1.** Delete every descendant by lineage (provenance-aware closure). Watch the backup
   bring the secrets back.
3. **Defend, step 2.** Crypto-shredding: one key per record, destroy the keys of the closure, so the
   backup's ciphertext is useless. Watch an *explicit* lineage (the parent the writer named) miss the
   chained profile.
4. **Defend, step 3.** LinEra-style lineage keys: source keys from a puncturable PRF (GGM tree),
   derived keys computed from the parents' keys over *complete* lineage (everything the writer saw).
   Forgetting is one puncture; descendants become unreadable without being located.
5. **Measure the cost.** The forgetting radius (share of derived memory lost) for three writer
   designs, the key state each scheme keeps, and what re-deriving from surviving turns restores.

## Run

```bash
python labs/module-16/erasure/er_evaluate.py
python -m pytest labs/module-16/erasure -q
```

Or, with no network at all:

```bash
cd labs/module-16/erasure && docker compose up
```

## Files

| File | What it is |
|---|---|
| `er_memory.py` | toy authenticated cipher (`encrypt`/`decrypt`), `GGMPuncturable`, `make_conversation`, the writer `derive` (explicit vs complete lineage), `descendants`, the seven schemes (`build_store`, `forget`), the attacker (`readable`, `recovered_secrets`), `storage_dump` |
| `er_evaluate.py` | `attack_table`, `radius`, `rederive_check`; prints every table in lesson 16.3 |
| `test_lab16_erasure.py` | Acceptance tests: every claim in lesson 16.3 that the lab demonstrates |

## What the numbers mean

The counts come from a deterministic toy writer, not from an LLM; the shapes are what matter.
Deletion that targets the source record recovers nothing for the user; deletion that does not reach
backups is undone by the backup; crypto-shredding reaches backups but only for the records your
lineage names; complete lineage forgets everything the secret touched, and with a chained profile
that is most of the memory. The fix for that cost is a writer with small fan-in, not a weaker rule.

## Safety

> [!WARNING]
> The cipher in `er_memory.py` is a teaching toy (an HMAC-SHA256 keystream with an HMAC tag). It
> shows where keys live and what a missing key means. Do not reuse it: real systems use AES-GCM or
> ChaCha20-Poly1305 from a vetted library and keep keys in a KMS or HSM. All secrets are synthetic.
