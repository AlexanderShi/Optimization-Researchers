# Research skill layout

Read `SKILL.md` first. Its Parts Map tells you which files to open for the question. Open those files before using their procedures, quotations, or numbers. The playbook becomes an index with a component table, a symptom table, and cross-component guidance. Keep its `#symptoms` anchor.

## Where material goes

- `SKILL.md` holds the operating core. Keep activation, integrity, the Answer Standard, the Roundtable Card, routing, protocol, taste, method procedures, workflows, heuristics, common misreadings, anti-patterns, tensions, and the Honest Boundary here.
- Each `references/component-*.md` holds the playbook section and Signature Work Anatomies for one solver component. Preserve what was built and how, measured effects with their instance sets and conditions, pitfalls, tests, and the limits of what the record establishes.
- `references/method-records.md` holds each method’s evidence, including what the researcher stated and practised, the say–do assessment, and variants. Link each method to its evidence block.
- `references/profile.md` holds the research trajectory, academic lineage, and mentor voice. `references/sources.md` holds the sources appendix.
- `layout.json` records the allocation, section order, and link rebasing needed to reconstruct the logical documents, including separately authored components.

Correct the sentence that owns the claim. Follow the pointer from `SKILL.md` to the file and entry, including continuation pages. Add each measured effect with its conditions and each qualifier to the entry of the relevant component. Append a new anatomy at the end of that component’s file. For a standalone anatomy without a component, use `references/anatomies.md` where the Parts Map directs readers.

Write a new method in `SKILL.md` with its full Evidence block before Steps. Run `python3 scripts/skill_layout.py refresh --member <member>` to move that block verbatim into `references/method-records.md` and insert the standard pointer. `scripts/quality_check.py` requires 3–7 core methods. When the core already has seven, record a qualifying candidate’s procedure and evidence in 08 as a qualified candidate held for the method count and report it to the operator. The playbook’s 3,500–6,500 word range guides the index and a first version. Preserve supported material in full.

## When to leave the text in place

For a routine update, keep the existing allocation while it fits. Change the passages affected by new evidence. Leave unrelated procedures, exceptions and sources intact. If a read stops early, resume at the next line or heading. A short routing card, a brief reply or a smaller draft target has no bearing on stored evidence.

After synthesis, continue to integration by default. For an explicit request to move existing evidence to the ledger, pass the user's words in `request` and set `move_to_ledger: true` for the named members only. Use `check_ledger.py --verbatim` with the logical `--before` and the `--before-ledger` snapshot (an empty file if there was no ledger). Add pointers on separate lines. The gate counts every nonblank line, including repeated ones. Review alignment of claims with their conditions, order and scope separately.

## Before an edit, and after it

Make room first, then write, then account for what is gone:

```bash
python3 scripts/skill_layout.py ensure --member <member> --reserve 400   # words the edit may add to SKILL.md
python3 scripts/check_loss.py <member>                                  # after the edit, against git HEAD
```

`ensure` runs `migrate` when the core would not hold the edit and the member has no layout, and `split` on every oversized part. It does nothing when there is room and refuses anything but a researcher skill. Commit first, because the move is checked against git HEAD. By hand, commit the move by itself; inside T3.6 and T4 nothing is committed and the snapshot taken after the move is the baseline. It exits 1 when the layout has already moved what it can move by rule; then allocate another section by hand.

`check_loss.py` looks every old sentence up in the new wording of the whole member, so a move, a split or a merge is not a loss. A sentence that is gone, was cut short, lost or swapped a number, source key, sign or qualifier, or survives only under `references/research/` or in a file no link reaches must be put back or declared with a reason and evidence. Length is not a reason. T4 and T3.8 require it. It compares words, not meaning: `--report` lists the remaining rewordings for a reviewer.

## When a file is full

```bash
python3 scripts/skill_layout.py status --member <member>
python3 scripts/skill_layout.py migrate --member <member>
python3 scripts/skill_layout.py split --member <member> --file references/<file>.md
```

- `status` reports FULL above 13,000 budget words in `SKILL.md`. This is the first column of `answer_standard.py --words` and excludes the Answer Standard. Read the core in pages as needed. For component, method-record, profile, sources and anatomy files, SPLIT is a warning above 20,000 estimated tokens (characters divided by 2.55) and an error above 25,000. FULL or an error gives exit code 1. The defaults can be overridden with `--max-words`, `--file-tokens` and `--page-tokens`.
- For a full core without `layout.json`, commit the reviewed text, then run `migrate` as a pure move. It verifies against git HEAD and checks the layout. For a full core that already has a layout, move records out verbatim using the allocation above.
- Run `split` on an oversized component, method-record or anatomy file. It keeps entries verbatim, splits at `###` headings and updates the manifest, Parts Map and component table. The default is two files. Use `--parts N` when needed. If `status` flags a profile or sources file, report it for an allocation review. Those two files require a manual layout edit.

T3.6 (synthesis) and T4 (increment) run `ensure` before the first edit and require a structured `status` result for every member plus a `check` result for each member with `layout.json`. The fixer verifies absence of the manifest for members without one. The closing notes give the operator each FULL or SPLIT that `ensure` could not resolve, with its layout action. Rerun the gates after allocation. T3.7 runs only for a user-requested move of evidence into the ledger.

## Migration and checks

1. Run `python3 scripts/skill_layout.py migrate --member <member>` for a member without a layout. It compares the rebuilt files to git HEAD byte for byte and restores the original folder if a check fails.
2. To repeat that comparison independently, save the previous commit’s `SKILL.md` and playbook with `git show` in a scratch member folder and run `skill_layout.py verify --src <before> --layout <member>`.
3. Edit the complete member folder in place. Run `python3 scripts/skill_layout.py refresh --member <member>` after adding entries or part files, or updating an owning reference definition. It registers the additions, adds missing Parts Map and component-table rows, refreshes reference copies, and verifies that the edited logical text round-trips. It restores the member to its state at the start of the command if verification or `check` fails.
4. Run `python3 scripts/skill_layout.py check --member <member>` after edits and require it to pass. It checks the routes and pointers and compares copied reference definitions with their owners after rebasing. Plain `check` respects the link checker's default exclusions and pending scaffold links, and reports missing git-ignored targets as information. Migration and splitting compare link resolution before and after the move. Run research quality on the logical skill and citation checks across the physical files, including every component and record file. The team gate runs these checks and the ledger and link checks.
5. For before-and-after content and loss checks, save the output of `assemble --member <member> --out <scratch>` before edits and compare it to a fresh assembly afterward. Pass the assembled baseline’s SKILL.md to `check_ledger.py --before` and the saved 09 to `--before-ledger`. Include the assembled playbook when reviewing loss from layout parts. Compare physical SKILL.md copies for budget word counts.

## Gamrath pilots

- Pilot 1 found that moving method procedures out failed, while moving rarely needed sections passed.
- Pilot 2’s TB layout reduced the operating core from 12,981 to 9,542 budget words and round-tripped both originals byte for byte.
- TB passed the preregistered answer criteria and opened the intended file in five of six probes. Unsupported specifics fell from 1.25 to 0.25 per run and judge. [Distillation log](../teams/DISTILLATION_LOG.md)
