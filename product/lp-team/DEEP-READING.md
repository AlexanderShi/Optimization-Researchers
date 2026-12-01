# Deep reading · LP Team

This record covers the LP Team’s English-language deep reading. The reading pass has reached Haihao Lu. The other members are in progress at T1 base skill.

## Status (2026-12-01)

All 65 entries in Lu’s audited fallback bibliography are indexed. Google Scholar’s HTTP 429 robot check prevented reading his profile, so its publication coverage and citation counts remain unconfirmed. The run produced 65 research cards in 22 batches. The Coverage table records the read levels. `verify_card_quotes.py` returned 103 exact matches after normalization. Progress is available from `python scripts/team_status.py product/lp-team`.

| Stage | Workflow / script | Status |
|---|---|---|
| T3.1 Publication list | `team-harvest.js` → `validate_works.py` | Lu’s bibliography audited |
| T3.2 Open full texts | `acquire_fulltexts.py` | Lu’s index and extracted texts present |
| T3.3 Chase open copies and abstracts | `team-chase.js` → acquisition rerun | Remaining indexed texts found for Lu |
| T3.4 Reading batches | `plan_reading_batches.py` | Lu’s batches planned |
| T3.5 Cards | `team-read.js` → `verify_card_quotes.py` → `mark_read_from_cards.py` | Lu’s cards and quote check complete |
| T3.6 Synthesis | `team-synthesize.js` | Lu’s synthesis applied to the skill |
| T3.7 Tighten | `team-tighten.js` → `check_ledger.py` | Tightening workflow completed for Lu and current ledger anchors checked |
| T3.8 Integrate | `team-integrate.js` → `team_status.py --coverage` → `check_links.py` | Mixed-tier roundtable integration complete |
| T4 Increments | `team-increment.js` | Book material and new-paper increments not recorded |

| Skill | Core methods | Change from the deep reading |
|---|---|---|
| [Qi Huangfu](qi-huangfu/SKILL.md) | T1 base skill | In progress |
| [John J. H. Forrest](john-j-h-forrest/SKILL.md) | T1 base skill | In progress |
| [Robert E. Bixby](robert-e-bixby/SKILL.md) | T1 base skill | In progress |
| [Haihao Lu](haihao-lu/SKILL.md) | Unchanged count | The synthesis folded the proposed method on determining where a local error bound applies into the existing proof method on identification and convergence. [haihao-lu card D015 pp. 12–17] [haihao-lu card H007 pp. 13–21] [haihao-lu card H008 pp. 11–13, 36–42] [Synthesis](haihao-lu/references/research/08-deep-reading-synthesis.md#promotions) |
| [Ivet Galabova](ivet-galabova/SKILL.md) | T1 base skill | In progress |

Lu’s synthesis records the promotions and rejected updates. The evidence ledger holds supporting passages and the catalog gives techniques with card and page references. [Synthesis](haihao-lu/references/research/08-deep-reading-synthesis.md) · [Evidence ledger](haihao-lu/references/research/09-evidence-ledger.md) · [Technique catalog](haihao-lu/references/technique-catalog.md)

T3.8 retained all documented fault lines and their proposed tests. Lu’s positions cite paper cards with page references. The other positions cite the members’ base-tier research notes and skills. [Roundtable](lp-roundtable/SKILL.md)

## Pipeline

1. **Publication list.** The audit used DBLP, Lu’s homepage and his November CV, with identifier evidence from Crossref, DataCite, arXiv and MIT DSpace. The original arXiv search contributed bibliography entries D042 and D043. The audit followed the fallback bibliography route and left Scholar citation counts blank. The ID prefixes are `D` (43 bibliographic records) and `H` (22 homepage or CV entries, including the dissertation). The per-work `sources` list records overlapping sources. [Audited list](haihao-lu/references/sources/publications/works.json) · [Publication audit](haihao-lu/references/sources/publications/scholar.md)
2. **Open full texts.** The acquisition script produced the index and the extracted text with `[[page N]]` markers. The Source column records 61 arXiv, 1 Unpaywall and 3 manual copies. Every indexed work reached `txt`. [Full-text index](haihao-lu/references/sources/papers/INDEX.md)
3. **Chase.** The runner fetched the manual copies from PMLR proceedings (D017), Lu’s faculty materials at Chicago Booth (H021) and MIT DSpace (H022). The acquisition rerun indexed those locally supplied PDFs as `manual`. [Full-text index](haihao-lu/references/sources/papers/INDEX.md)
4. **Cards and checks.** The recorded batch plan used core, supplement and chapter-level reading. `team-read.js` produced Markdown cards and digests. The verification script checked verbatim quotes, and `mark_read_from_cards.py` recorded reading levels in the index. [Card index](haihao-lu/references/research/07-paper-cards.md)
5. **Synthesis and tightening.** `team-synthesize.js` distilled the cards into the existing skill and its evidence files. The tightening workflow moved longer evidence into the ledger. `check_ledger.py` resolves the skill’s references to ledger anchors. [Skill](haihao-lu/SKILL.md) · [Synthesis](haihao-lu/references/research/08-deep-reading-synthesis.md) · [Evidence ledger](haihao-lu/references/research/09-evidence-ledger.md)
6. **Integration.** `team-integrate.js` uses the synthesis and the output of `team_status.py` to update these team documents. `check_links.py` checks their internal links. [Team README](README.md) · [Workflow guide](../../scripts/workflows/README.md)

### Commands, per researcher

Run from the repository root. Replace the example member slug for another member. The PowerShell commands below use the repository’s Windows Python runtime.

```powershell
$env:PYTHONUTF8 = '1'
$team = 'product/lp-team'
$member = "$team/haihao-lu"

python scripts/team_status.py $team
python scripts/validate_works.py $member
python scripts/acquire_fulltexts.py $member
python scripts/plan_reading_batches.py $member --round 1 --out-dir '_scratch'
# For a later round, use its round number instead. The planner excludes other plans in _scratch.
python scripts/plan_reading_batches.py $member --round 2 --out-dir '_scratch'
# Run these three commands after team-read.js writes the cards.
python scripts/verify_card_quotes.py $member
python scripts/mark_read_from_cards.py $member
python scripts/check_ledger.py $member
python scripts/team_status.py $team --coverage
python scripts/team_status.py $team --coverage --short
python scripts/check_links.py $team
```

When the planner writes a batch file, set `team-read.js`’s `args.scratch` to the absolute path of that same `_scratch` directory and `args.round` to the generated plan’s round number. The workflow guide also covers synthesis, tightening, increments and integration. Acquisition can use network access and PDF or OCR tools as described in the script. [Workflow guide](../../scripts/workflows/README.md) · [Acquisition script](../../scripts/acquire_fulltexts.py)

## Coverage

From `python scripts/team_status.py product/lp-team --coverage`.

| Researcher | Scholar rows | Distinct works indexed | Open full text | Read in full | Read in part | Abstract only | Metadata only (incl. unreadable) | Skipped (not the author's / non-research) | Book material carded | Quotes verified |
|---|---|---|---|---|---|---|---|---|---|---|
| Qi Huangfu | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| John J. H. Forrest | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Robert E. Bixby | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Haihao Lu | 0 | 65 | 65 | 58 | 7 | 0 | 0 | 0 | 0 | 103 |
| Ivet Galabova | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **Total** | 0 | 65 | 65 | 58 | 7 | 0 | 0 | 0 | 0 | 103 |

- The Scholar column counts retrieved rows. Google Scholar’s HTTP 429 robot check made Lu’s profile unreadable, so his works count comes from the audited fallback corpus. The T1 members’ zeros reflect deep-reading indexes yet to be created. [Publication audit](haihao-lu/references/sources/publications/scholar.md)
- The works total counts the conference edition and the extended journal treatment separately because each was indexed and read independently. [haihao-lu card D017 pp. 1–10] [haihao-lu card D035 pp. 8–9, 18–26] [Full-text index](haihao-lu/references/sources/papers/INDEX.md)
- A partial card identifies the sections read. Page references use the edition named in the card. [Card index](haihao-lu/references/research/07-paper-cards.md)
- Book material counts `B` rows whose Read status is `carded` or `skimmed`. Lu’s dissertation appears among the research works. [haihao-lu card H022 pp. 17–191, 193–211] [Full-text index](haihao-lu/references/sources/papers/INDEX.md)

## Reading-batch brief (as used, shortened)

Read the card spec and the member’s methods, heuristics and research taste. Use the roles, notes and local text paths in the batch plan. Confirm the title and byline before reading. [Reading workflow](../../scripts/workflows/team-read.js) · [Card spec](../../references/paper-reading-card.md)

- Core works get full D1–D8 cards. Identify any skimmed appendices. For supplements, read the abstract, introduction, method, assumptions, main results, evaluation setup and conclusion.
- For books, theses and long reports, map the chapters and identify the parts read. Where a full text is unavailable, distinguish abstract-level evidence from inference based on metadata.
- Write the Markdown batch and its digest with one card per work, the read level and the page mapping. Link relevant methods and record transferable techniques or candidate patterns.
- Give each factual claim a page or section from the extracted text. Keep joint authorship and reviewer voice explicit. Use at most two verbatim quotes per card and give their pages.
- Mark wrong or garbled text as unreadable and report the problem. Work only from legitimate public sources. Leave the skill and index edits to later stages.

## What is still missing

- **Qi Huangfu, John J. H. Forrest, Robert E. Bixby and Ivet Galabova** are each in progress at T1 base skill. Works without open text, book bodies and coverage by career period are not recorded for these members.
- **Haihao Lu.** Every indexed work has an open copy and extracted text. Unreadable files and book-material cards are absent from the index. The thesis has a full chapter-level card. Sections outside the partial cards’ reading lists remain unread, and publications that might have been added from Scholar are unconfirmed. [haihao-lu card H022 pp. 17–191, 193–211] [Full-text index](haihao-lu/references/sources/papers/INDEX.md) · [Open gaps](haihao-lu/references/research/08-deep-reading-synthesis.md#open-gaps)
- The division of individual design work in the joint cuPDLP-C and cuPDLPx papers remains unresolved. The fixed-step analyses leave guarantees for the full adaptive solver open. [haihao-lu card H015 pp. 1–2, 7] [haihao-lu card H009 pp. 1, 4–6] [haihao-lu card D016 pp. 4, 7–8, 15] [haihao-lu card D032 pp. 12–14, 22–24] [Open gaps](haihao-lu/references/research/08-deep-reading-synthesis.md#open-gaps)

### How to extend

Use `team-increment.js` for the automated route to card the added material and update the skill. [Workflow guide](../../scripts/workflows/README.md)

1. Obtain a legitimate copy and confirm its title and byline. For a new work, register it in the member’s `references/sources/publications/works.json` and run `python scripts/validate_works.py $member` before acquisition.
2. Use the ID, year and title in `works.json` to name the PDF `<ID>-<year-or-nd>-<first-eight-normalized-title-words>.pdf` using the stem generated by `acquire_fulltexts.py`. Place it in the member’s `references/sources/papers/`. Enter the registered ID when prompted to extract the text and refresh the index.

   ```powershell
   $workId = Read-Host 'Enter the work ID from works.json'
   python scripts/acquire_fulltexts.py $member --only $workId
   ```

3. Plan a new round with `--round N --out-dir '_scratch'`. Use `--exclude <prior-plan.json>` for outstanding plans outside that directory. In `team-read.js`, use the same scratch directory’s absolute path and the generated round number. Run `verify_card_quotes.py` and `mark_read_from_cards.py` after reading.
4. Refresh `07-paper-cards.md` with `python scripts/build_card_index.py $member`. If the builder declines to replace a hand-maintained index, add the new rows in its existing format and refresh its coverage from `team_status.py --coverage`. Update the synthesis, evidence ledger and technique catalog as applicable.
5. Regenerate both team coverage tables with `team_status.py` and use the output unchanged.

## Privacy and integrity

- Private source folders (`references/sources/private/`) are git-ignored and were never read.
- PDFs and extracted `txt/` files are git-ignored. The publication listings, index, cards and synthesis record the evidence and editions.
- Full texts come from legitimate public copies. Each research claim needs a card and page reference. Quotes are kept verbatim and checked against the underlying text. Sealed validation items are reserved for later validation.
