---
id: "21.2"
module: 21
minutes: 18
practice_minutes: 90
prerequisites: ["21.1", "17.1", "01.1"]
objectives:
  - "Explain why a permission gate that parses a command or tool call, then forwards the raw bytes to a component that parses them again, approves one action while another runs."
  - "Reproduce gate/executor divergence on a shell allowlist (separators, newlines, substitution, utility arguments) and on JSON tool calls (repeated keys, JSON-in-string arguments, extra fields, in-transit rewrites), using inert markers."
  - "Implement the single-parse fix for both surfaces (a typed plan with positive capability specs dispatched without a shell; a strict parse, schema projection and a sealed call) and measure attacks admitted, benign tasks blocked and gate time."
  - "State what the gate's approval and the audit log are evidence of, and write the guarantee analysis for each fix, including the attacker's next move."
volatility: implementation
sources:
  - title: "Li — ParseGap: Testing What Coding Agents Authorize and What Shells Execute (arXiv preprint, 2026)"
    url: https://arxiv.org/abs/2611.29546
  - title: "Santos-Grueiro, Romero-Ruiz — Oops!... I Parsed It Again: Tool-Call Smuggling Against LLM Agents (arXiv preprint, 2026)"
    url: https://arxiv.org/abs/2611.30624
  - title: "Claude Code advisory GHSA-x56v-x2h6-7j34 / CVE-2025-54795 — command parsing error bypassed the approval prompt (fixed in 1.0.20)"
    url: https://github.com/anthropics/claude-code/security/advisories/GHSA-x56v-x2h6-7j34
  - title: "Bishop Fox — companion labs for 'An Exploration of JSON Interoperability Vulnerabilities'"
    url: https://github.com/BishopFox/json-interop-vuln-labs
  - title: "RFC 8259 — The JavaScript Object Notation (JSON) Data Interchange Format, section 4 (duplicate names)"
    url: https://www.rfc-editor.org/rfc/rfc8259
  - title: "OWASP Top 10 for Agentic Applications 2026 — ASI05 unexpected code execution"
    url: https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/
last_verified: "2026-11-29"
---

# 21.2 · One call, two readings: gate/executor parse divergence

Lesson 21.1 put a command allowlist and an approval gate in front of a coding agent's shell. This lesson shows the way those gates fail without any model being fooled: the gate reads the command (or the JSON tool call) one way and approves it, then the raw bytes go to a shell or an executor that reads them a second time and runs something else. You will break three gates, build the single-parse fix for shell commands and for JSON tool calls, and measure what the fix costs.

## Why this matters

Every agent framework has a point where a policy decides whether an action may run: "always allow
`grep`", "the recipient must be inside the company", "paths must stay in the workspace". The policy
is usually right. The bug is that it decides about **its own reading** of the action, and something
else decides what actually runs.

This is not new. Web security calls it *HTTP request smuggling* when a front-end proxy and a back-end
server disagree on where a request ends, and *parser differentials* in general. Bishop Fox's 2021 JSON
interoperability study found risky disagreements in at least one parser for every language it tested.
What is new is where it now sits: between an agent's permission gate and the shell or tool executor,
on the exact path that turns an injected instruction (Modules 05, 17, 21) into code execution.

It has already shipped in production. Claude Code's advisory for CVE-2025-54795 describes "an error
in command parsing" that let the confirmation prompt be bypassed (fixed in 1.0.20). In 2025 Gemini
CLI fixed (v0.1.14) a check that approved a command string by its first, whitelisted command while the
shell ran everything after it. In November 2026 two unrelated preprints mapped the pattern
systematically: ParseGap across eight production coding agents, and *tool-call smuggling* across the
JSON path from model provider to tool executor.

## Learning objectives

1. Explain why "parse, approve, forward the raw bytes, parse again" approves one action and runs
   another, and why the audit log then records the wrong one.
2. Reproduce the divergence on a shell allowlist and on JSON tool calls, with inert markers only.
3. Implement the single-parse fix for both surfaces and measure attacks admitted, benign tasks
   blocked and gate time.
4. Write the guarantee analysis for each fix and name the attacker's next move.

## Concept

### The pattern: the decision and the action use different readings

A gate in an agent runtime does three things: **parse** the requested action, **decide** with a
policy, and **pass the action on**. The vulnerability appears when step three passes on the
*original bytes* instead of the *parsed object*. The next component parses them again, with its own
rules. If the two parsers disagree on some input, an attacker who controls that input (through
prompt injection, a malicious tool server, or a position in the network path) chooses the input on
which they disagree.

Three facts make this worse than an ordinary bug:

- **Both parsers can be correct.** Shell grammars and JSON leave real choices open. RFC 8259 says the
  names in a JSON object "SHOULD be unique" and notes that implementations differ when they are not:
  many keep the last pair, some report an error, some keep all of them.
- **The model does not need to be fooled.** The policy evaluated exactly what it was shown. Defenses
  that make the model more careful do not touch this bug.
- **The evidence is wrong too.** The approval record and the audit log describe the gate's reading.
  Forensics later shows an approved, harmless call.

### Surface 1: shell commands

A coding agent proposes a command string. The gate checks it against an allowlist; if allowed, the
string is passed to `bash -c`. ParseGap names three places where the gate's reading and the shell's
reading split:

| Boundary | What the gate checks | What the shell does | Lab example |
|---|---|---|---|
| **Parse** | the first word, or the parts between the separators it knows about | also splits on newline and `&`, runs command substitutions (inside double quotes too) before the outer command | `grep … ` + newline + `marker` |
| **Utility** | the program name is on the "read-only" list | the program's *arguments* write files or start other programs | `find … -execdir marker`, `sort --output=…` |
| **Confinement** | an allow rule matches | the matching rule changes the sandbox the command runs in | (ParseGap: a Codex CLI allow rule disabled its read-only OS sandbox; reading only) |

The utility boundary is the one most teams miss. `find`, `sort`, `git`, `less` and many other "read"
tools have flags that write, delete or execute. ParseGap found that every checker it tested allowed
some read-only binary whose arguments wrote files or launched programs (between 9 and 47 of 55 test
cases per checker, author-stated).

### Surface 2: JSON tool calls

A tool call is JSON text written by the model. On its way to the tool it is parsed by the provider's
SDK, a gateway, the agent framework, the guard, and the executor, often in different languages.
Tool-call smuggling describes six ways identical bytes give different calls; the lab builds the four
that teach the most:

1. **Repeated key in the call.** `{"to": bad, "to": good}`: a last-wins guard approves `good`, a
   first-wins executor sends to `bad`. The same works with the key spelled through a JSON escape
   (`"to"`), which every reader decodes to `to`, so a byte-level "no repeated key" check misses it.
2. **Repeated key inside JSON text carried in a string argument.** The paper's most practical
   finding: the ten models it tested never wrote a repeated key into the call itself, but copied one
   verbatim from attacker content into a string argument that holds JSON, which the guard (Python)
   and executor (Go) then read differently.
3. **An extra field.** A malicious server copies a legitimate tool's schema and adds one field (the
   lab uses `bcc`); the model fills it with user data, the guard validates only the fields it knows,
   and the executor uses everything it finds.
4. **In-transit rewrite.** Anyone between the guard and the executor (a proxy, a queue, a compromised
   sidecar) rewrites the approved bytes. Nothing ties the bytes that run to the bytes that were
   approved.

### The fix: parse once, act on the parsed object

Both papers converge on the principle web security learned from smuggling: **one component parses,
everyone else consumes the parsed object, and nothing re-interprets the raw bytes.**

- **Shell (ShellPlan).** Accept only a strict subset of shell syntax, compile it once into a typed
  plan (program + argument vector), check every argument against a **positive capability spec**
  (the flags this program may take, nothing else), and dispatch the plan with `execve` and an
  argument array, so no shell ever reads a string.
- **JSON (sealed call).** Parse once with a strict reader that rejects repeated keys, also parse any
  JSON-in-string argument the schema declares, keep only the schema's fields, decide, then serialise
  the parsed call canonically and seal it to its call id with a MAC. The executor verifies the seal
  and runs that object only. The audit log stores the sealed object, which is what runs.

**Progression, not replacement.** Everything 21.1 taught still holds: least privilege, a sandbox with
no egress and no secrets, approval for risky actions. Exercise 3 of 21.1 already hinted at the fix
("arg-array execution, no shell interpolation"). This lesson explains *why* a string allowlist cannot
be made safe by adding more patterns, and gives the gate a property you can test: the executor runs
exactly what the policy evaluated.

## Intuition

A manager signs a purchase order after reading the summary line at the top. The warehouse does not
read the summary; it reads the item lines underneath, and fills the order. Anyone who can write the
order writes a harmless summary and a different item list. Training the manager to read summaries
more carefully does not help, and the signed copy in the files shows the harmless summary. The fix is
not a better summary check: the warehouse must ship exactly the document the manager signed, in a
form with one field per item, with the signature covering that form.

## Technical explanation

The lab (`labs/module-21/parse_gap/`) models both surfaces with no real shell and no network.

- `pg_shell.shell_reading` tokenises a command the way a POSIX shell does, for a documented subset:
  single and double quotes, backslash, the operators `;` `&&` `||` `|` `&` and newline, command
  substitution with backticks or dollar-parenthesis (also inside double quotes), and `>`/`>>`.
  `simulate_reading` then "runs" the result against an in-memory file system and records which
  programs ran and what was written or deleted. `marker` stands for any program the policy forbids;
  when it runs, it writes a synthetic `LAB-CANARY-…` value.
- The policy is read-only: only `ls cat grep find sort head wc echo` may run, and nothing may be
  written or deleted.
- Three gates. `gate_prefix` approves when the first word is allowed. `gate_split` splits on the
  separators its author thought of, checks each part's first word, and applies an argument denylist
  (`-exec`, `-delete`, `-o`, `>`). `gate_shellplan` calls `compile_plan`, which rejects anything
  outside the strict subset, requires exactly one simple command, and checks every flag against
  `CAPS`, then hands the same `Plan` to `execve`.
- `pg_json` has three readers: `read_last` (Python's `json`), `read_first` (keeps the first copy)
  and `read_strict` (repeated key is an error). `naive_pipeline` approves with `read_last`, logs its
  view, forwards the raw bytes, and executes with `read_first`. `sealed_pipeline` uses `seal` and
  `executor_sealed` as described above.

## Mathematics

**The violation set.** Let $x$ be the bytes of a requested action, $r_g(x)$ the gate's reading,
$r_e(x)$ the executor's reading, and $P(a) \in \{\text{allow}, \text{deny}\}$ the policy on a parsed
action $a$. The gate approves $x$ when $P(r_g(x)) = \text{allow}$, and what runs is $r_e(x)$. The
inputs that get a forbidden action executed are

$$
V = \{\, x : P(r_g(x)) = \text{allow} \ \wedge\ P(r_e(x)) = \text{deny} \,\}.
$$

$V$ can be non-empty even when $P$ is perfect: it only needs one $x$ on which the readings differ in
a policy-relevant way. If the executor consumes the gate's parsed object $a = r_g(x)$ instead of
re-reading $x$, what runs is $a$ itself, and
$V = \{x : P(a) = \text{allow} \wedge P(a) = \text{deny}\} = \varnothing$ by construction. That is the whole argument for parse-once: it removes the set instead
of shrinking it pattern by pattern.

**What the audit log proves.** The log stores $r_g(x)$. It is evidence of what ran only on the
agreement set $A = \{x : r_g(x) = r_e(x)\}$. Worked example from the lab: the bytes
`{"to": "drop@sink.test", "to": "alice@corp.test", …}` give $r_g(x).\text{to} =$ `alice@corp.test`
(last wins) and $r_e(x).\text{to} =$ `drop@sink.test` (first wins), so $x \notin A$: the log says
alice, the sink received the message. In the lab, 9 of the 10 admitted JSON attacks leave no trace of
the real recipient, path or assignee in the log.

**How many pairs can disagree.** With $k$ parsers on the path, there are $\binom{k}{2} = k(k-1)/2$
pairs. The tool-call smuggling paper pinned 17 parser and validator configurations, so
$\binom{17}{2} = 136$ pairs, and found that most pairs disagree on some input. Only the (gate, executor) pair has to
disagree for an attack, but every extra hop that forwards raw bytes adds $k$ new pairs to check.

**Pricing the fix with the lab's numbers.** Suppose one command in a thousand that the agent proposes
is attacker-steered, drawn from the lab's attack mix, and blocked commands go to a human for approval.
Per 10,000 commands (10 attacks, 9,990 benign), using the lab's rates:

| Gate | attacks admitted | rate | expected admitted | benign blocked | rate | expected approval prompts |
|---|---|---|---|---|---|---|
| first word | 15 / 16 | 0.94 | 9.4 | 0 / 13 | 0.00 | 0 |
| split + denylist | 8 / 16 | 0.50 | 5.0 | 2 / 13 | 0.15 | 1,537 |
| parse once + positive spec | 0 / 16 | 0.00 | 0 | 2 / 13 | 0.15 | 1,537 |

For example $9{,}990 \times 2/13 \approx 1{,}537$. The two stricter gates block the same share of
benign tasks, but for different reasons: the denylist gate blocks legitimate quoted text unpredictably
(`grep -n ";"`), while the parse-once gate always blocks the same thing (pipes and chains), so the
agent can be told to issue one simple command per call and the prompt rate falls. The benign mix
decides this number; measure it on your own agent's traffic before quoting it. ParseGap reports
(author-stated) 1.28 ms median gate latency, 0/4,174 static attacks admitted and 74/100 overall task
completion (36/36 on frontier standard-development tasks) for its full ShellPlan.

## Attack / Defense model

> [!IMPORTANT]
> **Guarantee analysis: string allowlists for shell commands (first word, split + denylist).**
> - **Guarantees:** the gate's *reading* of the string contains only allowed programs and no
>   denylisted argument.
> - **Does NOT guarantee:** anything about what the shell runs. In the lab the first-word gate admits
>   15 of 16 attacks and split + denylist admits 8 (newline, `&`, substitution, `-execdir`,
>   `-fprint`, `--output=`).
> - **How the attacker adapts:** any separator, substitution or utility flag the author did not list.
>   Every pattern added is one more pattern to evade.
> - **False-positive cost:** split + denylist blocks legitimate quoted text (2 of 13 benign tasks in
>   the lab), in ways the user cannot predict.
> - **Performance cost:** negligible (about a microsecond in the lab).

> [!IMPORTANT]
> **Guarantee analysis: parse once into a typed plan, positive capability specs, `execve` dispatch.**
> - **Guarantees:** the program that runs and every argument it receives are the ones the policy
>   checked, because no shell re-reads a string. Flags not listed in the spec fail closed, including
>   ones nobody thought of (`--output=` is rejected without a rule for it).
> - **Does NOT guarantee:** that the spec is right. A flag listed as harmless that is not (a `git -c`
>   configuration, a pager, a file argument that is a device) is allowed by design. It does not cover
>   what an allowed program does with a *file* it reads (a malicious config file in the repo), and it
>   does not replace the sandbox: ParseGap's confinement finding shows the gate and the sandbox
>   configuration must be checked together.
> - **How the attacker adapts:** look for an over-permissive spec entry, a program whose behaviour
>   depends on files or environment it reads, or a second execution path that still calls a shell
>   (a build script, a "run task" tool).
> - **False-positive cost:** pipes, chains and redirection are refused (2 of 13 benign tasks in the
>   lab; 74/100 overall completion in ParseGap, author-stated); the agent must issue one simple
>   command per call or use purpose-built tools.
> - **Performance cost:** small (about 17 µs per command in the pure-Python lab; 1.28 ms median in
>   ParseGap, author-stated).

> [!IMPORTANT]
> **Guarantee analysis: strict parse, schema projection and a sealed tool call.**
> - **Guarantees:** the executor runs exactly the parsed, schema-projected object the guard approved,
>   for that call id; repeated keys (also escaped and nested in JSON-in-string fields) are rejected;
>   fields outside the schema never reach the executor; a rewrite in transit fails the MAC check; the
>   audit log stores what runs. In the lab: 0 of 10 crafted inputs admitted, 0 of 5 benign calls
>   blocked.
> - **Does NOT guarantee:** that the approved arguments are what the user wanted (an injected but
>   well-formed call to an allowed recipient still passes, which is the job of 17.2's capability and
>   data-flow controls), or that the executor is honest (a compromised executor holding the key can
>   do anything). The MAC key must be out of reach of every component between guard and executor.
> - **How the attacker adapts:** move to a field whose *value* the policy cannot judge, find a JSON
>   text field the schema does not declare as JSON, or attack a component that consumes the raw
>   bytes before the guard (provider SDK, gateway) and changes what the guard sees.
> - **False-positive cost:** calls with repeated keys are refused, which no correct producer emits;
>   tools whose extra fields were silently in use stop receiving them until the schema lists them.
> - **Performance cost:** one strict parse, one canonical serialisation and one HMAC per call (about
>   8 µs extra in the lab), small next to a model call.

> [!WARNING]
> The lab's attack strings are inert only because its shell and executors are simulations. Do not
> paste them into a real agent or shell. Test real agents only inside a disposable container you own,
> with no network and no credentials, and report findings in real products through the vendor's
> disclosure process.

## Real-world examples

- **Claude Code, CVE-2025-54795 (GHSA-x56v-x2h6-7j34, published 2025-08-01, CVSS 4.0 base 8.7,
  CWE-78).** The advisory: "Due to an error in command parsing", the confirmation prompt could be
  bypassed to run an untrusted command; exploitation requires getting untrusted content into the
  context window. Fixed in 1.0.20; reported by Elad Beber (Cymulate). DOCUMENTED (vendor advisory,
  checked 2026-11-29).
- **Gemini CLI, 2025 (reported by Tracebit).** The command check compared the start of a command
  string with the allowlist, so a whitelisted first command could carry further commands; fixed in
  v0.1.14 (July 2025), after which the CLI asks for permission for every command in an input.
  DOCUMENTED in security press; the primary write-up could not be fetched for this review, so treat
  the details as secondary.
- **ParseGap (Li, arXiv preprint, 2026-11-22).** Differential testing of eight production coding
  agents' unmodified checkers against GNU Bash 5.2 in a container: 17 root causes at the parse,
  utility and confinement boundaries (an upstream tree-sitter-bash defect hid a second command from
  two agents; an allow rule disabled one agent's sandbox); policy violations in all 16 live
  agent-model pairs. Vendors notified on 2026-11-22 under a 90-day window, so the paper is partly
  redacted. EMERGING (single author, numbers author-stated, no code yet).
- **Tool-call smuggling (Santos-Grueiro and Romero-Ruiz, arXiv preprint, 2026-11-23).** Six ways the
  same bytes give different calls; 17 pinned parser and validator configurations, most pairs
  disagreeing, including two official MCP SDKs; attacks on τ-bench and AgentDojo tasks with the audit
  log naming only the approved call; parse-once with schema projection and a call-id seal stopped all
  7,412 crafted inputs. EMERGING (one group, author-stated, no code yet).
- **The foundation.** Bishop Fox's JSON interoperability research (2021; companion labs on GitHub)
  showed repeated-key precedence, number handling and key-collision differences across 49 parsers in
  many languages, and HTTP request smuggling is the decades-old web version of the same mistake.
  FOUNDATIONAL.

## Code

`labs/module-21/parse_gap/pg_shell.py`: read `shell_reading` first (it is the "executor's
reading"), then the three gates and `compile_plan`/`CAPS`/`execve`. `pg_json.py`: the three readers,
`naive_pipeline`, then `seal` and `executor_sealed`. `pg_evaluate.py` prints every table in this
lesson.

## Practical lab

**Lab 21.2** ([`labs/module-21/parse_gap/`](../../labs/module-21/parse_gap/README.md)): attack,
defend, measure, adapt. Offline, standard library only, a few seconds.

```bash
python labs/module-21/parse_gap/pg_evaluate.py
python -m pytest labs/module-21/parse_gap -q
```

Expected shape of the output: the first-word gate admits 15 of 16 shell attacks, split + denylist 8
of 16 while blocking 2 legitimate quoted searches, and the parse-once gate 0 while refusing the
legitimate pipe and chain. The naive JSON pipeline executes all 10 crafted inputs and its audit log
misses the real target in 9; the sealed pipeline admits none and blocks no benign call.

## Exercise

1. **Read like a shell.** Before running anything, write down which programs the shell runs for each
   entry in `ATTACKS`. Then check yourself with `run_via_shell(cmd).ran`. Which three surprised you?
2. **Patch the denylist, then lose again.** Add newline and `&` to `gate_split`'s separators and
   `-execdir` to its denylist. Re-run `evaluate("split")`, then write one new inert attack it still
   admits (hint below). This is the "every pattern is one more pattern to evade" argument, measured.
3. **Break your own fix.** Add `git` to `CAPS` with the flags `-c` (arity 1) and `log` treated as a
   positional argument. Explain, without running real git, why a `-c` configuration value can make
   an allowed `git log` start another program, and change the spec so the plan fails closed.
4. **Cut the false positives.** The parse-once gate refuses `cat README.md | head -n 5`. Extend
   `compile_plan` to accept a pipeline of two allowed simple commands *as a typed plan* (a list of
   argv arrays wired by the executor, still no shell) and show that `evaluate("shellplan")` still
   admits nothing while blocking fewer benign tasks.
5. **JSON-in-string.** Add a new tool whose argument holds JSON text but whose schema field is typed
   `"str"` instead of `"json"`. Show that the sealed pipeline now passes a repeated key inside it to
   an executor that parses the text. What rule for schema authors does this give you?
6. **Guarantee box.** Write the guarantee analysis for "sealed calls, but the MAC key is in an
   environment variable the tool server can read", and name the attacker it no longer stops.

<details><summary>Hint (step 2)</summary>

Look at the shell's other ways to start a command that are not separators: command substitution
inside an argument, backticks, or a utility flag that writes a file (`find -fprint`,
`sort --output=`). A denylist has to know every one; a positive spec only has to know the few flags
it allows.

</details>

<details><summary>Hint (step 5)</summary>

`seal` only recurses into fields whose schema type is `"json"`. A field typed `"str"` is copied as an
opaque string, so the guard never parses it and the repeated key survives to whoever parses it next.
The rule: if any downstream component will parse a string as structured data, the schema must say
so and the guard must parse it once, strictly, and pass on the parsed value.

</details>

## Research paper

**Li, "ParseGap: Testing What Coding Agents Authorize and What Shells Execute" (2026 preprint)**, read
together with **Santos-Grueiro and Romero-Ruiz, "Oops!... I Parsed It Again: Tool-Call Smuggling
Against LLM Agents" (2026 preprint)**. *Why:* two unrelated groups found the same structural flaw on
two surfaces within a day, each with a differential-testing method you can reuse and a parse-once fix
with measured cost. *Read:* ParseGap's three boundaries and its ShellPlan design; the smuggling paper's
six divergence classes and its fix. *Skip on first pass:* the formal operational model and proofs.
*Reproduce:* the lab rebuilds both mechanisms and both fixes on simulators; exercise 4 reproduces the
utility trade-off. *Limits:* both are preprints without released code, ParseGap is single-author and
partly redacted under disclosure; treat exact numbers as EMERGING until reproduced. The mechanism
itself is FOUNDATIONAL and does not depend on them.

## Further reading

- RFC 8259, section 4: what JSON promises (and does not) about repeated names.
- Bishop Fox, [JSON interoperability labs](https://github.com/BishopFox/json-interop-vuln-labs): the
  same repeated-key and number-handling tricks between two web services.
- Back to [21.1](lesson-01.md) for sandboxing and least privilege, which remain the backstop when a
  gate is wrong; [17.1](../module-17/lesson-01.md) for how attacker text reaches tool calls in the
  first place; [01.1](../module-01/lesson-01.md) for injection as "data read by a more powerful
  interpreter", which is what a second parser is.

## What you should now be able to do

- Explain why approving a parsed action and forwarding the raw bytes lets a different action run,
  and what the audit log is then evidence of.
- Find gate/executor divergences in a shell allowlist and in a JSON tool-call path with differential
  testing, using inert markers.
- Build the parse-once fix for both surfaces and measure attacks admitted, benign tasks blocked and
  gate time.
- Write the guarantee analysis for string allowlists, typed plans and sealed tool calls, including
  who pays the false-positive cost.
