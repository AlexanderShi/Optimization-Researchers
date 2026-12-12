# Deep reading · all five DFO team skills

This is the record of how `michael-powell`, `andrew-conn`, `katya-scheinberg`, `luis-nunes-vicente` and `charles-audet` were deepened. The coverage table records how much of each publication list was read. Scheinberg’s evidence also includes caption transcripts of public recordings.

## Status (2026-12-03)

**Complete.** The deep reading covered every researcher's publication list:

- Every work on each researcher's Google Scholar profile is indexed.
- 415 of the 421 open full texts were read in full or in part. Five works were unreadable as indexed, and one row was skipped.
- Every non-skipped index row has a card. The recorded read levels are `full`, `partial`, `abstract`, `metadata` and `unreadable`. Across papers, book material and recorded talks, there are 801 cards in 119 batch files. The skipped publication rows include patents, talk listings and misattributed works.
- The cumulative total of 1,151 counts quote entries in the team’s card digests. The December recheck matched 142 of Scheinberg’s 208 entries exactly, including all 12 new talk quotes, which also passed the timestamp checks against captions. Source texts for the other 66 earlier entries were unavailable. The recordings were checked from captions alone. [Distillation log, entry 36](../../teams/DISTILLATION_LOG.md)
- The openly available book material was read and carded (batch `k01` in each of the four book authors' skills):
  - for *Introduction to Derivative-Free Optimization*: the table of contents, both errata lists (05/17/2015), the 2011 addendum on quadratic-regression bounds, and the reviews by J. L. Nazareth (*Math. Comp.* 2010) and Dominique Orban (*SIAM Review* 2011);
  - for Audet–Hare, *Derivative-Free and Blackbox Optimization*: the 2nd-edition front matter (preface and contents, 22 pp).

  The book bodies are not open and were not read. The book-material sections explain what the `k01` cards contributed. See [Conn](andrew-conn/references/research/08-deep-reading-synthesis.md#12-book-material-batch-k01-added-2026-09-27), [Scheinberg](katya-scheinberg/references/research/08-deep-reading-synthesis.md#13-book-material-batch-k01-integrated-2026-09-27), [Vicente](luis-nunes-vicente/references/research/08-deep-reading-synthesis.md#12-book-material-batch-k01-added-2026-09-27) and [Audet](charles-audet/references/research/08-deep-reading-synthesis.md#12-book-material). The [Conn ledger](andrew-conn/references/research/09-evidence-ledger.md#book-material) and [Scheinberg ledger](katya-scheinberg/references/research/09-evidence-ledger.md#book-material) also index this evidence.
- The cards were then distilled into each `SKILL.md`.

What changed in the skills:

| Skill | Core methods | Change from the deep reading |
|---|---|---|
| `michael-powell` | 7 | New **M7 · Settle claims with the smallest decisive case** |
| `andrew-conn` | 7 | New **M7 · Audit your own released solver; its named weaknesses are the next agenda** |
| `katya-scheinberg` | 6 | The talk cards add stated evidence for the existing methods. In the MICDE seminar she explains how to price an oracle request by its attainable error tolerance and failure probability [T005 13:01–16:51]. The earlier proposed M7 remains Heuristic 8. |
| `luis-nunes-vicente` | 5 | Unchanged count. A proposed M6, "publish the boundary", was demoted to H10 |
| `charles-audet` | 7 | New **M7 · Generalize, then inherit** |

Each skill also gained the following files:

- `references/technique-catalog.md`: transferable proof, design, experiment and writing devices, each with card references.
- `references/research/08-deep-reading-synthesis.md`: patterns, promotions and corrections.
- `references/research/09-evidence-ledger.md`: the full evidence, moved out of `SKILL.md` when it was tightened. `SKILL.md` links to its anchors.

In `dfo-roundtable`, fault line 4 (globalization in direct search) now records Vicente's own history from the cards.

## Pipeline actually used

1. **Publication list.** The Google Scholar profiles were read page by page with a fetch tool (WebFetch). Scholar blocks `curl` and has no API, and OpenAlex was rate-limited, so `scripts/fetch_publications.py` was not used.
   - Each list was cross-checked with DBLP. The publication records for Conn, Scheinberg and Vicente specify the SPARQL endpoint. The access route for Powell and Audet is unrecorded. Crossref and DataCite/arXiv were also used, plus author homepages, zbMATH, the GERAD Cahiers and Audet's own bibliography where they helped.
   - The outputs are `references/sources/publications/works.json` (all records, including duplicates marked `dup_of`) and `scholar.md` (the readable list and audit notes).
   - IDs: `S` = Scholar row · `D` = DBLP or other index only · `H` = author homepage only · `X` = Powell's two interviews · `R` = the Royal Society biographical memoir of Powell (by Buhmann, Fletcher, Iserles and Toint).
2. **Open full texts.** `scripts/acquire_fulltexts.py` tries the following sources in order:
   1. arXiv, by ID or by title search on arxiv.org/search.
   2. Unpaywall open-access copies.
   3. Author or repository links listed in `works.json`.

   The script checks that the downloaded bytes start with `%PDF`, then extracts text with `[[page N]]` markers, using Tesseract OCR for scans and garbled font layers. If extraction yields no text, it keeps the file with status `pdf`. When text is available, it discards the download if fewer than 60% of the title keywords occur in the first 12,000 characters. Readers still check the work and version against the index and record what they read on the card. The results go into `references/sources/papers/INDEX.md` and `abstracts.json`.
3. **Agent search of open repositories.** For works that were still `no-oa`, agents searched legitimate open sources:
   - author homepages;
   - RAL ePubs;
   - Namur (FUNDP), Waterloo, Cornell, Rice, Columbia and GERAD technical reports;
   - DAMTP NA reports (over http);
   - Optimization Online, HAL, JMLR/NeurIPS/PMLR, OSTI and CORE.

   Files found this way were saved under the index naming scheme and re-indexed by `acquire_fulltexts.py`, which records `Source = manual` (or `DAMTP report`). **Never Sci-Hub, never paywall circumvention.**
4. **Reading batches.** `scripts/plan_reading_batches.py` sets each row's Role and splits the papers into batches:
   - **core**: full read, at most 5 papers or 110 pages per batch;
   - **supplement**: selective read, at most 8 papers or 220 pages;
   - **book**: over 150 pages, read chapter by chapter;
   - **abstract**: no full text, so an abstract or metadata card only, 30 per batch.

   The September paper reading ran in several rounds as new full texts turned up. Its final round included the abstract batches. Batch IDs are `c01`, `s02`, … in round 1 and `c2-01`, `a2-03`, `s4-01`, … in later rounds.
   For Scheinberg’s December increment, `scripts/acquire_talks.py` produced timestamped transcripts from captions, `scripts/acquire_fulltexts.py --only` indexed the six recordings, and `scripts/plan_reading_batches.py --round 4` grouped them into `t4-01`, `t4-02` and `t4-03`.
5. **Cards.** One agent per batch wrote `references/research/cards/<batch>.md` and `<batch>.digest.json` using the brief below. `07-paper-cards.md` indexes every card.
   - **Recorded talks.** Scheinberg’s `works.json` identifies the recordings as T001–T006. In the paper index, `captions` identifies the uploaded MICDE track and `auto-captions` the other tracks. The readers identified speakers and recorded times in batches `t4-01`, `t4-02` and `t4-03`. Interview prompts, introductions and audience questions are attributed separately from her answers.
6. **Quote check.** `scripts/verify_card_quotes.py` checks paper and book quotes against extracted pages or abstracts. For a talk, it checks the caption wording near the time recorded in the digest’s `t` field.
7. **Read column.** `scripts/mark_read_from_cards.py` filled INDEX.md's Read column from each card's `read_level`:
   - `full` → `carded`
   - `partial` → `skimmed`
   - `abstract` → `abstract`
   - `metadata` → `metadata`
   - `unreadable` → `unreadable`
8. **Synthesis.** Each researcher went through four steps, with the conservative-update rules of `references/paper-reading-card.md` §3:
   1. One agent mined the cards into `08-deep-reading-synthesis.md`.
   2. A conservative edit of `SKILL.md` followed. Existing methods get evidence first. A new method needs 3 or more distinct papers plus the four checks.
   3. Three read-only skeptics reviewed the edit.
   4. The verified objections were fixed.

   `SKILL.md` was then tightened, with the long evidence moved to `09-evidence-ledger.md`, and `quality_check.py` was re-run.

### Commands, per researcher

Run these from the repository root. Needs network access to arxiv.org, api.unpaywall.org and api.crossref.org, plus `pypdfium2` and Pillow; `tesseract` is needed for OCR.

```bash
R=katya-scheinberg   # also: michael-powell, andrew-conn, luis-nunes-vicente, charles-audet
# (works.json + scholar.md were built by hand from Google Scholar, DBLP, Crossref, DataCite/arXiv)

# 1. Open full texts + INDEX.md (PDFs and txt/ are git-ignored; INDEX.md and abstracts.json are committed)
#    Rows whose PDF/txt is not on disk keep their committed txt/pdf status, but re-extraction and the
#    quote check need the original files. An older copy of the script reset those rows to no-oa; if that
#    happens, restore with: git checkout -- product/dfo-team/$R/references/sources/papers/INDEX.md
python3 scripts/acquire_fulltexts.py product/dfo-team/$R

# 2. Roles + reading batches (plan JSON kept outside the repo); one round per wave of new full texts
python3 scripts/plan_reading_batches.py product/dfo-team/$R --no-abstract > /tmp/$R-round1.json
python3 scripts/plan_reading_batches.py product/dfo-team/$R --round 2 --exclude /tmp/$R-round1.json > /tmp/$R-round2.json
#    ... final September paper round without --no-abstract, so the remaining works get abstract/metadata batches

# 3. After the cards are written: check every quote, then fill the Read column
python3 scripts/verify_card_quotes.py product/dfo-team/$R
python3 scripts/mark_read_from_cards.py product/dfo-team/$R

# 4. After synthesis
python3 scripts/quality_check.py product/dfo-team/$R/SKILL.md
python3 scripts/team_status.py product/dfo-team
```

In `scripts/workflows/`, `team-read.js` writes and checks the cards, `team-synthesize.js` folds them into the member’s skill, and `team-tighten.js` moves evidence verbatim into the ledger only when explicitly requested. For size issues, follow `references/skill-layout.md`. For later additions, `team-increment.js` handles new material, including captioned recordings. `team-integrate.js` refreshes the team documents and roundtable.

## Coverage

The table is the output of `python3 scripts/team_status.py product/dfo-team --coverage`, which reads the publication registers, paper indexes and card digests.

| Researcher | Scholar rows | Distinct works indexed | Open full text | Read in full | Read in part | Abstract only | Metadata only (incl. unreadable) | Skipped (not the author's / non-research) | Book material carded | Talks carded | Quotes verified |
|---|---|---|---|---|---|---|---|---|---|---|---|
| M. J. D. Powell | 211 | 187 | 39 | 34 | 5 | 73 | 75 | 0 | 0 | 0 / 0 | 193 |
| Andrew R. Conn | 237 | 183 | 72 | 53 | 18 | 50 | 17 | 45 | 6 | 0 / 0 | 200 |
| Katya Scheinberg | 143 | 132 | 85 | 68 | 14 | 19 | 23 | 8 | 6 | 6 / 6 | 208 |
| Luís Nunes Vicente | 122 | 124 | 108 | 92 | 16 | 11 | 5 | 0 | 6 | 0 / 0 | 232 |
| Charles Audet | 222 | 212 | 117 | 109 | 6 | 56 | 22 | 19 | 1 | 0 / 0 | 318 |
| **Total** | 935 | 838 | 421 | 356 | 59 | 209 | 142 | 72 | 19 | 6 / 6 | 1151 |

Notes:

- *Distinct works indexed* = Scholar rows minus duplicates, plus items found only in DBLP or on a homepage. For Powell it also includes the two interviews and the Royal Society memoir. Powell's open full texts include those three non-Scholar sources and one duplicate report, and his 34 full reads include the two interviews and the memoir.
- *Read in part* means the supplement reading: abstract, introduction, algorithm, main theorem, experimental setup and conclusion. For a multi-author volume it means only the researcher's own section.
- *Book material carded* counts the `B` rows in INDEX.md: openly available parts of a book (table of contents, errata, addendum, preface, published reviews). They are not counted in the research-work columns. The three IDFO authors share the same six items.
- *Talks carded* gives carded recordings / indexed recordings (T rows). These are counted separately from publications and book material. A talk citation gives elapsed time, for example [T005 13:01–16:51].
- *Skipped* rows have Role `skip` in INDEX.md and no card. They are rows that are not the researcher's work, such as referee lists, report sections, misattributed rows and unresolved fragments, plus patents, talk listings in the publication register and conference duplicates of journal papers. Each skill's `08-deep-reading-synthesis.md` §1 counts them.
- Page references on cards are pages of the text version that was read, often a technical report or preprint. Check the journal page before citing one in a paper.

## Reading-batch brief (as used, shortened)

```
You are deepening the research-craft skill at product/dfo-team/{R}/ by reading full texts.
Read first: references/paper-reading-card.md (card format, roles, rules) and {R}/SKILL.md
(methods, heuristics, taste marks, workflows — you link cards to their numbers).
Batch {bid} ({core | supplement | book | abstract}): {papers from the plan JSON: ID, year, title, venue,
role, pages, txt path}. Texts are in references/sources/papers/txt/, abstracts in abstracts.json.
Write references/research/cards/{bid}.md. Open it with: batch intent (one line), focus dimensions (D1–D8),
material roles, and how file pages map to printed pages. Then one card per paper:
  core → every dimension from the whole text; supplement → abstract, introduction, algorithm, main theorem,
  experimental setup, conclusion; book → chapter level; abstract → from the abstract, or metadata only — say which.
Write references/research/cards/{bid}.digest.json: one object per card (fields: see paper-reading-card.md §四).
Rules: a page reference ([[page N]] markers) on every claim; at most two quotes per card, verbatim, with page —
they must pass scripts/verify_card_quotes.py; write "not read" rather than guess; say when the researcher's role
is unclear (middle author, team paper); link each card to Method N / heuristic as evidence, variant or contradiction;
note new-pattern candidates. Do not edit SKILL.md, INDEX.md or other batches — synthesis is a separate step.
Report: cards written, method links, new-pattern candidates, papers you could not read and why.
```

The talk batches of Scheinberg's 2026-12-03 increment (`t4-01` to `t4-03`) were read with the talk brief in `scripts/workflows/team-read.js` / `team-increment.js` (`TALK_TEXT`) and `references/paper-reading-card.md` section 五.

## What is still missing

- **Works with no open full text** have abstract or metadata cards only. There are 346 in scope: Powell 148, Conn 66, Scheinberg 40, Vicente 16 and Audet 76. Their evidence carries less weight in the syntheses.
- **Book bodies** are not openly available, so no book chapter was read:
  - Conn–Gould–Toint, *Trust-Region Methods* (SIAM 2000) and *LANCELOT* (Springer 1992): abstract or metadata cards only. The SIAM front matter of *Trust-Region Methods* was refused with 403.
  - Conn–Scheinberg–Vicente, *Introduction to Derivative-Free Optimization* (SIAM 2009), which appears on three lists: the table of contents, both errata lists, the 2011 addendum and two published reviews were read (cards `k01`). The chapters themselves were not. A third review (MAA Reviews, 2009) returned 404 and is logged as a lead.
  - Audet–Hare, *Derivative-Free and Blackbox Optimization* (Springer 2017, metadata-level): for the 2nd edition (2026), the front matter (preface and contents) was read (card `k01`). The chapters were not.
  - Powell, *Approximation Theory and Methods* (CUP 1981): metadata only.
- **Powell's pre-1994 papers.** 129 of his 148 no-oa works are from before 1994. They include:
  - the 1964 conjugate-direction method;
  - the 1969 augmented-Lagrangian paper;
  - the 1977 conjugate-gradient restarts paper;
  - the 1978 paper "A fast algorithm for nonlinearly constrained optimization calculations".

  The 1994 COBYLA paper is also closed. His derivative-free period is read far better than his earlier work: 31 of the 49 dated index rows from 1994 on have open text (28 of his 46 works, plus the two interviews and the memoir; one undated society notice, S211, has none), against 8 of 137 before 1994.
- **Scheinberg’s student mode.** The interview includes career advice [T001 2:02:18–2:03:06]. How she conducts a research meeting remains unrecorded in the material read.
- **Five works were unreadable as indexed.** Their cards explain which file or version was available (Conn S093, Scheinberg S067 and S133, Audet S025 and S067).

### How to extend

1. **Get a legitimate copy.** Sources are a library, publisher access or the author.
2. **Name the file like the index.** Use `<ID>-<year>-<first eight title words, lowercased, hyphenated>.pdf`, the stem `acquire_fulltexts.py` uses. For example, `S025-2002-uobyqa-unconstrained-optimization-by-quadratic-approximation.pdf`.
3. **Put it in `product/dfo-team/<researcher>/references/sources/papers/`.** Git ignores downloaded PDFs and `papers/txt/`. It tracks `papers/INDEX.md` and `papers/abstracts.json`. Check by hand that the file is the paper, because the title check only runs on downloads.
4. **Re-run the acquire script.** Use `python3 scripts/acquire_fulltexts.py product/dfo-team/<researcher> --only <ID>`. It extracts the text, OCRs scans, and sets `Full text = txt` and `Source = manual`. Run it in the checkout that holds the other papers' PDFs and `txt/`: rows without local files keep their committed status, but their quotes cannot be re-verified. If an older copy of the script reset those rows to `no-oa`, restore the index with `git checkout -- product/dfo-team/<researcher>/references/sources/papers/INDEX.md`.
5. **Plan a new round.** Use `python3 scripts/plan_reading_batches.py product/dfo-team/<researcher> --round <next> --no-abstract --exclude /tmp/<researcher>-round1.json,… > /tmp/<researcher>-round<next>.json` (`--exclude` takes the earlier rounds' plan files, comma-separated), keeping the plan JSON outside the repository. Works that have text but only an abstract or metadata card are batched again.
6. **Read with the brief above.** Run `verify_card_quotes.py` and `mark_read_from_cards.py`. In the member’s `references/research/07-paper-cards.md`, add or update the row by hand from the digest, following the neighboring rows. All five DFO indexes use a legacy format. Automatic regeneration applies to indexes created by `build_card_index.py`. Then apply the conservative-update rules to `SKILL.md`, `09-evidence-ledger.md` and `technique-catalog.md`.

This team is configured by [team.json](team.json). The steps above are now also packaged in the generic kit of this repository (for new material: `scripts/workflows/team-increment.js`); see the [research-team playbook](../../references/research-team-playbook.md).

## Privacy and integrity

- Members’ `references/sources/private/` folders are git-ignored and never read.
- PDFs and extracted text are git-ignored for copyright reasons. The public evidence includes the indexes, abstracts, cards and syntheses. Caption transcripts under `papers/txt/` are also git-ignored.
- Full texts came only from legitimate open copies: arXiv, Unpaywall, author pages, institutional report series and open repositories.
- The integrity rules in each skill still apply. Paper cards cite pages or identify abstract-level evidence. Talk cards cite elapsed time. Scheinberg’s recordings document her public explanations. Claims about research practice still require paper evidence.
