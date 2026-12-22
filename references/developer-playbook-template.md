# Solver developer playbook · template

> 求解器开发手册的格式与规则（2026-12-04 起；MILP Developer Team 的用户要求「蒸馏出的 skill 对提高 solver 有帮助」）。
> 适用于深读档成员：他本人做过生产级求解器（MIP、LP 或 MINLP），卡片里有组件级的做法。手册是成员文件
> `<member>/references/solver-developer-playbook.md`，由 SKILL.md 链接；`check_citations.py` 照扫（与技术目录同一套引用闭包），
> 声明抽审用 `audit_claims.py <member> --files references/solver-developer-playbook.md`；有布局的成员把组件文件也加进 `--files`。SKILL.md 的方法仍是**决定层**
> （一个改动该不该成为默认、怎么测）；手册是**构建层**（造什么、怎么造、造出来得到了什么）。

The rest of this file is the brief a writing agent follows. It is in English because the playbooks are.

## Purpose and reader

The reader is a developer improving a MIP (or LP / MINLP) solver: a commercial or open-source code, or a research code
that must become fast. They ask four kinds of question:

1. **Build**: "How do I implement X (a presolve reduction, a cut separator and selector, a branching rule, conflict
   analysis, a heuristic, deterministic parallelism) so that it pays in a real solver?"
2. **Diagnose**: "My solver is slow, erratic or wrong on these models; where do I look first?"
3. **Prioritise**: "Which component is worth the next quarter of work, and how will I know it paid?"
4. **Ship**: "Is this change ready to become a default?" (SKILL.md's methods answer this; the playbook points there.)

The playbook answers the first three from the member's documented work, one solver component at a time, at the
level of detail a developer can act on: data structures, order of operations, work limits and budgets, parameter values
and defaults as stated, numerical safeguards, measured effects, failure modes, interactions.

## Evidence rules (non-negotiable)

1. **Cards only.** Every factual sentence carries the card citation it rests on, exactly as SKILL.md cites: paper cards
   with file pages `[D004 p. 84]`, report versions `[D017 TR pp. 10–11]`, talk cards with times `[T003 12:34]` or
   `[T003 12:34–15:10]`. The card key in `references/research/09-evidence-ledger.md#card-key` resolves the ids. No fact
   from memory or from general knowledge of solvers, even where the agent is sure it is right.
2. **Silence is reported, not filled.** Where the record does not say how something was built, write "not in his public
   record" in the entry's *Not in the record* line. An inference is allowed only as a labelled pointer
   (*inferred*: one sentence naming the documented basis), never as a design in his voice or in the first person.
3. **Voices.** Label each claim's voice once per entry or per sentence where it changes:
   - *stated*: his own words (sole-authored text; his own segment of a talk or panel);
   - *co-signed*: a joint paper or report (no roles stated unless the text states them);
   - *team*: what he or a co-presenter says a company team did (release webinars, product decks);
   - *patent*: a claimed invention (says what was claimed and described, not whether or how it shipped);
   - *practice*: what code or papers show was done;
   - *caption*: automatic captions not checked against the audio (combine: "stated, caption");
   - *inferred*: the playbook's own reading.
4. **Vendor numbers.** Speed-ups in release webinars and product decks are the vendor's own measurements on internal
   test sets. Give them with version, metric, set and time bracket as stated, labelled *team*, and never as verified or
   as "the solver does X today". Closed code: only what a public source says; never guess current defaults of a
   closed solver.
5. **Era.** Each entry says when and where (year; SCIP, CPLEX, Gurobi, Xpress, COPT …). A 2005 SCIP setting is not a
   2025 Gurobi default.
6. **Sealed material.** The member's `references/research/holdout.md` lists sealed test items (items under an
   "Unsealed" heading are free). Open it only to learn what to leave out: none of a sealed item's points, quotes or
   decisions may appear in the playbook, not even where a card or another work states the same point.
7. **Use existing cards.** The playbook cites existing cards; it does not create, edit or re-read cards. For a member with a layout, write the index and the component files.

## Structure

For a member with `layout.json`, write the playbook index and component files as described in [Research skill layout](skill-layout.md). Keep How to use, the component table, the symptom table with its `#symptoms` anchor, and cross-component guidance in the index. Write the numbered component sections and their Signature Work Anatomies in the corresponding component files.

```
# <Name> · Solver developer playbook

> Date (stage), what it is for, the basis (counts of papers, talks, patents and decks it cites), how citations work
> (one line, pointing to the card key), the voice labels, and its relation to SKILL.md (methods decide, playbook builds).

## How to use this playbook            (3–6 bullets: find the component or the symptom; read Build, Gains, Pitfalls;
                                       test with the SKILL.md method named in Test it; read Not in the record before
                                       relying on an entry)
## 1. <Component>                      (one section per solver component that has evidence, in solve order:
### 1.1 <Technique family>              presolve; LP solves, warm starts and the root; cutting planes, separation
                                       and cut selection; branching; conflict analysis and restarts; primal
                                       heuristics; node selection and search control; symmetry; parallelism and
                                       determinism; numerics and tolerances; structure detection and special
                                       constraint types; anything else his record documents)
## N. Symptom → first move             (table, at least 10 rows)
## N+1. How the performance work is organised   (test sets, variability, thresholds, what a release is made of,
                                       how work is chosen; only what the record shows)
## N+2. What did not work              (negative results, each with its evidence)
## N+3. Limits of this playbook        (closed code, captions, patents, era, what was not read)
```

Each technique entry uses these lines, in this order, and drops a line only when the record has nothing for it:

- **What and when** — one or two lines: what the technique does, era and code.
- **Build it** — numbered steps a developer can follow: inputs and data structures, order relative to other
  components, work limits and budgets in solver-internal units, documented parameter values and defaults,
  numerical safeguards, what to skip and when to switch off.
- **What it gained, what it cost** — measured effects with test set, metric, version, threshold and number of affected
  models, as stated; include slow-downs, extra time-outs and classes that lost.
- **Pitfalls and interactions** — what broke, what it interferes with (other components, sub-MIPs, parallelism,
  tolerances), and his stated warnings.
- **Test it** — the knock-out and reading from SKILL.md that applies (name the method by its title, not only its
  number), plus any technique-specific control (e.g. affected models by iteration count).
- **Not in the record** — what a developer would need next that his sources do not give.

The symptom table has the columns: *Symptom (in a developer's words)* | *Likely component* | *First measurement* |
*His documented move* | *Evidence*. Symptoms come from the record (what he says he saw, measured or chased), not from
general solver lore.

## Size and style

- Use 3,500–6,500 words as guidance for the index or a first version (whitespace split). Write all supported material in full, including accepted reviewer findings. For component files use the layout's size checks and split full files at entry boundaries. Tables are for the symptom map and lists of measured effects. Use prose bullets elsewhere. Include history where it helps the reader use the playbook.
- Plain technical English, the field's own terms; numbers with units; no marketing words ("breakthrough", "world's
  fastest"), even when a source uses them, except inside a quotation.
- Quotations only verbatim from a card's quote list, in quotation marks, ≤ 25 words, with the card citation.

## SKILL.md integration (the same step, small)

- One sentence in **How to Use** points to the playbook as the build layer, and says closed code stays out.
- Up to two rows in **Research Task Routing**: building or improving a named component → the playbook entry, then the
  design and experiment workflows; a performance symptom → the symptom table, then the experiment workflow's checkpoint.
- One bullet in **Honest Boundary**: the playbook's date, what it rests on, and its limits (patents are claims,
  webinar numbers are vendor measurements, captions unchecked).
- The `description` may add one use clause for solver developers; its `Triggers: "…"` sentence stays word for word
  (`check_triggers.py`).
- The **Roundtable Card** may add "a developer asks how to build or fix a component" to *Leads when*; nothing else.
- Use 350 budget words of SKILL.md growth as guidance for what belongs in the core (`answer_standard.py --words`, first column). Preserve supported material in full, including card ids, pages, times and quotes (`check_ledger.py --before … --before-ledger … --allow frontmatter`).

## Gates

Save the physical SKILL.md for the budget word count and the previous 09 for the ledger comparison. For a member with `layout.json`, save the logical baseline with `python3 scripts/skill_layout.py assemble --member <member> --out <scratch-before>`. Use its SKILL.md for `--before` and compare both assembled sources with a fresh assembly after editing. For a member without a layout, use the saved physical sources for content comparisons.

```
python3 -X utf8 scripts/check_citations.py <member>                 # 0 problems; the playbook is scanned
python3 -X utf8 scripts/check_links.py product/<team>               # 0 broken
python3 -X utf8 scripts/quality_check.py <member>/SKILL.md --mode research   # 12/12
python3 -X utf8 scripts/check_ledger.py <member> --before <logical SKILL backup> --before-ledger <09 backup> --allow frontmatter
python3 -X utf8 scripts/answer_standard.py --check <member>         # Answer Standard section intact
python3 -X utf8 scripts/answer_standard.py --words <member>/SKILL.md   # first column measures the physical core
python3 -X utf8 scripts/check_loss.py <member> --before <snapshot of the member folder>   # every removal has a declared reason
python3 -X utf8 scripts/skill_layout.py status --member <member>     # every member
python3 -X utf8 scripts/check_triggers.py                           # no trigger collision
python3 -X utf8 scripts/audit_claims.py <member> --files references/solver-developer-playbook.md --sample --n 20 …
                                                                    # two auditors, disputes adjudicated, unsupported = 0
```

For a member with `layout.json`, also run `python3 scripts/skill_layout.py check --member <member>`. Include the index and component Markdown paths in the citation and claim review, using the comma-separated `--files` list for `audit_claims.py`. Run `skill_layout.py ensure --member <member> --reserve <words to add>` before editing; it moves or splits supported text verbatim when room is short. Report FULL and SPLIT to the operator only when `ensure` cannot make room, and preserve supported text in full. See the [Research skill layout](skill-layout.md) for the next allocation action.

Then a blind test against a no-skill answer on solver-developer tasks written beforehand from the primary sources by an
agent that never saw the skill or the playbook (record in the member's `FIDELITY.md`, which stays closed to the skill's
users like the sealed items).
