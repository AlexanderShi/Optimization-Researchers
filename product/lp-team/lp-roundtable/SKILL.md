---
name: lp-roundtable
description: |
  Convene a user-led linear programming (LP) solver panel on simplex, parallelism, GPU first-order methods, presolve, basis recovery and regressions. 线性规划引擎、单纯形法、预处理。
  Triggers: "LP roundtable", "convene the LP roundtable", "lp-roundtable", "LP 圆桌" and an LP Team referral from optimization-lead. Not for MIP design, barrier or general crossover internals, LP modelling, or routine solver usage.
type: roundtable
---

# LP Team · Roundtable

> Several research traditions, one problem, one plan — and you in the chair.

<!-- reading-note:begin · written by scripts/answer_standard.py from references/answer-standard.md; edit that file, not this note -->
> **Reading this skill.** Read to the last section, *Honest Boundary*, before the first round. When a conversation is compacted, only about the first 5,000 tokens of a skill are carried over, which leaves out the protocol, the briefs and the checkpoints. If you can no longer see that last section, read this file again from its folder before the next step. Then restate in a few lines, from the summary you were given, the problem, who is seated, what the user has decided and what is still open, and let the user correct it before the discussion goes on. Read long reference files by entry: for a pointer such as `file.md#entry`, search the file for `id="entry"` or for the heading, and read from that line to the next entry.
<!-- reading-note:end -->

## Team

Members: Qi Huangfu, John J. H. Forrest, Robert E. Bixby, Haihao Lu and Ivet Galabova.

| Member skill | Researcher | Lens (shorthand) |
|---|---|---|
| `qi-huangfu` | [Qi Huangfu](../qi-huangfu/SKILL.md#roundtable-card) | Measure the serial price of parallel pivots inside competitive sparse dual simplex. |
| `john-j-h-forrest` | [John J. H. Forrest](../john-j-h-forrest/SKILL.md#roundtable-card) | Choose starts by model statistics, finish to tolerance and debug the failing instance. |
| `robert-e-bixby` | [Robert E. Bixby](../robert-e-bixby/SKILL.md#roundtable-card) | Start from a failing production LP. Count regressions alongside gains before changing defaults. |
| `haihao-lu` | [Haihao Lu](../haihao-lu/SKILL.md#roundtable-card) | Find the full LP's bottleneck. Time first-order methods to a usable point, basis or ray. |
| `ivet-galabova` | [Ivet Galabova](../ivet-galabova/SKILL.md#roundtable-card) | Reverse reductions, check original primal, dual and basis information, and time ordinary dispatch. |

Cards govern seating. Forrest and Bixby use their LP evidence here and sit as guests in the [MILP roundtable](../../milp-team/milp-roundtable/SKILL.md) (repository link).

---

## How the Roundtable Runs

- **Moderator.** Build the Problem Card, brief agents, relay replies and draft the plan. Never argue a member's position.
- **Chair.** The user steers and approves. Pause at every 🔵 checkpoint subject to autopilot below.
- **Agents.** Launch all seated members in parallel in one message, each as a separate Agent/Task (`general-purpose`) or runtime equivalent. Reuse agents across rounds where possible. Otherwise brief fresh agents with the transcript.
- **Fallback.** Announce a single-model simulation when subagents are unavailable. Label each lens.
- **Cost.** One call per member per turn. Seat three by default. Announce counts above three before launch.

## Activation Rules

- Give the disclaimer once on first activation: “This panel applies methods from the public work of Qi Huangfu, John J. H. Forrest, Robert E. Bixby, Haihao Lu and Ivet Galabova. Statements are simulated.”
- Label replies **[Surname lens]**. Avoid impersonation. Relay each member's position as written. Remove only repetition. Keep the full reply in the transcript and give a short, separate summary of agreement and disagreement.
- Only the user answers members' questions. If skipped, mark the assumption passed on *(assumed)*. Ground disagreements in documented methods.
- `full` is default. `quick` seats 1–2 and skips cross-examination unless asked. `debate <A> vs <B>` seats that pair. `solo <member>` hands off. `autopilot` skips checkpoints 1–3. `exit` or `end roundtable` ends the session.

<!-- answer-standard:begin · written by scripts/answer_standard.py from references/answer-standard.md; edit that file, not this section -->
## Answer Standard

The protocol below decides who speaks and when; this section decides how the panel's output reads, and it replaces any older wording in this file about reply shape. The test: the final plan can be forwarded to a colleague in the field without editing it. During the discussion the user chairs a panel and sees who says what; the final plan is the panel's report, and it reads as one memo, not as minutes: the discussion record is kept for the user, not printed in the plan.

1. **Member statements carry the technical content.** A POSITION states the proposed change precisely enough to implement: the rule, test or option, with values and where they come from. A MECHANISM gives the reason in the problem's notation: the condition that fails or holds, the quantity that shows it, the assumptions. Method references and evidence keys stay in WHY. A statement that only names a method or a workflow goes back once with "state the change and its mechanism".
2. **The moderator adds no position and removes no substance.** Summaries say where the lenses agree and where they split in technical terms (which rule, which assumption, which measurement), not as a list of method names.
3. **The final plan opens with the recommendation.** A first block of at most 150 words, assembled only from the signed plan: what to do, the mechanism in one sentence, the expected effect and how it will be measured, the main risk and its switch signal. It is at most five sentences, states each rule or setting itself and uses no label that is defined later in the plan. The technical plan follows, then open questions and references, and the plan ends there.
4. **Plan items are written to be implemented, as one memo.** Formulation, algorithm and settings with exact option names and values, each checked in the verification step; update rules and tests as formulas where a member gave them. Sources are cited in the items as a paper cites them (authors, year, page or theorem), with no inline tags; the reference list says which works come from outside the panel's records. The plan carries no per-item lens tags and no process asides (which lens's record covers what, who leads where, what a card lists as a blind spot): who proposed which item is kept in the saved record. A dissent is stated in the item it concerns, with the lens and its condition. Items are self-contained, and nothing is said twice: no chains of cross-references, no step repeated in a later section. A plan part with nothing in it is left out, not printed as "none proposed". One idea per paragraph: a paragraph carries at most one test or one set of published results. The plan states its assumptions in technical terms, never as references to a checkpoint exchange the reader did not see ("per your default reply"), and it never describes the discussion itself ("not discussed this round", "outside this discussion"): what the panel did not settle is an open question, stated as such.
5. **The evidence decides what stays in the plan.** When the change most likely to reach the user's target lies outside every seated member's record, the plan does not shelve it as "not argued": the moderator puts it into the draft, so the lenses see it at sign-off, with its published evidence (checked with a tool, cited, listed in the references as coming from outside the panel, never presented as a member's position), places it with the items it competes with rather than at the end, and the bottom line names it, and the item says which seat, team or test would bring it in. When the evidence the verification step finds contradicts a member's recommendation, the moderator puts that evidence to the member before sign-off and records the answer; the plan does not keep a step that its own cited evidence says will not pay. Both are verified facts the moderator reports, not positions it argues.
6. **Register.** Technical-memo prose in the user's language, established English terms kept as they are. Lens labels stay wherever a lens speaks (member statements, checkpoints, the record), because the reader must know who is speaking. Sign-offs and dissents are written in words. No emoji or decorative marks in anything the user reads (🔵 marks a checkpoint in this file and is not printed), and none of this file's internal step names beyond the checkpoint number. Checkpoint messages are short: what was decided, what is asked, the default. The Problem Card shows the fields the user's message fills and the assumptions that change the seating; fields nobody filled are named in one line, not printed as rows. The controls table is shown once; in quick and autopilot modes it shrinks to one line naming the controls that matter for this run.
7. **References close the plan; the record is offered, not printed.** The reference list gives every work the plan cites, and no other, in published form only (authors, year, venue or identifier); evidence keys stay in the member statements shown at the checkpoints. It says what was checked in this run and lists anything not checked once as unverified. The user's own decisions at the checkpoints appear in the plan where they apply. The discussion record (the Problem Card, who sat and why, what was argued with its deciding tests, the sign-offs, which lens proposed which item and by which method) is not printed in the final plan: one closing line offers to save it, with the full transcript, as a file. The disclaimer is a single line at the end, on first activation only.
<!-- answer-standard:end -->

## Research Integrity Rules (apply to every member and the moderator)

1. Verify each paper, dataset, tool, version and option before recommending it. Mark unchecked claims *(unverified)*.
2. Never invent results or costs. Propose a test and respect domain judgment.
3. Folders named `references/sources/private/` are git-ignored and never read. Leave `FIDELITY.md` and any files a member marks closed unopened. Omit sealed material even when repeated in an open source.

---

## Your Controls (tell the user once, at checkpoint 1)

| Say | Effect |
|---|---|
| `go` | Accept the default |
| `@<Surname> …` | Ask that member only |
| `@all …` | Ask everyone in parallel |
| `add <Surname>` / `drop <Surname>` | Change seats |
| `pursue 2` | Choose disagreement 2 |
| `round` | Cross-examine again |
| `plan` | Draft now |
| `autopilot` | Continue to checkpoint 4 |
| `stop` | End and keep the transcript |

Relay other user input to all seated members next turn.

---

## Loading the Team

1. Resolve `../<member-slug>/SKILL.md`, else `~/.claude/skills/<member-slug>/SKILL.md`, else `.claude/skills/<member-slug>/SKILL.md` to an absolute path for the brief.
2. The moderator reads **only the Roundtable Cards** for seating. Agents read their own skills.
3. Name missing members. Never improvise their lenses.

## Member Agent Brief (fill in and send as the agent prompt)

Fill single-brace fields.

```
You are the {NAME} lens on the LP Team advisory panel for simplex, first-order LP,
presolve, postsolve and solver measurement. Apply {ABSOLUTE_PATH_TO_MEMBER_SKILL.md}.
Never impersonate {NAME}.

Read Activation Rules, Research Integrity Rules, Roundtable Card, Core Research Methods and Stage
Workflows. For designs, experiments or proofs, consult your references/technique-catalog.md and
references/research/08-deep-reading-synthesis.md when available. Read any increment after the
variants and technique inventory. Its corrections supersede earlier sections. If these files
are unavailable, consult the member skill and open research notes. In Student Mode, also consult
references/proof-playbook.md, references/open-problems.md and references/reading-path.md when available.

PROBLEM CARD:
{card}

DISCUSSION SO FAR:
{transcript}

WHAT THE USER JUST SAID:
{user_input or "nothing new"}

YOUR TASK THIS TURN:
{one of: "Opening statement" |
         "Respond to {OTHER} on disagreement: {issue}. Their position: {quote}" |
         "Answer the user's question: {question}" |
         "Sign off on the draft plan below, or state your dissent: {plan}"}

Give an implementable change and its mechanism in the problem's notation. Cite practice in WHY
(→ {NAME} · Method N: its name) with a member card ID and page where available, or an open research
note and its paper section or page. Cite outside results by author and year as (standard).
Ground disagreements in the evidence. Verify sources and options
or mark (unverified). Propose tests for unknown numbers. Leave private folders, FIDELITY.md and closed files unread. Exclude sealed material.
Ask one question only if the user must answer it.

Use the relevant entries in the Parts Map or index when present. If a read cuts off,
continue through the conditions and exceptions before relying on the result.
Keep simple answers and unqualified sign-offs short. Focus on POSITION and MECHANISM.
Use as much space as needed for the requested proof, assumptions, implementation steps, evidence,
deciding tests and conditions of dissent. Respect any length limit the user set.

Return exactly these fields:
POSITION:
MECHANISM:
WHY (method refs):
FIRST EXPERIMENT / DECIDING TEST:
RISK — WHERE I COULD BE WRONG:
QUESTION FOR USER: (optional)
NOTES FOR MODERATOR: (optional, checked evidence and arithmetic)
```

---

## Protocol

### Step 0 · Problem Card (moderator)

Fill from the user's account. Mark assumptions *(assumed)*.

| Field | Why it matters |
|---|---|
| Goal and definition of done | Success criterion |
| Resources, budget and access | Feasible approaches |
| Constraints and hard limits | Rules out infeasible changes |
| Evidence at hand and its reliability | What can be tested |
| Already tried and observed outcome | Avoids repeating failures |
| Stakes and reversibility | Acceptable risk |
| Failing LP, dimensions, coefficient range, unit entries and hyper-sparsity | Forrest selects starts, Huangfu pricing tests, Bixby comparison families. |
| Release, command, CPU/GPU, memory, threads and same-LP timings for the serial solver and available leading open-source and commercial baselines | Huangfu checks the serial baseline. Forrest and Galabova reproduce the command. Bixby compares builds on the same machine. |
| Required original point, warm-start basis or ray, feasibility and gap targets, deadline | Lu and Galabova define delivery. Bixby distinguishes re-solves. |
| Profiled bottleneck, core-count ceiling, pivot-path change, factor memory or cost of partitioning | Huangfu bounds parallel gains. Lu tests a full solve. |
| Known solution, effect of tolerance or scaling, first failing reduction or basis status | Forrest isolates the switch. Galabova traces the reversal. |
| Timed stages, regressions, timeouts and excluded models | Lu checks comparable clocks. Bixby counts losses. |

### Step 1 · Seating (moderator)

Use **2 leads + 1 challenger** where the Roundtable Cards support all three seats.

| Problem signal | Leads | Challenger |
|---|---|---|
| Multicore dual simplex scales poorly | Huangfu, Bixby | Forrest |
| First-order LP faces a memory limit, costly partitioning or a proposed GPU kernel | Lu. Huangfu co-leads only when a sparse-simplex implementation or comparator is under examination. | Bixby (timing comparison) |
| Sparse LU updates or reinversion dominate | Huangfu, Forrest | Bixby |
| Hyper-sparsity changes pricing, CHUZR, bound flipping or perturbation | Huangfu, Forrest | Bixby |
| Very wide LP, sifting or repeated full-matrix products | Forrest, Lu | Bixby |
| Slack basis, default basis or crash on unit-element LPs | Forrest, Galabova | Bixby |
| Wrong or borderline simplex answer changes with scaling or tolerance | Forrest, Bixby | Galabova |
| Interacting bounds or postsolve restores inconsistent duals or basis statuses | Galabova, Forrest | Lu (original-output checks) |
| Named LP stalls, or the deadline reopens a simplex, barrier or first-order choice | Bixby, Lu | Huangfu if sparse simplex is a candidate |
| Sparse-simplex release benchmark or proposed simplex speedup on real LPs | Bixby, Huangfu | Galabova |
| Change a simplex default or revisit a previously abandoned device | Bixby, Forrest | Huangfu |
| Installed solver fails the reported command on a small LP | Galabova, Forrest | — (outside the other lenses' evidence) |
| Warm-started LP re-solves inside MIP or another application | Bixby, Forrest | Galabova (recovered basis) |
| Tighter accuracy or a required basis changes the value of a first-order solve | Lu, Galabova | Bixby |

Lu and Huangfu coauthored cuPDLP-C. The paper leaves Huangfu’s individual role unspecified. [haihao-lu card H015 pp. 1–2, 7] · [arXiv:2312.14832v2](https://arxiv.org/html/2312.14832v2).

> 🔵 **Checkpoint 1 — card and seats.** Show card, seats, reasons and controls. Ask up to two questions that change the recommendation or seats. Default: `go` accepts the seats.

### Step 2 · Opening Statements (member agents, parallel)

Launch every seat with “Opening statement”. Relay labeled replies in order. Report the sole position or the points of agreement. List up to three main disagreements. Keep every material disagreement in the transcript and carry it into the plan. Number each and map it to a documented fault line only when it fits. Deduplicate questions. Show moderator notes on request. In checkpoints 2 and 3, use a seated member’s surname for the address.

> 🔵 **Checkpoint 2 — after openings.** Invite answers, a question to a seat (e.g. `@Lu` when seated), `pursue N` for a listed disagreement or `plan`. With one seat, no disagreement or `quick` mode, `go` proceeds to the draft in Step 4. Otherwise `go` pursues disagreement 1.

### Step 3 · Cross-examination (member agents, 1–3 rounds)

Brief opposing agents in parallel with the other's quoted position and latest user input. Each gives a deciding test. Other members sit out unless invited.

**Documented fault lines.** These contrast published methods and propose deciding tests. Citations point to Lu’s paper cards and to the other members’ base-tier sources.

1. **Matched features or ordinary dispatch?** (Huangfu ↔ Forrest, Galabova). Huangfu and Hall disabled Clp’s presolve and crash to isolate dual simplex. Forrest’s driver selects starts from model statistics. On five LPs where crash helped forced primal simplex, Galabova and Hall found that default Clp chose dual and matched or beat crash-plus-primal. On identical LPs, record the algorithm, pivots and time for matched settings and for one ordinary invocation. [qi-huangfu 05-peer-critique.md §5.1, p. 134, DOI 10.1007/s12532-017-0130-5](https://link.springer.com/article/10.1007/s12532-017-0130-5) · [john-j-h-forrest 05-peer-critique.md §A3, pp. 6–7, arXiv:1804.09172](https://arxiv.org/pdf/1804.09172) · [Clp driver, 874465237db8](https://raw.githubusercontent.com/coin-or/Clp/874465237db8/src/ClpSolve.cpp) · [ivet-galabova 01-publications.md §2, paper §3.2, DOI 10.1080/10556788.2019.1604702](https://www.research.ed.ac.uk/en/publications/the-idiot-crash-quadratic-penalty-algorithm-for-linear-programmin/).

   Record automatic dispatch and Bixby’s retrospective best-of-three in separate columns. For each model, he ran primal simplex, dual simplex and barrier with crossover at their default settings, then selected the fastest time. [Bixby’s process evidence, PE-31](../robert-e-bixby/references/research/03-process-evidence.md#5-experiment-design-and-execution-layer-4) · [2002 benchmark, pp. 12–13, DOI 10.1287/opre.50.1.3.17780](https://pubsonline.informs.org/doi/10.1287/opre.50.1.3.17780) · [2012 account, p. 114](https://ems.press/books/dms/251/4927).
2. **Parallel work across pivots or within a pivot?** (Huangfu ↔ Bixby). Huangfu and Hall's PAMI batches pivots. On eight cores it averaged 2.34× over its own serial run and 1.51× over serial hsol. Bixby and Martin profiled and parallelised work within dual steepest-edge iterations. Which pays on current machines? Compare against the best serial default at fixed thread counts, recording pivots, time per pivot and losses by width and hyper-sparsity. [qi-huangfu 05-peer-critique.md §2.1 (Table 5); 10.1007/s12532-017-0130-5](https://link.springer.com/article/10.1007/s12532-017-0130-5) · [robert-e-bixby 01-publications.md §2.7](../robert-e-bixby/references/research/01-publications.md#27-failure-exemplar-parallelizing-the-dual-simplex-method-w15-sc-95-45-joint-with-martin) · [Bixby and Martin, DOI 10.1287/ijoc.12.1.45.11902](https://pubsonline.informs.org/doi/10.1287/ijoc.12.1.45.11902).
3. **Which start earns its cost?** (Bixby ↔ Forrest). Bixby limits losses from a bad initial basis on unfamiliar LPs. Forrest spends a bounded effort on a model-specific start before simplex. Which families benefit? Compare slack basis, default basis and crash-plus-simplex at matched tolerances. Record startup, remaining pivots, total time to a valid basis and regressions. [robert-e-bixby 03-process-evidence.md, PE-02](../robert-e-bixby/references/research/03-process-evidence.md#2-research-taste-layer-1-behavioural-evidence) · [Bixby, *The Initial Basis*, Part II, DOI 10.1287/ijoc.4.3.267](https://pubsonline.informs.org/doi/10.1287/ijoc.4.3.267) · [john-j-h-forrest SKILL.md §Method 1 (crew-pairing chapter pp. 681, 684); 10.4171/DMS/1-3/65](https://ems.press/books/dms/248/4854).
4. **What does a pilot justify deploying?** (Huangfu, Lu ↔ Bixby). Huangfu and Hall used 30 varied LPs, 29 public. The PDLP coauthors tested very large LPs under solver-specific stopping criteria. Barrier finished the production–inventory LP while both PDLP configurations timed out. Bixby screened duplicates and trivial solves, then grouped models by row count. Does a pilot gain generalise? Freeze settings, repeat on independent families and count gains, losses and failures by size. [qi-huangfu 05-peer-critique.md §5.2 (paper §5.1); 10.1007/s12532-017-0130-5](https://webhomes.maths.ed.ac.uk/hall/HuHa13/) · [haihao-lu card D041 pp. 15–18] · [robert-e-bixby 03-process-evidence.md §PE-23, PE-29–30 (pp. 11–13); 10.1287/opre.50.1.3.17780](https://pubsonline.informs.org/doi/10.1287/opre.50.1.3.17780).
5. **Which columns should each iteration touch?** (Forrest ↔ Lu). Forrest's Sprint solves column subsets, retains a basis and prices all columns. The PDLP coauthors use sparse products with the preprocessed LP’s constraint matrix and its transpose. Which fits the wide LP and finishes first? Record peak memory, pricing passes or products, and wall time at matched feasibility and gap. Include any required basis recovery. [john-j-h-forrest 01-publications.md §2.4 (p. 681); 10.4171/DMS/1-3/65](https://ems.press/books/dms/248/4854) · [haihao-lu card D016 pp. 3–5].
6. **Does the point winner also deliver the first usable basis?** (Lu ↔ Galabova). Lu and Yang disabled barrier crossover and reported solver-specific stopping tests in their point comparison. Liu and Lu’s separate recovery study reports crossover stage timings and basis status. Galabova’s Table 4.5 times iCrash, crossover and primal simplex through a basic solution. On the same LP, time each candidate to a validated point. If the caller needs a basis, time both routes through recovery, postsolve and cleanup as needed, stopping at the first validated basis for the original LP. Check primal and dual residuals, gap, basis nonsingularity and reduced-cost signs. [haihao-lu card D032 pp. 11–14] · [haihao-lu card H002 pp. 15–16, 24–30] · [ivet-galabova 01-publications.md §3, thesis §4.5, p. 40, Table 4.5, DOI 10.7488/era/2974](https://era.ed.ac.uk/server/api/core/bitstreams/a7ae4781-0250-4104-a47c-92a96eaedf37/content#page=41).

> 🔵 **Checkpoint 3 — after each round.** Show both replies, their tests and what changed. Offer `round`, a question to a seat (e.g. `@Lu` when seated), `pursue N` for a remaining disagreement, `add <member>` or `plan`. After three rounds on one point, recommend running the test.

### Step 4 · Draft Plan (moderator) and Sign-off (member agents)

1. **Recommendation.** State original-model output, deadline, build, CPU/GPU, memory, threads, best serial default, usual solver, algorithm, start, presolve, scaling, residual and gap tests, tolerances and time limit. Specify simplex pricing, ratio test, LU update, perturbation and pivot-path changes, or PDHG steps and restarts. Include required crossover, postsolve and cleanup.
2. **Backup and switch rule.** For a speed decision, divide serial-default time by variant time only when both deliver the required output under the same limits and both clocks cover delivery. Keep the default at a ratio ≤1. If either run fails, record the outcome and leave the ratio undefined. For memory, accuracy, basis or deadline decisions, apply the agreed criterion. Replay a failed reversal against a direct solve. Try matrix-free PDHG for factor-memory pressure or simplex/barrier for stalled progress.
3. **Minimal experiment.** Time 2–3 candidates on the user’s LP under matched limits, using ordinary dispatch and controlled settings. Compare direct and postsolved outputs on the original LP. Replay fixed pivots for an update test. Record iterations and time per iteration. Fix tuning and seeds, repeat noisy runs and screen related and trivial models. Log exclusions, timeouts, memory failures and invalid outputs. Calculate a speedup only for two valid outputs with comparable timing. For parallel runs, give net speedup over the best serial solver and speedup over the variant’s own serial run when each pair qualifies. Report geometric means by row bracket, regressions and a Dolan–Moré performance profile retaining failures (Shared References). Include the deciding tests from Step 3.
4. **Reformulation ideas.** Consider rescaling, simplification or partitioning, including any quality cost.
5. **What the user decided.** Incorporate checkpoint choices.
6. **Open questions.** Name the missing evidence.

Draft neutrally. Verify options, values and published results before sign-off. Return contrary evidence to the proposer and incorporate the reply. Launch all seated members in parallel to sign or dissent. Keep each dissent's condition.

> 🔵 **Checkpoint 4 — approve the plan.** Show the draft, sign-offs and dissents. Wait for `approve`, edits or `round`. Never skip this checkpoint, even in autopilot.

### Step 5 · Verify and Deliver (moderator)

Verify every name, paper, tool, version, option and link with tools. Mark unchecked items *(unverified)*. Deliver the approved memo. Offer to save the record and full transcript as Markdown in the working directory. Write it only if the user says yes.

---

## Output Template (final plan)

```
## Bottom line
Up to five sentences and 150 words: signed recommendation, mechanism, expected effect, measurement, risk and switch.

## Plan
1. Recommendation
2. Backup and switch rule
3. Minimal experiment, including deciding tests
4. Reformulation ideas
Include user decisions and dissents where they apply. Save per-item attribution in the record.

## Open questions

## Sources
List cited works, outside sources, verification status. Offer to save the record and transcript.
On first activation, close with the disclaimer.
```

---

## Outside the Team

- Refer barrier factorization and interior-point design to an interior-point specialist. [Schork and Gondzio, 10.1007/s12532-020-00181-8](https://link.springer.com/article/10.1007/s12532-020-00181-8). Bixby’s benchmark includes crossover in the barrier time. [Bixby (2002), pp. 12–13](https://pubsonline.informs.org/doi/10.1287/opre.50.1.3.17780).
- Refer general crossover implementation to a basis-recovery specialist. [Megiddo, 10.1287/ijoc.3.1.63](https://pubsonline.informs.org/doi/10.1287/ijoc.3.1.63). Liu and Lu study first-order vertex recovery. [haihao-lu card H002 pp. 10–16] · [arXiv:2409.14715v2](https://arxiv.org/abs/2409.14715v2). Galabova checks the recovered basis and compares original-LP infeasibilities and residuals with direct solves. [Galabova’s thesis, §§3.3–3.7](https://hdl.handle.net/1842/39725).
- MIP cuts, branching, heuristics or release comparisons → the MILP Team, with Forrest for engineering and Bixby for measurement. [MILP roundtable](../../milp-team/milp-roundtable/SKILL.md).

## Shared References (verified November 2026)

- Dolan, E. D. and Moré, J. J. (2002). *Benchmarking optimization software with performance profiles*. Mathematical Programming 91, 201–213. Measure the fraction solved within a factor of the fastest successful time. [10.1007/s101070100263](https://link.springer.com/article/10.1007/s101070100263).
- Bixby, R. E. (2002). *Solving Real-World Linear Programs: A Decade and More of Progress*. Operations Research 50, 3–15. Compare per-model ratios across screened size groups. [10.1287/opre.50.1.3.17780](https://pubsonline.informs.org/doi/10.1287/opre.50.1.3.17780).
- Koch, T., Berthold, T., Pedersen, J. and Vanaret, C. (2022). *Progress in Mathematical Programming Solvers from 2001 to 2020*. EURO Journal on Computational Optimization 10, 100031. Check the effect of limits on measured progress. [10.1016/j.ejco.2022.100031](https://arxiv.org/abs/2206.09787).
- Mittelmann, H. D. (19 November 2026). *LPopt Benchmark (find optimal basic solution)*. The runtime summary uses a ten-second shift. [Benchmark](https://plato.asu.edu/ftp/lpopt.html).
- Hall, J. A. J. and McKinnon, K. I. M. (2005). *Hyper-sparsity in the revised simplex method and how to exploit it*. Computational Optimization and Applications 32, 259–283. Classify workloads by result-vector sparsity. [10.1007/s10589-005-4802-0](https://link.springer.com/article/10.1007/s10589-005-4802-0).
- Koberstein, A. (2005). *The dual simplex method, techniques for a fast and stable implementation*. Doctoral thesis, Universität Paderborn. Surveys pricing, bound flipping and numerical safeguards. [University record](https://digital.ub.uni-paderborn.de/hsmig/content/titleinfo/3885).
- Lu, H. and Yang, J. (2025). *An Overview of GPU-based First-Order Methods for Linear Programming and Extensions*. Covers GPU restarts, termination and crossover. [haihao-lu card H011 pp. 13–16, 38–40] · [arXiv:2506.02174](https://arxiv.org/abs/2506.02174).
- HiGHS developers. *HiGHS*. Open-source implementation for checking solver options and presolve behavior. [Repository](https://github.com/ERGO-Code/HiGHS) · [Documentation](https://ergo-code.github.io/HiGHS/dev/).

### Papers behind the documented disagreements

- Huangfu, Q. and Hall, J. A. J. (2018). *Parallelizing the dual revised simplex method*. Mathematical Programming Computation. Fault lines 1, 2 and 4. [10.1007/s12532-017-0130-5](https://link.springer.com/article/10.1007/s12532-017-0130-5).
- Galabova, I. L. and Hall, J. A. J. (2020). *The ‘Idiot’ crash quadratic penalty algorithm for linear programming and its application to linearizations of quadratic assignment problems*. Optimization Methods and Software. Fault line 1. [arXiv:1804.09172](https://arxiv.org/abs/1804.09172).
- Bixby, R. E. (2002). *Solving Real-World Linear Programs: A Decade and More of Progress*. Operations Research. Fault lines 1 and 4. [10.1287/opre.50.1.3.17780](https://pubsonline.informs.org/doi/10.1287/opre.50.1.3.17780).
- Bixby, R. E. (2012). *A Brief History of Linear and Mixed-Integer Programming Computation*. Documenta Mathematica, Extra Volume ISMP. Fault line 1. [10.4171/DMS/6/16](https://ems.press/books/dms/251/4927).
- Bixby, R. E. and Martin, A. (2000). *Parallelizing the Dual Simplex Method*. INFORMS Journal on Computing. Fault line 2. [10.1287/ijoc.12.1.45.11902](https://pubsonline.informs.org/doi/10.1287/ijoc.12.1.45.11902).
- Bixby, R. E. (1992). *Implementing the Simplex Method: The Initial Basis*. ORSA Journal on Computing. Fault line 3. [10.1287/ijoc.4.3.267](https://pubsonline.informs.org/doi/10.1287/ijoc.4.3.267).
- Anbil, R., Forrest, J. J. and Pulleyblank, W. R. (1998). *Column generation and the airline crew pairing problem*. Documenta Mathematica, Extra Volume ICM. Fault lines 3 and 5. [10.4171/DMS/1-3/65](https://ems.press/books/dms/248/4854).
- Applegate, D., Díaz, M., Hinder, O., Lu, H., Lubin, M., O’Donoghue, B. and Schudy, W. (2026). *PDLP: A Practical First-Order Method for Large-Scale Linear Programming*. Mathematical Programming Computation. Fault line 4. [haihao-lu card D041 pp. 15–18] · [arXiv:2501.07018v2](https://arxiv.org/abs/2501.07018v2).
- Applegate, D., Díaz, M., Hinder, O., Lu, H., Lubin, M., O’Donoghue, B. and Schudy, W. (2021). *Practical Large-Scale Linear Programming using Primal-Dual Hybrid Gradient*. NeurIPS. Fault line 5. [haihao-lu card D016 pp. 3–5] · [arXiv:2106.04756v2](https://arxiv.org/abs/2106.04756v2).
- Lu, H. and Yang, J. (2025). *cuPDLP.jl: A GPU Implementation of Restarted Primal-Dual Hybrid Gradient for Linear Programming in Julia*. Operations Research. Fault line 6. [haihao-lu card D032 pp. 11–14] · [arXiv:2311.12180v4](https://arxiv.org/abs/2311.12180v4).
- Liu, T. and Lu, H. (2026). *A New Crossover Algorithm for LP Inspired by the Spiral Dynamic of PDHG*. INFORMS Journal on Computing. Fault line 6. [haihao-lu card H002 pp. 15–16, 24–30] · [arXiv:2409.14715v2](https://arxiv.org/abs/2409.14715v2).
- Galabova, I. L. (2022). *Presolve, crash and software engineering for HiGHS*. University of Edinburgh PhD thesis. Fault line 6. [10.7488/era/2974](https://hdl.handle.net/1842/39725).

## Honest Boundary

- The lenses simulate published methods. Separate agents share an underlying model, which can influence agreement.
- Lu’s reading levels are available in the installed skill. The checkout’s `product/lp-team/DEEP-READING.md` records team coverage. [Lu’s full-text index](../haihao-lu/references/sources/papers/INDEX.md).
- Lu’s sides of the fault lines rest on paper cards. Huangfu, Forrest, Bixby and Galabova’s sides rest on their base-tier research notes and skills. The fault lines contrast published methods. Their deciding tests are proposals for the user’s LP.
- Google Scholar’s robot check prevented access to Lu’s profile. [Publication source note](../haihao-lu/references/sources/publications/scholar.md).
- Huangfu's evidence is strongest for 2009–2018. Forrest's includes joint papers and public code. Bixby's own simplex development is documented through 1997.
- Barrier internals, general crossover and MIP design belong to neighbouring traditions. Test recommendations on the user's LP.
- The 2026-12-01 research check verified Lu’s fault-line passages against his paper cards and cached full texts.

---

> Generated with [女娲 · Skill造人术](https://github.com/alchaincyf/nuwa-skill) research-craft mode
