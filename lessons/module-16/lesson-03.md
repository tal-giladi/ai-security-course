---
id: "16.3"
module: 16
minutes: 18
practice_minutes: 90
prerequisites: ["16.2", "16.1", "15.1"]
objectives:
  - "Explain why deleting a memory record does not erase what an agent's memory writer derived from it, and why backups and storage residue undo a deletion of live records."
  - "Recover forgotten synthetic secrets from a mem0-style memory after logical deletion, verbatim and by rebuilding them from separately stored components."
  - "Implement provenance-aware closure, crypto-shredding and lineage-derived keys over a puncturable PRF, and measure secrets recovered, derived memory lost, key state and forget time."
  - "Explain how the lineage rule (explicit parent vs everything the writer saw) and the writer's fan-in decide both the guarantee and the forgetting radius, and write the guarantee analysis for each scheme."
volatility: concept
sources:
  - title: "Saleh, Nahavandi, Salarian, Bassily, Perrault — AfterDeleteBench: Auditing Post-Deletion Information Persistence in LLM Agents (arXiv preprint, 2026)"
    url: https://arxiv.org/abs/2610.31366
  - title: "Ameur, Mokhtari, Bouzefrane — Forget the Lineage: Forward-Secure, Lineage-Complete Cryptographic Erasure for LLM-Agent Memory (LinEra, arXiv preprint, 2026)"
    url: https://arxiv.org/abs/2611.18133
  - title: "LinEra reference implementation (MIT)"
    url: https://github.com/yulliwasameur/linera
  - title: "Jarin, Le, Markopoulou — FORGETMENOT: Auditing Memory Driven Privacy Risks in Commercial AI Agents (arXiv preprint, 2026)"
    url: https://arxiv.org/abs/2611.29804
  - title: "NIST SP 800-88 Rev. 2 — Guidelines for Media Sanitization (September 2025; cryptographic erase)"
    url: https://csrc.nist.gov/pubs/sp/800/88/r2/final
  - title: "Boneh, Waters — Constrained Pseudorandom Functions and Their Applications (puncturable PRFs from the GGM tree)"
    url: https://eprint.iacr.org/2013/352
last_verified: "2026-12-06"
---

# 16.3 · Deletion that does not erase: agent memory lineage and cryptographic erasure

Lesson 16.2 treated agent memory as a channel an attacker writes into. This lesson treats it as a store of the *user's* data that the user can ask to forget, and shows why "delete" in most agent memories does not mean "gone": the memory writer has already copied, summarised and split the data into other records, and last night's backup still holds all of it. You will recover forgotten secrets after deletion, then build three erasure designs that each fix one more leak, and measure what forgetting costs in lost memory.

## Why this matters

Persistent memory is now a product feature: assistants store facts about the user, summarise past
sessions and carry a running profile into new ones. Memory frameworks do this with an LLM *writer*
that reads recent turns and emits new records: extracted facts, summaries, embeddings. Those records
are derived from the user's messages but stored as separate objects. Deleting the message, or even
the visible memory entry, leaves the derived objects where they were.

This is a privacy failure, not a poisoning attack, and it has been measured three times in 2026 by
unrelated groups: in a controlled benchmark (AfterDeleteBench), in a mem0 integration (LinEra) and in
five commercial assistants (FORGETMENOT, which found non-zero leakage after deletion in all five,
including health attributes). A security engineer who reviews an agent with memory has to be able to
answer two questions with evidence: *after a forget request, can anyone who later gets the storage
recover the data?* and *what did the forget cost the agent?*

The defense side is not new. Storage engineers solved "delete data you cannot find every copy of"
with **cryptographic erase**: encrypt the data, then destroy the key, so every copy, including
backups, becomes unreadable at once. NIST SP 800-88 Rev. 2 (September 2025) names cryptographic
erase as a sanitization method. What agent memory adds is the *derivation graph*: the copies are not
byte copies but rewritten text, so you need to know which records a secret flowed into.

## Learning objectives

1. Explain why deleting a source record does not erase its derived records, and why deleting live
   records does not erase backups and residue.
2. Recover forgotten synthetic secrets after logical deletion, verbatim and from components.
3. Implement provenance-aware closure, crypto-shredding and lineage-derived keys, and measure each.
4. Explain how the lineage rule and the writer's fan-in decide the guarantee and its cost.

## Concept

### Where a forgotten secret survives

Follow one user message, "my locker code is `LAB-CANARY-…`", through a typical memory pipeline:

| Copy | Created by | Removed by "delete message"? |
|---|---|---|
| the turn itself | chat history | yes |
| an extracted fact, or the value split over two fact records | memory writer | no |
| a session summary that mentions it | memory writer | no |
| the next session's running profile, which copied the summary | memory writer, later | no |
| embeddings of all the above | indexer | no |
| last night's backup, replicas, compaction residue | storage layer | no |

AfterDeleteBench adds a subtle case: the secret need not be stored verbatim anywhere. When only
*components* remain (two halves, or facts joined by a public rule), an attacker rebuilds it; the
paper reports exact reconstruction in 62–99% of cases across three model families (author-stated).
A filter that blocks the exact string from being written again does not help, because the
information is already present in another form.

### Three erasure designs, each fixing one more leak

1. **Provenance-aware closure.** Record which records each record was derived from (its lineage).
   To forget a turn, delete the turn and every descendant. AfterDeleteBench reports that closure
   removed the observed recovery in its tested settings. It works on the live store only: backups
   and storage residue still hold plaintext.
2. **Crypto-shredding.** Encrypt each record under its own key and keep the keys apart from the
   data (a KMS, in production). To forget, destroy the keys of the turn and its descendants. Backups
   now hold ciphertext whose keys no longer exist. The weak point moves to the lineage: you can only
   shred the keys of records you know are descendants.
3. **Lineage-derived keys over a puncturable PRF (LinEra).** Give each source turn a key from a
   *puncturable* pseudorandom function, and compute every derived record's key from its parents'
   keys. Forgetting a turn is one operation, *puncture*, after which that turn's key cannot be
   computed from the remaining key state, and therefore neither can the key of any descendant. Nothing
   has to be located; backups and residue become unreadable too, and an attacker who later steals the
   current keys learns nothing about forgotten data (forward security).

### The lineage rule decides the guarantee

Designs 2 and 3 are exactly as good as the lineage they are given. A writer that summarises a
window of turns *and the previous running profile* saw all of them. If lineage records only the
"obvious" parent (the turn a fact came from: the **explicit** rule), the profile that carries the
secret into the next session has no edge back to the turn, keeps a readable key, and leaks. LinEra's
rule is **complete** lineage: every record the writer saw when it wrote a record is a parent. That
confines a source's influence to its descendants by construction.

### The cost: the forgetting radius

Complete lineage is conservative. If the writer saw a turn, everything it wrote in that call is
erased with it, including unrelated facts. The share of derived memory lost when some turns are
forgotten is the **forgetting radius**. LinEra reports that it follows the writer's fan-in: forgetting
1% of turns erased 73.0% of derived memories with session-level summaries but only 3.8% with
four-turn windows, which also answered better (author-stated). The lost benign memory can be
re-derived by running the writer again on the surviving turns.

**Progression, not replacement.** Everything 16.2 taught still holds: provenance on every write,
trust zones, read-time re-validation. Those tags answer "may this memory act as an instruction?".
This lesson reuses the same provenance for a second question: "what must go when the user says
forget?". 15.1's rule, enforce access on the trusted side before retrieval, is still the first line
of defense; erasure is what you owe the user after the data is in.

## Intuition

A company shreds a contract when a client asks. But the sales team wrote a summary of it, the
summary went into the quarterly report, and the archive room has photocopies of all three. Shredding
the contract is "logical delete". Shredding every document that cites it is "closure"; the archive
still has photocopies. Locking every document in its own safe and melting the keys is
crypto-shredding; it reaches the archive, but only for the safes you knew to melt. Lineage keys are
safes whose combination is computed from the combinations of the documents each one was written
from: forget the contract's combination and every safe downstream locks for good, including ones
nobody remembered existed. The price is that a summary that quoted ten contracts locks when any one
of them is forgotten.

## Technical explanation

The lab (`labs/module-16/erasure/`) models the pipeline with no model and no network.

- `make_conversation` produces 10 sessions of 20 turns ("my *key* is *value*"); 6 turns carry a
  synthetic `LAB-CANARY-…` value.
- `derive` is a deterministic stand-in for an LLM memory writer. Per window of turns it emits one
  fact record per benign turn, two `part` records per secret turn (the value split in half, joined by
  a public rule), and one summary. When `chained`, the writer also reads the previous summary and
  copies it forward, which is how a running profile works. Each record stores two parent lists:
  `explicit` (the turn a fact came from) and `complete` (everything the writer saw).
- `build_store` and `forget` implement seven schemes: `logical_delete`, `closure_plaintext`,
  `shred_source`, `shred_closure_explicit`, `shred_closure_complete`, `lineage_explicit` and
  `lineage_complete`. Every store takes a backup before the forget requests arrive.
- `GGMPuncturable` is the puncturable PRF: a binary tree where each child key is
  $\text{HMAC}(\text{parent}, b)$ for bit $b$. The holder keeps a frontier of subtree keys; puncturing
  leaf $i$ replaces the subtree containing $i$ with the siblings along the path to $i$.
- The attacker (`readable`, `recovered_secrets`) holds the live store, the backup and the current key
  state, decrypts whatever it can, and searches for canaries verbatim or rebuilt from parts.

## Mathematics

**Lineage-derived keys.** Let $G = (V, E)$ be the derivation graph: turns are sources, and there is
an edge $p \to m$ when the writer saw $p$ while writing $m$. Source turn $i$ gets
$k_i = F(K, i)$ from a puncturable PRF $F$ with master state $K$. A derived record $m$ with parents
$p_1, \dots, p_n$ (sorted) gets

$$
k_m = \text{PRF}\big(k_{p_1} \,\|\, \cdots \,\|\, k_{p_n},\ \text{id}_m\big).
$$

After puncturing $i$, the state $K\{i\}$ lets you compute $F(K, j)$ for every $j \neq i$ but not
$k_i$. Any record $m$ with $i \in \text{anc}(m)$ needs $k_i$ somewhere in its chain, so its key is not
computable from the state (assuming the PRF is secure). Erasure reaches the whole descendant set
$\text{desc}(i)$ without enumerating it.

**GGM state size.** With $N$ leaves the tree has depth $d = \lceil \log_2 N \rceil$. Each puncture
replaces one frontier node by at most $d$ siblings, so after $k$ punctures the state has at most
$1 + k(d-1)$ nodes. Worked example from the lab: $N = 200$ turns, $d = 8$, $k = 6$ punctures gives at
most $1 + 6 \cdot 7 = 43$ nodes; the lab's frontier has 30 (paths share prefixes). Per-record
crypto-shredding instead keeps one key per surviving record: 194 to 450 in the lab.

**Forgetting radius.** For a set $F$ of forgotten turns and the set $D$ of derived records,

$$
R(F) = \frac{|\text{desc}(F) \cap D|}{|D|}.
$$

*Unchained windows.* Forgetting one turn erases only its window's outputs. With $W$ windows of
similar size and $k$ forgotten turns in distinct windows, $R \approx k / W$. Lab: $k = 2$ (1% of 200),
$W = 50$ four-turn windows, $R \approx 2/50 = 4\%$; measured 4.0%.

*Chained session profile.* With $S$ sessions and the profile chained, forgetting a turn in session
$s$ erases sessions $s, \dots, S-1$, so $R \approx (S - s_{\min})/S$ where $s_{\min}$ is the earliest
session hit. For $k = 2$ turns in uniformly random sessions with $S = 10$,
$P(s_{\min} \ge m) = ((10 - m)/10)^2$, so

$$
E[s_{\min}] = \sum_{m=1}^{9} \Big(\tfrac{10 - m}{10}\Big)^2 = \tfrac{81 + 64 + 49 + 36 + 25 + 16 + 9 + 4 + 1}{100} = 2.85,
$$

and $E[R] \approx (10 - 2.85)/10 = 71.5\%$. The lab measures 70.1% over 20 draws. LinEra's 73.0% vs
3.8% (author-stated, real LLM writers) has the same shape.

## Attack / Defense model

Threat model: after the forget requests, an attacker obtains everything the operator holds (live
store, backups, current keys): a breach, a subpoena, an insider, or the operator itself. The question
is whether the forgotten data is recoverable, not whether the agent will volunteer it.

Lab results, forgetting all 6 secret turns (session-level summaries with a chained profile):

| Scheme | Secrets recovered | Derived memory lost | Key state | Leak path |
|---|---|---|---|---|
| logical delete | 6 / 6 | 0 / 216 | none | parts and summaries |
| closure, plaintext | 6 / 6 | 216 / 216 | none | backup |
| shred source key only | 6 / 6 | 0 / 216 | 410 keys | derived records keep their keys |
| shred closure, explicit lineage | 6 / 6 | 17 / 216 | 393 keys | chained profile |
| shred closure, complete lineage | 0 / 6 | 216 / 216 | 194 keys | none |
| lineage keys, explicit lineage | 6 / 6 | 17 / 216 | 30 nodes | chained profile |
| lineage keys, complete lineage | 0 / 6 | 216 / 216 | 30 nodes | none |

With four-turn windows and no chained profile, explicit and complete lineage both recover 0 of 6, at
18 and 36 of 256 derived records lost; closure in plaintext still recovers 6 of 6 from the backup.
Forget time is under half a millisecond for every scheme in the lab.

> [!IMPORTANT]
> **Guarantee analysis: logical deletion and provenance-aware closure on a plaintext store.**
> - **Guarantees:** the deleted records are gone from the live store; with closure over complete
>   lineage, the agent itself can no longer retrieve the data in the tested settings
>   (AfterDeleteBench; 0 recoverable from the live store in the lab).
> - **Does NOT guarantee:** anything about backups, replicas, logs, compaction residue or embeddings
>   indexed elsewhere: the lab's backup returns 6 of 6 secrets. Logical deletion alone does not even
>   reach the derived records (6 of 6 recovered from parts and summaries).
> - **How the attacker adapts:** read the backup or the residue instead of asking the agent; rebuild
>   the secret from components a literal filter does not match.
> - **False-positive cost:** closure deletes benign memory written in the same writer call (the whole
>   memory with a chained profile in the lab).
> - **Performance cost:** a graph walk per forget request plus a lineage index that must stay in sync
>   with every writer.

> [!IMPORTANT]
> **Guarantee analysis: crypto-shredding with per-record keys.**
> - **Guarantees:** once a record's key is destroyed, every copy of that record (live, backup,
>   residue) is unreadable, provided the key itself was never copied.
> - **Does NOT guarantee:** that you destroyed the right keys. Shredding the turn alone leaves 6 of 6
>   recoverable; an explicit-lineage closure misses the chained profile (6 of 6). Keys backed up
>   with the data, or cached in a process, undo it.
> - **How the attacker adapts:** target records outside the recorded lineage (profiles, embeddings
>   built by another service), or the key store's own backups.
> - **False-positive cost:** the same as closure for the lineage you use.
> - **Performance cost:** one key per record in a KMS (194 to 450 keys in the lab, millions in
>   production) and a lookup per read.

> [!IMPORTANT]
> **Guarantee analysis: lineage-derived keys over a puncturable PRF (LinEra-style).**
> - **Guarantees:** after a puncture, the forgotten turn and every record whose lineage contains it
>   are unreadable to anyone holding all storage and the current key state, without locating them
>   (0 of 6 in the lab with complete lineage); the key state stays small (30 nodes for 200 turns and
>   6 punctures).
> - **Does NOT guarantee:** that the lineage is complete. The guarantee is about the graph you
>   recorded: the explicit rule leaks 6 of 6 through the chained profile. It does not cover data that
>   left the system (an answer already sent, a third-party connector, model weights fine-tuned on
>   memory), plaintext held in process memory or caches, or the master seed if it was copied before
>   the puncture. The cipher must be a vetted AEAD; the lab's is a toy.
> - **How the attacker adapts:** find a write path that does not register its inputs (a background
>   job, a tool that writes memory directly), or get the agent to restate the data in a later turn
>   that becomes a new source.
> - **False-positive cost:** the forgetting radius: 70.1% of derived memory for 1% of turns with a
>   chained session profile, 4.0% with four-turn windows in the lab (LinEra: 73.0% vs 3.8%,
>   author-stated). The fix is a low-fan-in writer plus re-derivation from surviving turns, not a
>   weaker lineage rule.
> - **Performance cost:** a key derivation per read along the record's ancestry (cacheable), and
>   re-derivation writer calls after each forget (7.0 of 10 summaries with a chained profile, 2.0 of 50
>   windows otherwise, in the lab).

> [!WARNING]
> The lab works on synthetic values in memory only. Do not test deletion on a real assistant with
> anyone's real personal data, and do not use the lab's cipher for anything: it is a teaching toy.
> Audits of real products belong in a test account you own, with synthetic attributes, and findings
> go through the vendor's disclosure process.

## Real-world examples

- **FORGETMENOT (Jarin, Le, Markopoulou, arXiv preprint, 2026-11-22).** About 3,800 multi-turn
  sessions across five commercial assistants: user-visible memory shows about 20% fewer attributes
  than the agents demonstrably store; all five show non-zero leakage after deletion, including health
  and self-harm related attributes; a stealth memory injection raises stored sensitive attributes
  (25% for Copilot, 15% for Claude). EMERGING (one group, author-stated, no code).
- **AfterDeleteBench (Saleh et al., arXiv preprint, 2026-10-22).** Exposed-then-deleted agents vs
  matched never-exposed controls: one query recovers the deleted secret in about two-thirds of cases
  on Qwen2.5-7B-Instruct, controls never; reconstruction from components 62–99%; closure removes the
  observed recovery; an exact-literal write filter blocks re-insertion but cannot erase what is
  already present. EMERGING (author-stated, no code).
- **LinEra (Ameur, Mokhtari, Bouzefrane, arXiv preprint, 2026-11-13; submitted to JISA).** On mem0
  with real 1.5B–7B writers: an attacker with all files and current keys recovers 70 of 71 forgotten
  secrets after logical deletion, 67 with per-object or epoch keys, none with LinEra. Code released
  (MIT, a single commit, 12 tests; not run for this lesson). EMERGING (one group, numbers
  author-stated).
- **Vendor documentation.** OpenAI's memory FAQ, as shown in search results on 2026-12-06 (the page
  itself could not be fetched for this review), says saved memories are stored separately from chat
  history, so deleting a chat does not delete memories from it, that fully removing something means
  deleting every source it appears in, and that a log of deleted saved memories may be retained for
  up to 30 days. Treat the wording as secondary; the point is that the separation is documented
  product behaviour, not a research artefact.
- **The foundation.** Cryptographic erase is a named sanitization method in NIST SP 800-88 Rev. 2
  (September 2025), and crypto-shredding is common practice for erasure requests in systems with
  backups. Puncturable PRFs from the GGM tree are standard cryptography (Boneh and Waters 2013).
  FOUNDATIONAL.

## Code

`labs/module-16/erasure/er_memory.py`: read `derive` first (it decides what lineage exists), then
`descendants`, `build_store` and `forget`, then `GGMPuncturable` and `_record_keys_lineage`, and
last the attacker in `readable` and `recovered_secrets`. `er_evaluate.py` prints every table in this
lesson.

## Practical lab

**Lab 16.3** ([`labs/module-16/erasure/`](../../labs/module-16/erasure/README.md)): attack, defend,
measure, adapt. Offline, standard library only, a few seconds.

```bash
python labs/module-16/erasure/er_evaluate.py
python -m pytest labs/module-16/erasure -q
```

Expected shape of the output: logical deletion and plaintext closure recover all 6 secrets (the
second from the backup); per-record shredding and LinEra-style keys recover 0 only with complete
lineage when the profile is chained; the forgetting radius is about 70% for a chained session
profile and about 4% for four-turn windows; re-deriving from surviving turns restores every benign
fact and no secret.

## Exercise

1. **Find the leak first.** Before running anything, list for one secret turn every record that
   contains it or a part of it with `chained=True`. Check yourself with
   `descendants(recs, {"t<idx>"}, "complete")` and compare with the explicit set.
2. **Embeddings.** Add an `index` record per summary whose text is the summary's first 40
   characters (a stand-in for an embedding) and whose `complete` lineage you *forget* to set. Show
   which schemes now leak, and fix the writer, not the attacker.
3. **Keys in the backup.** Change `build_store` so the per-record keystore is copied into the backup
   too. Show that `shred_closure_complete` now recovers every secret, and explain why LinEra's
   frontier has the same problem if the root seed is backed up before the puncture.
4. **Cut the radius.** Change `derive` so the chained profile carries only *benign* values from the
   previous summary through a separate, per-fact record that names its own source turn as its only
   parent. Measure the radius again and check that `lineage_complete` still recovers nothing.
5. **Re-derivation cost.** Measure writer calls needed to restore benign memory after forgetting 1%
   of turns for window sizes 2, 4, 8 and 20, chained and unchained, and plot radius against calls.
6. **Guarantee box.** Write the guarantee analysis for "LinEra-style keys, but the agent's answer
   cache (prompt → response) is not part of the lineage graph", and name the attacker it misses.

<details><summary>Hint (step 2)</summary>

A record with no parents gets a key that depends on nothing you will ever puncture, and no closure
will reach it. Under complete lineage the rule is mechanical: whatever the writer read, including the
summary it indexed, is a parent. Add the summary's id to the index record's `complete` list.

</details>

<details><summary>Hint (step 3)</summary>

Crypto-shredding moves the secret from the data to the key, so the key must live somewhere that is
not backed up with the data and that supports real deletion (an HSM or KMS key with a destruction
record). For LinEra, the puncture is only forward-secure if no copy of the pre-puncture state
survives.

</details>

## Research paper

**Ameur, Mokhtari and Bouzefrane, "Forget the Lineage: Forward-Secure, Lineage-Complete Cryptographic
Erasure for LLM-Agent Memory" (2026 preprint)**, read together with **Saleh et al.,
"AfterDeleteBench" (2026 preprint)**. *Why:* AfterDeleteBench gives the measurement design
(exposed-then-deleted vs never-exposed control, reconstruction from components); LinEra gives the
definition (lineage-complete forward-secure erasure), the construction and its cost law. *Read:*
LinEra's lineage rule and the fan-in result; AfterDeleteBench's control design and its finding that
the scorer's parser can hide recoveries. *Skip on first pass:* the proofs. *Reproduce:* the lab
rebuilds the comparison on a toy writer; exercise 5 reproduces the radius trade-off. *Limits:* both
are preprints from single groups, LinEra's code has one commit and no outside evaluation, and
FORGETMENOT's product results are abstract-level so far; treat exact numbers as EMERGING. Cryptographic
erase and puncturable PRFs are FOUNDATIONAL.

## Further reading

- NIST SP 800-88 Rev. 2, the cryptographic erase section: when destroying a key counts as
  sanitization, and the conditions it depends on.
- Boneh and Waters, [Constrained Pseudorandom Functions and Their Applications](https://eprint.iacr.org/2013/352):
  puncturable PRFs from the GGM construction.
- Back to [16.2](lesson-02.md) for write provenance and trust zones, which this lesson reuses as
  lineage; [15.1](../module-15/lesson-01.md) for enforcing access before retrieval;
  [16.1](lesson-01.md) for the agent loop the memory writer sits in.

## What you should now be able to do

- Trace where a forgotten value survives in an agent memory pipeline: derived records, components,
  chained profiles, backups and residue.
- Recover forgotten synthetic secrets after logical deletion and show the backup undoing a closure.
- Implement crypto-shredding and lineage-derived keys over a puncturable PRF and measure secrets
  recovered, memory lost, key state and forget time.
- Explain why complete lineage is the condition for the guarantee, why it costs memory in
  proportion to the writer's fan-in, and how a low-fan-in writer plus re-derivation pays that cost.
