# Research skill layout

Read `SKILL.md` first. Its Parts Map tells you which files to open for the question. Open those files before using their procedures, quotations, or numbers. The playbook becomes an index with a component table, a symptom table, and cross-component guidance. Keep its `#symptoms` anchor.

## Where material goes

- `SKILL.md` holds the operating core. Keep activation, integrity, the Answer Standard, the Roundtable Card, routing, protocol, taste, method procedures, workflows, heuristics, common misreadings, anti-patterns, tensions, and the Honest Boundary here.
- Each `references/component-*.md` holds the playbook section and Signature Work Anatomies for one solver component. Preserve what was built and how, measured effects with their instance sets and conditions, pitfalls, tests, and the limits of what the record establishes.
- `references/method-records.md` holds each method’s evidence, including what the researcher stated and practised, the say–do assessment, and variants. Link each method to its evidence block.
- `references/profile.md` holds the research trajectory, academic lineage, and mentor voice. `references/sources.md` holds the sources appendix.
- `layout.json` records the allocation, section order, and link rebasing needed to reconstruct the two original documents.

Put each new measured effect, qualifier, correction, or anatomy in the component file it belongs to, in full and in one place. Change the operating text of `SKILL.md` only when a procedure, routing row, or limit changes. As the core approaches 13,000 budget words, use this layout to move the evidence verbatim. Measure the physical core with the first column of `answer_standard.py --words`. When a component exceeds about 20,000 estimated tokens (characters divided by 2.55), split by sub-component and add a map row. The playbook’s 3,500–6,500 word range no longer limits component files.

## Migration and checks

1. Save the previous commit’s `SKILL.md` and playbook from `git show` into a scratch member folder. Use `skill_layout.py plan` to refresh the manifest’s reconstruction metadata and `apply` to stage the layout. Keep moved text verbatim and rebase relative links to their new paths.
2. Run `skill_layout.py verify --src <before> --layout <member>` for the migration commit. It compares the two rebuilt files byte for byte against the previous commit. When changing the allocation, start from `skill_layout.py assemble --member <member> --out <scratch>` and update the manifest and its reconstruction metadata.
3. Run `skill_layout.py check --member <member>` after edits. It checks that the Parts Map or component table links each part and that pointers resolve. Run research quality on the logical skill and citation checks across the physical files, including every component and record file. The team gate runs these checks and the ledger and link checks.

## Gamrath pilots

- Pilot 1 found that moving method procedures out failed, while moving rarely needed sections passed.
- Pilot 2’s TB layout reduced the operating core from 12,981 to 9,542 budget words and round-tripped both originals byte for byte.
- TB passed the preregistered answer criteria and opened the intended file in five of six probes. Unsupported specifics fell from 1.25 to 0.25 per run and judge. [Distillation log](../teams/DISTILLATION_LOG.md)
