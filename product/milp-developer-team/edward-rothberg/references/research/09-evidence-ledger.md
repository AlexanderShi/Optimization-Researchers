# Edward Rothberg · Evidence ledger

## Contents

- [How to Use, front matter and disclaimer](#how-to-use) · [Taste: marks](#taste-marks) · [Taste: warning signs and quick-check](#taste-warnings)
- [Method 1](#method-1) · [Method 2](#method-2) · [Method 3](#method-3) · [Method 4](#method-4) · [Method 5](#method-5) · [Method 6](#method-6)
- [Stage workflows](#workflows)
- Heuristics: [1](#heuristic-1) · [2](#heuristic-2) · [3](#heuristic-3) · [4](#heuristic-4) · [5](#heuristic-5) · [6](#heuristic-6) · [7](#heuristic-7) · [8](#heuristic-8) · [9](#heuristic-9) · [10](#heuristic-10)
- [Common misreadings](#misreadings)
- Anatomies: [Concurrent Crossover](#anatomy-cc25) · [PDHG-based MIP heuristic](#anatomy-miph26) · [RINS and polishing](#anatomy-rins-polishing) · [Closing the Gap](#anatomy-gap00) · [thesis](#anatomy-thesis) · [nested dissection (BEND)](#anatomy-bend) · [presolve study (PRE20)](#anatomy-pre20)
- [Anti-patterns](#anti-patterns) · [Trajectory](#trajectory) · [Academic lineage](#lineage) · [Inner tensions](#inner-tensions) · [Mentor Voice](#mentor-voice) · [Roundtable Card](#roundtable-card)
- [Honest Boundary](#honest-boundary) · [Corrections](#corrections) · [Promotions and the candidate pool](#promotions) · [Rejected updates](#rejected) · [Held back](#held-back) · [Sources appendix](#sources) · [Card key](#card-key)

> Date: 2026-12-05 (stage T3.6, team-synthesize). The full evidence behind [../../SKILL.md](../../SKILL.md). SKILL.md keeps, per item, the strongest statement and cards, a one-line say–do verdict with the card counts, at most four variant or correction bullets and a pointer to the matching section here. Each section has up to four parts: **Full-text evidence** (copied word for word from [08-deep-reading-synthesis.md](08-deep-reading-synthesis.md), which is traceable to the cards, or written here from the named cards), **Added in T3.6** (what this pass wrote into SKILL.md, with card ids, and what it left here), **Not carried into SKILL.md** where that list is long, and **Before T3.6 (moved verbatim)**: the SKILL.md item as it stood on 2026-12-04, built from web research and a partial read, so nothing is lost; its headings are set in bold and its links re-pointed to work from this folder. Section numbers (§) inside copied 08 text refer to 08's own sections.
>
> **How to read.** `[D047 p. 54]` is paper card D047 at the `[[page N]]` page of the file listed for that id in [../sources/papers/INDEX.md](../sources/papers/INDEX.md). Five works were read in another version and carry its word: D003, D008 and D012 in their Stanford report versions (`[D008 TR p. 4]`), D030 and D032 in the authors' revised preprints (`[D030 preprint p. 11]`). Talks are cited by recording time (`[T007 12:35–14:02]`), the 2013 slides H001 by file page, which is the slide number. Abstract- and metadata-level cards are cited by id only. In the *Before* blocks, source keys such as IJCAI89 p. 205 or ZR16-44 p. 3 are printed pages; the [card key](#card-key) gives each key's card and page offset. Marks: ✅ evidence · ⚠ variant (kept, nothing deleted) · ✗ contradiction or correction. PD, DM, EP and WM ids are entries of [../technique-catalog.md](../technique-catalog.md). In the parts written in this pass, quotation marks enclose only text that a card copied verbatim from the work (the digests' 114 quotes pass `verify_card_quotes.py`: 113 exact, 1 equal up to spacing; every quotation added in this pass was re-found in a card and, for the phrase "7 or more" taken from card prose, in its text file [D001 p. 5]), and wording of SKILL.md itself is set in italics. Text copied from 08 keeps 08's own marks, which since the review also set SKILL.md wording and 08's proposed text in italics; the *Before* blocks keep the earlier SKILL.md's quotations.
>
> **Voices.** Sole-authored and read: the thesis D009, the five preprints of 2025–26 (D051–D055) and the polishing patent D058 (sole inventor). His own voice in talks: T001 (with its slides H001), T004 and T007 as sole speaker; T002 and T003 as interviews; T006 from 22:17 on; one attributable turn in the T005 panel [T005 34:08–35:14]. Everything else is co-signed, mostly without a division of labour. Stated shares: help with the methodology of D022, thanked in its acknowledgements [D022 p. 17]; the minimum-degree post-pass on separators from his manuscript [D029 p. 5; D030 preprint p. 9]; the AMF ordering as his own code [D032 preprint pp. 2, 4]; Bixby's remark that he played a major role in RINS [T005 37:11–37:34] (observed). Accounts of Gurobi's or CPLEX's code in talks are team accounts (08 header).
>
> **Not carried.** The cards' reading notes on inconsistencies inside a work (a table that disagrees with its text, a recount of a stated range, a slip between a description and a claim) are not findings about the researcher or his coauthors and are not used here; the [catalog](../technique-catalog.md) keeps one neutral lesson (WM12).
>
> **Sealed material.** Nothing sealed in `holdout.md` is used: no point, quote or decision of a sealed item appears in this file, and no card page that carries one is cited. Copies of 08 text are verbatim (08 as revised after the T3.6 review of 2026-12-05) except that one page range is narrowed to the pages that carry the point (marked *[narrowed]*); two passages close to sealed points are held back ([Held back](#held-back)). The card batch files under `cards/`, the card index `07-paper-cards.md` (some of its one-line rows restate sealed points), notes 01, 02, 03 and 06, `holdout.md` and `FIDELITY.md` are named here without links and are not opened while the skill is used or tested; this ledger cites them only by card id with page or time. See [Held back](#held-back).
>
> **Scope and counts.** One section per SKILL.md item, plus the corrections, the promotion record, the rejected updates, the sources and the card key. Research Integrity Rules, Answer Standard, Research Task Routing and Agentic Protocol are unchanged in SKILL.md; Activation Rules changed only inside the quoted first-activation disclaimer. Coverage (`team_status.py --coverage`, 2026-12-05): 0 Scholar rows · 57 distinct works indexed · 32 open full texts · 30 read in full · 2 in part · 19 abstract only · 5 metadata only · 1 skipped · 0 book material · 7 / 7 talks carded · 114 quotes verified. Word budget after this pass: 11,635 words by `answer_standard.py --words` (8,386 before; target about 11,500, hard limit 13,000); after the review fixes: 11,886 words (the additions the review asked for, partly offset by moving history-only bullets and the first Corrections list here).

<a id="how-to-use"></a>

## How to Use, front matter and the first-activation disclaimer

### Added in T3.6

- **Front matter**: `researched:` 2026-12-04 → 2026-12-05. The description's source clause *distilled from his papers (1989–2026, including five sole-author arXiv papers of 2025–26), a patent, talks and colleagues' accounts* → *distilled from 32 of his works read in full or in part (1989–2026, from the Stanford thesis to five sole-author arXiv papers of 2025–26), seven recorded talks and colleagues' accounts* (coverage row above); 845 characters. The trigger sentence (*Triggers: …*) and the non-trigger clause are unchanged.
- **Who and what**: *principal advisor Anoop Gupta [D009 p. 6]* (08 §3.2 item 11). The PhD year stays 1992: the thesis report is dated November 1992 [D009 p. 5]; the 2003 journal biography gives 1993 [D038 p. 19] (08 §3.2 item 16, not resolved).
- **Weak spots**: *cut design, branching, conflict analysis, symmetry* + *(co-signed descriptions only, no design method of his own)* (08 §3.2 item 4; [Corrections](#corrections)).
- **Evidence format**: card ids with file pages, the version words TR and preprint, talk times, slide pages and abstract-level ids without pages (08 header, Citation form); the source keys kept, with their offsets moved to the [card key](#card-key) (08 §3.3); the labels *co-signed*, *observed*, *inferred*, *captions*; pointers to this ledger and to the technique catalog.
- **Voices** (new paragraph, condensed from the 08 header, like this ledger's Voices note): his own texts and talks; the stated shares [D030 preprint p. 9; D032 preprint pp. 2, 4; T005 37:11] and the D022 acknowledgement of his help with the methodology [D022 p. 17]; talk accounts of closed code are team accounts.
- **Activation Rules**: only the quoted first-activation disclaimer changed, from the coverage row: *32 of his 57 indexed works read in full or in part (among them the thesis at chapter level, the 2000 CPLEX paper, the RINS companion paper, the presolve reports, four patent documents and the five 2025–26 arXiv papers), 24 known only from abstracts or metadata (the RINS and polishing journal papers among them), his seven recorded talks read in full (six from automatic captions, not checked against the audio)*; the line prefix, the quotation marks and the text after them are unchanged, and every other line of the section is byte-identical. The Blind spots line still says *say in one sentence that his record is silent* on cuts, branching, conflict analysis and symmetry; the full texts make *silent* imprecise (08 §3.2 item 4), so the Honest Boundary now says how to read it, and a hand edit of that line is proposed to the operator.

### Fixed after the T3.6 review (2026-12-05)

- **Front matter**: *seven recorded talks* → *eight recorded talks* (the 2019 clip CLIP19 is used without a card).
- **Weak spots**: *(co-signed descriptions only, no design method of his own)* → *(co-signed descriptions or talk remarks only; no design method of his own)*: for branching and cut selection the record is one co-signed sentence [D047 p. 65] and talk remarks [T001 40:30–45:17; T004 31:46–32:16].
- **Domain fit**: the translation of Method 5's LP evidence to the tree is labelled *inferred*.
- **Evidence format**: the partial offset list (*file = printed for the 2025–26 papers and GAP00; IJCAI89 file = printed − 198; thesis + 14; ZR16-44 + 2*) replaced by one rule: convert a card page with the offset column of the [card key](#card-key) before citing it in a reply (e.g. [D046 p. 13] = RAMP 2014 p. 193, file = printed − 180; patents by column); + cards are read through this ledger and the catalog, local texts only at a cited page; + the legend of ⚠ and ✗.
- **Voices**: the 1995 DSM study is no longer counted as a stated share: its acknowledgements thank him for help with the methodology [D022 p. 17], and he is fourth of its five authors [D022 p. 1].
- **First-activation disclaimer** (inside the quotation marks only): the T3.6 wording above → *32 of his 57 indexed works read in full or in part, 24 known only from abstracts or metadata (the RINS and polishing journal papers among them), seven of his eight recorded talks read in full (six only as automatic captions, not checked against the audio)*; the line prefix, the marks and the text after them unchanged.
- **Blind spots line of Activation Rules**: unchanged (*say in one sentence that his record is silent*); the proposed operator hand edit stands, and the Honest Boundary keeps its reading instruction until it is made.

### Before T3.6 (moved verbatim)

*Front matter:*

```text
---
name: edward-rothberg
description: |
  Edward (Ed) Rothberg's research craft in MIP and LP solver engineering, distilled from his papers (1989–2026, including five sole-author arXiv papers of 2025–26), a patent, talks and colleagues' accounts. Use it to decide whether a solver component or a new LP engine (PDHG, GPU) is worth building, to bound its payoff before coding, to design heuristics, self-switching defaults and the use of spare cores inside the solver, to set a benchmark's baseline, test set, hardware and accuracy rules, and to judge or write up a speedup claim. Triggers: "Rothberg lens", "Ed Rothberg", "ask Rothberg", "how would Rothberg approach this", "use Rothberg's method", "Rothberg.skill", "用 Rothberg 的视角". Also loaded by milp-developer-roundtable. Not for general questions or Gurobi or CPLEX user support.
type: research-craft
researched: 2026-12-04
---
```

*How to Use:*

**How to Use**

**Who and what.** Edward (Ed) Rothberg: Stanford PhD 1992 on sparse Cholesky (Anoop Gupta's group); Intel; Silicon Graphics (orderings, a parallel barrier for CPLEX); CPLEX from 1997, senior director of CPLEX R&D 1998–2005 (INF13); Gurobi co-founder in 2008, CEO 2015–2022, Chairman and Chief Scientist since January 2023 (PR23). This skill distils **how he decides what to build into a solver, how to build it and how to know it pays**, not what Gurobi contains.

**Strengths**: scoping from phase profiles; heuristics and defaults built inside the solver; experiment design (baseline, set, hardware, accuracy); judging results; single-question write-ups. **Weak spots**: literature review, supervision, reviewing, product scope; cut design, branching, conflict analysis, symmetry; MINLP, decomposition.
**Domain fit**: MIP solver developers use Methods 1–6 directly. Method 5's LP and PDHG evidence translates to LP re-solves in the tree and to heuristic acceptance. For a component with no stand-alone rival (a cut family, a reduction), Method 1's baseline is the default with that component off (H9).

**Evidence format.** `CC25 p. 7` = source key (Sources) and page; `[12:35]` = recording time; *observed* = others' accounts; *inferred* = this skill's reading; *captions* = automatic YouTube captions. Increment tags (*new*, *deepened*, *overturned*) compare with a snapshot written before the research ([00 prior](00-prior.md)).

*The first-activation line of Activation Rules:*

- On first activation say once: "This is distilled from Edward Rothberg's public work, not his own advice: his five 2025–26 arXiv papers and three earlier papers (1989, 1992, 2000) read in full, the 2016 presolve report in part, the RINS and polishing papers and most other papers by abstract only, eight talks (seven from automatic captions) and colleagues' accounts, researched on 2026-12-04." Do not repeat it. In the reply it is one sentence in the Basis footer, not an opening paragraph (Answer Standard).

<a id="taste-marks"></a>

## Taste: marks of good research

### Full-text evidence (08 §2.7, copied)

- **Taste marks.** 1 (a fair win): [D001 pp. 2, 7; D003 TR p. 13; D030 preprint p. 11; D051 p. 7; T007 12:35–14:02]. 2 (honest accounting): "Consequently, a major new insight is needed if we are to obtain significant speedup from parallel processing." [D001 p. 7]; a null result printed [D008 TR p. 17]; a component gain not passed off as an end-to-end gain [D032 preprint p. 6]; examples in which the defaults are not enough [D035 pp. 3, 23–26]; losses printed [D037 pp. 8–10; D046 p. 12; D047 pp. 14, 18, 65; D051 pp. 6–7; D053 pp. 9, 12; D055 pp. 2, 15]. 3 (many small gains): [D035 p. 3; T002 26:51–27:50; D046 pp. 13–15; D055 p. 1]. 4 (scepticism settled by measurement): [D001 p. 7; D008 TR pp. 2–3; H001 pp. 11, 26–27; T004 52:12–52:35; T007 12:35–14:02]. 5 (practice as the yardstick): [T002 43:11–43:27, 45:40–45:54, 58:29–59:19; T003 6:15–9:32; D032 preprint pp. 1, 3; D037 p. 3]. 6 (generality): [T003 4:56–5:11; T006 34:01–36:34; D058 pp. 8–9; D042; D005 p. 46]. 7 (a verdict belongs to its context): [D025 pp. 8–9; D008 TR p. 18; T002 25:24–25:53]. Warning sign 2: [T002 45:26–45:54].

### Added in T3.6

- Each mark keeps its claim and now rests on at most three cards: 1 [D001 pp. 2, 7; D051 pp. 6–8; T007 12:35–14:02]; 2 the 1989 negative in his words, "Consequently, a major new insight is needed if we are to obtain significant speedup from parallel processing." [D001 p. 7], the cold-started interior point named the winner with the 6 against 16 anecdote count [D053 pp. 9, 12] and the component gain not passed off as end-to-end [D032 preprint p. 6], the observed speedup distributions (04 E13) kept; 3 [T002 26:51–27:50; D035 p. 3; D046 pp. 13–15]; 4 [D008 TR pp. 2–3; T004 52:12–52:35; T007 12:35–14:02], with MIPH26 for building on a contender once measured; 5 [T002 43:11–43:27; T003 6:15–9:32; D032 preprint pp. 1, 3]; 6 [T006 34:01–36:34; D058 pp. 8–9; T003 4:56–5:11]; 7 [D008 TR p. 18; D025 pp. 8–9; T002 25:24–25:53] (widely cited constants re-measured and corrected).
- Not carried into SKILL.md (kept above): the other cards of the 08 list (mark 1: D003, D030; mark 2: D008, D035, D037, D046, D047, D051, D055; mark 3: D055; mark 4: D001, H001; mark 5: D037; mark 6: D042, D005).
- The earlier source keys map to these cards ([card key](#card-key)): IJCAI89 = D001 (file = printed − 198), CC25 = D051, GLP25 = T007, MIPH26 = D055, HYB26 = D053, OPX19 = T002, SIM13 = T001 and H001, PAR20 = T004, FOR21 = T006, PAT06 = D058, SIMAX98 = D031 (abstract), HK96 = D025, SISC98 = D030 (its 39% figure is in the BEND anatomy, kept in this ledger since the review [D030 preprint pp. 1, 15, 18]).
- Fixed after the review: mark 4's key MIPH26 → [D055 pp. 1–2].

### Before T3.6 (moved verbatim)

**Marks of good research**

1. **A fair win** *(new)*: a result counts only against the best option the user already has, on equally current hardware, at equal accuracy. Evidence: CC25 pp. 1, 7–8; GLP25 [12:35]–[14:02]; MIPH26 p. 6; IJCAI89 pp. 200, 205.
2. **Honest accounting** *(new)*: cost beside gain; failures, losing comparisons and set bias printed. Evidence: 39% better orderings at about 2.7 times MMD's runtime (SISC98 abstract); cold-started barrier named the overall winner, 6 wins against 16 losses for his hybrid (HYB26 pp. 9, 12); a set he calls very biased (CC25 p. 8); no overall advantage stated before the favourable cases (MIPH26 p. 15); speedup distributions with the bad tail given to outsiders (observed, [04 E13](04-mentorship.md)).
3. **Many small cooperating gains over one big idea** *(new)*: 20–30 ideas of 1–2% per release (OPX19 [27:06], captions); a "barrage" of cooperating techniques (GAP00 p. 3); the ensemble finds incumbents a monolith would miss (MIPH26 pp. 1, 15).
4. **Scepticism settled by measurement** *(new)*: parallel, GPU and quantum claims wait for measurements on real models (IJCAI89 p. 205; CC25 p. 9; PAR20 [52:12]), yet he builds on a contender once measured (MIPH26).
5. **Practice is the yardstick** *(deepened)*: a method matters when it changes what users run (SIM13 [13:30]; HYB26 p. 4; OPX19 [43:11]).
6. **Generality over special-purpose cleverness** *(deepened)*: domain-independent methods survive business changes and gain from each release (POL07; PAT06 background; FOR21 [33:37]–[35:57]; PR26).
7. **A verdict belongs to its context** *(deepened)*: received numbers get re-measured (SIMAX98; HK96; HYB26 pp. 1, 4).

<a id="taste-warnings"></a>

## Taste: warning signs and quick-check

### Full-text evidence

- Warning sign 2 (08 §2.7, Taste marks bullet, last sentence, copied): Warning sign 2: [T002 45:26–45:54].
- Warning sign 3 rests on 08 §2.7, H5 row (copied): "Nevertheless, such a small set of problem instances does not provide any meaningful results, and indeed, additional tests that we have conducted showed that the speed-up in Table 23 is just an artifact of performance variability." [D047 p. 40]; on 08 §7.3, Variability (copied): a seed example beside a speedup claim [H001 p. 29] (card H001: 509 s at default and 23 s with seed 2 on one model); and on 08 §2.7, Inner Tensions: his talks and sole-author papers give single figures [T001 35:18–35:28, 48:39–49:27; D051 p. 6; D055 p. 14].

### Added in T3.6

- Warning sign 1: *Rows 1–6* → *Rows 1–9* (two anti-pattern rows existed beyond 6 and one was added; see [Anti-patterns](#anti-patterns)).
- Warning sign 2: keys → cards: OPX19 [45:40] → [T002 45:26–45:54], and *he gives the share* (he supplies it, 08 §3.2 item 9); PAR20 [52:12] → [T004 52:12–52:35].
- Warning sign 3 *(new)*: *A surprising win from one run or a small set* [H001 p. 29; D047 p. 40], with the pointer to Inner Tensions (his own papers give single runs).
- Taste quick-check: a new item *Is each phase stopped where the next phase needs it, not at its own convergence?* (Method 5 step 5, 08 §5 A); the last item *If the verdict against it is old, has its context (hardware, algorithm, use) changed?* → *have the conditions under which it formed been listed and rechecked?* (H7 widened, 08 §5 E).
- Fixed after the review: warning sign 1 *Rows 1–9* → *Rows 1–6 and 9*: rows 7 and 8 rest on one card or none (a team rule [T004 3:26–4:52]; an observed remark), so they stay anti-patterns but are not taste warnings; row 9 gains a second, independent card [D051 pp. 3–4].

### Before T3.6 (moved verbatim)

**Warning signs of bad research**

1. Rows 1–6 of Research Anti-patterns.
2. Trends judged without customer models: the share of customer models that are QUBO (OPX19 [45:40]); quantum still a science project (PAR20 [52:12]).

**Taste quick-check**

- [ ] Does it beat the full default (concurrency included), not just the method it modifies?
- [ ] Was the changed phase's share of runtime or final incumbents measured before building, and is the ceiling worth it?
- [ ] Were the set's rule and bias direction written before the runs?
- [ ] Are accuracies equal, measured on the original model?
- [ ] Does it use only what the formulation carries, through the existing components?
- [ ] Can it tell, per model and during the solve, that it is not paying, and step aside?
- [ ] Are its costs and losses printed beside the gain?
- [ ] If the verdict against it is old, has its context (hardware, algorithm, use) changed?

<a id="method-1"></a>

## Method 1: The baseline is what the user can already run

### Full-text evidence (08 §2, copied)

| Method | Cards (E / V / C) | Studies | Full or partial cards | E by period | Say–do after the full texts |
|---|---|---|---|---|---|
| M1 The baseline is what the user can already run | 30 (26 / 4 / 1) | 28 | 27 | 6 / 4 / 4 / 7 / 5 | ✅ stated and practised 1989–2026; a rival's hardware is brought up to date from 1989, one's own hardware generation only from 2025 |

**Method 1 · The baseline is what the user can already run**

- **Strongest practice.**
  - Stanford, 1989–1993. "Since we will be computing the speedups of the parallel implementation based on the execution time of the sequential implementation, we must make sure that sequential version is as efficient as possible." [D001 p. 2]; a rival's 100-fold parallel speedup discounted for its slow baseline machine and for a test problem with nothing to beat [D001 p. 7]; a rival's fivefold speedup over SPARSPAK renormalised once a sequential code twice as fast exists: "Thus, good speedups relative to these sequential codes proved not to imply good performance overall." [D003 TR pp. 7, 9, 12]; published parallel triangular solves re-run on a current machine against an efficient sequential code [D008 TR pp. 2–3, 7]; "All speedups are computed relative to a left-looking supernode-supernode sequential code, the sequential code that gave the best overall performance." [D009 p. 147], and that code receives the amalgamation the parallel method uses, which speeds it up by 1–14% [D009 p. 140; D012 TR p. 15].
  - Rivals get their best case: a supercomputer's published figures adjusted to its current faster clock, with the ordering time a user also pays added [D002 pp. 14–15]; hand-coded Cray assembly timed at a production clock, in the Cray's favour [D003 TR p. 13].
  - SGI, 1997–98 (with Hendrickson). The reference is the strongest minimum-degree code, chosen over the more used MMD with written reasons: "Thus, the AMD code we use is a fairer basis for comparison." [D030 preprint pp. 10–11; D029 p. 6]; MMD and METIS stay in the table, one machine and one optimisation level for all codes [D030 preprint p. 10]; a handicap of the authors' own AMF code is disclosed [D032 preprint p. 4].
  - CPLEX and Gurobi (co-signed unless noted). Default CPLEX and the rival heuristic in the authors' stronger re-implementation as baselines [D037 pp. 6–7]; the current release at full default as the reference of every knock-out [D046 pp. 10–11; D047 pp. 4–5]; the shipped crossover basis selection as baseline, outliers checked against outside codes [D045 pp. 24, 29] (a colleague's slides); in his talks, concurrent LP beating both single algorithms [H001 p. 24] and the default concurrent LP as the 1.0 reference with every single algorithm slower on both machines [T004 18:57–20:11].
  - 2025–26 (sole author). The default concurrent LP measured against the same PDHG baseline (5.10x on the CPU, 2.75x on the GPU) before any claim of impact, then a subset where PDHG is the user's best option: "If all we have done is close a portion of the sizable performance gap to the default approach, then we are not really evaluating the practical impact of the approach." [D051 pp. 6–8]; the alternatives get the best current CPUs, and the GPU's factorization lead reads about 4.5x against its host CPU and about 1.5x against a 64-core EPYC [T007 12:35–14:02, 24:11–25:23]; CPU and GPU in one machine with component speed ratios [D051 p. 6; D054 p. 11]; cold interior point named the overall winner [D053 pp. 9, 12]; the concurrent root LP as the MIP baseline [D055 pp. 6, 15].
- **Stated.** [D001 p. 2] above; parallel methods must rest on more efficient sequential methods [D027] (abstract); a verdict on MIP drawn from a weaker solver gives the wrong impression, said with a vendor's interest and without a measurement of his own [T002 37:00–38:47]; the alternatives deserve the best hardware [T007 12:35–14:02].
- **Say–do update.** ✅ unchanged and now traced from 1989. Precision: a rival's hardware is brought up to date from 1989 [D002 pp. 14–15; D003 TR p. 13]; one's own hardware generation enters the rule in 2025 [T007 12:35–14:02; D051 p. 6]; in 1989 the discipline covered the sequential code [D001 p. 2].
- **Variants.** Each parallel code against its own fastest serial counterpart, the parameter chosen per matrix [D007 pp. 6–7]; interior point without crossover as baseline rather than the concurrent default [D053 pp. 8–9]; the operator's current tool as baseline with hardware parity not stated [D049] (abstract); a single patent speed claim against an unnamed conventional solver, with no hardware or accuracy stated [D050 p. 15] (co-invented; patent genre).
- **Contradiction (weak).** §3.1.
- **Proposed text.**
  - Practice: add the 1989–1998 lines (best sequential code; renormalisation when a stronger code appears; the baseline given the method's preprocessing gain; the rival's best case; the strongest reference with written reasons) [D001 pp. 2, 7; D003 TR pp. 7–13; D009 pp. 140, 147; D012 TR p. 15; D002 pp. 14–15; D030 preprint pp. 10–11].
  - Step 2: *Give the baseline every gain your preprocessing also gives it, and choose the reference that your own preprocessing helps least* [D009 p. 140; D012 TR p. 15; D030 preprint pp. 10–11].
  - Limitations: in two co-invented power-grid patent documents the baseline is unnamed [D050 p. 15] or ran on fewer nodes than the tool [D057 pp. 37–38]; patent genre, his share unknown.
  - Keys: IJCAI89 and BEND97 pages (§3.3); the Ghosh limitation (§3.2 item 5).

**The contradiction link (08 §3.1, copied)**

- **D057 → Method 1 (weak).** The application's case study runs the concurrent tool on 18 nodes against a full Gurobi MIP solve on one node [D057 pp. 37–38]: "the results of the enhanced polishing method were compared with the results of a Gurobi full MIP run performed on the same hardware using a single node" [D057 p. 38]. Step 1 holds (the baseline is the operator's full MIP solve); step 2 (equal resources) does not. The document is a patent application with five inventors, Rothberg fourth and on the application only, with no division of work stated [D057 p. 1]. **Decision:** a limitation line under Method 1 (genre and share named), not a change to the method; his papers keep equal hardware or state the ratio [D051 p. 6; D054 p. 11; T007 24:11–25:23].

### Added in T3.6

- **Evidence condensed** to the house format. Stated → "If all we have done is close a portion of the sizable performance gap to the default approach, then we are not really evaluating the practical impact of the approach." [D051 p. 7]. Practice → the best sequential code given the method's preprocessing gain [D009 pp. 140, 147]; the renormalised rival speedup [D003 TR pp. 7, 9, 12]; AMD as "a fairer basis for comparison" [D030 preprint pp. 10–11]; the default 5.10x and 2.75x ahead and the PDHG-friendly subset [D051 pp. 6–8]; the fastest current CPU and the GPU's host CPU [T007 12:35–14:02, 24:11–25:23]. Say–do with the counts of the 08 §2 table.
- **Variant bullets**: the rule grew (a rival's hardware from 1989, one's own generation from 2025) [D002 pp. 14–15; T007 12:35–14:02]; HYB26's baseline [D053 pp. 8–9]; ✗ the weak D057 contradiction [D057 pp. 37–38] (08 §3.1); ✗ the RINS companion's stronger rival [D037 p. 6] (08 §3.2 item 5).
- **Step 2**: one machine with component speed ratios [D051 p. 6]; the baseline given the preprocessing gain and the reference the preprocessing helps least [D009 p. 140; D030 preprint pp. 10–11] (08 §2 proposed text); rivals at their best case [D003 TR p. 13] (08 §5 B, Method 1 step 2 practice); catalog EP1, EP2. **Step 3**: EP3. **Step 4**: [D029 p. 6].
- **Limitations**: Ghosh's account now beside the companion paper [D037 p. 6]; the co-invented patents [D050 p. 15; D057 pp. 37–38].
- **Not carried into SKILL.md** (kept in the 08 text above): the 1989 statement [D001 p. 2] and the rival's 100-fold speedup [D001 p. 7]; [D012 TR p. 15]; the Cray times [D003 TR p. 13] beyond step 2; [D008 TR pp. 2–3, 7]; [D029 p. 6] beyond step 4; [D032 preprint p. 4]; [D037 pp. 6–7]; [D046 pp. 10–11; D047 pp. 4–5]; [D045 pp. 24, 29]; [H001 p. 24; T004 18:57–20:11]; [D054 p. 11]; [D055 pp. 6, 15]; the statements [D027] and [T002 37:00–38:47]; the variants [D007 pp. 6–7], [D049] and [D050 p. 15] beyond Limitations.
- **Earlier keys → cards**: IJCAI89 pp. 200, 205 = [D001 pp. 2, 7]; GLP25 [12:35]–[14:02] = [T007 12:35–14:02]; CC25 pp. 5–8 = [D051 pp. 5–8]; MIPH26 p. 6 = [D055 p. 6]; BEND97 pp. 8–9 = [D029 pp. 6–7].

### Fixed after the T3.6 review (2026-12-05)

- **Different from standard practice** corrected (the full texts contradict the earlier line, which the Before block keeps): *a set where the default already wins is disqualified, not reported* → *reported as context but set aside as evidence of practical impact [D051 p. 7]*: CC25 prints the public-set gains (2.08x CPU, 1.49x GPU) and then sets the set aside because the default is 5.10x and 2.75x ahead [D051 pp. 6–7]. See [Corrections](#corrections).
- **Say–do**: the link breakdown stays here (the 08 §2 row above: 30 cards link the method, 26 evidence, 4 variant, 1 contradiction; a card can carry two link types); SKILL.md keeps *full texts: 27 cards*.
- **Variant bullets**: each ✗ bullet now says whether it is a contradiction or a correction; HYB26's page [D053 p. 9] → [D053 pp. 8–9] (*without crossover* is in Table 1's caption on p. 8). Moved here as history that changes no step (verbatim): *⚠ A rival's hardware brought up to date from 1989 [D002 pp. 14–15]; one's own hardware generation only from 2025 [T007 12:35–14:02].*

### Before T3.6 (moved verbatim)

**Method 1: The baseline is what the user can already run *(new)***
**One line**: Measure against the strongest configuration a user could run today (full default, concurrency included, equally current hardware); a set where that default already beats the method's family by far cannot show practical impact.
**Evidence**:
- Stated: speedups count only after the sequential code is as efficient as possible; a rival's 100x claim is discounted as run on a slow machine (IJCAI89 pp. 200, 205, co-authored); newest GPUs against CPUs three or four years old misstate the frontier (GLP25 [12:35]–[14:02], captions); closing part of the gap to the default is not practical impact (CC25 p. 7); the MIP baseline uses concurrent LP so the automatic choice cannot miss a simple gain (MIPH26 p. 6).
- Practice: orderings renormalised to AMD once it proved the strongest minimum-degree code (BEND97 pp. 8–9); concurrent crossover gained 2.08x (CPU) and 1.49x (GPU) over baseline PDHG on the 43-model public set, but default Gurobi was 5.10x and 2.75x ahead, so he added a 90-model PDHG-friendly set (1.53x, 1.24x), CPU and GPU in one machine (CC25 pp. 5–8).
- Say–do consistency: ✅ stated and practised, 1989–2026.
**Steps**:
1. The baseline is what the user would run without the method: the full default with its concurrency; the family's own baseline is a second line.
2. Make every baseline as fast as it can be: tuned sequential code before any parallel speedup; current hardware on both sides, ideally one machine.
3. If the default beats the family baseline by a wide margin on the set, the set is context, not evidence: move to the subset where the family is the user's best choice, write its bias, report both sets.
4. Renormalise when a stronger competitor appears; report the baseline's wins as plainly as yours.
**Applies to stage**: experiment design; judging results.
**Different from standard practice**: a set where the default already wins is disqualified, not reported.
**Limitations**: needs the full product default and current hardware; his 90-model set is proprietary ([05 P1](05-peer-critique.md)); by Ghosh's account his RINS comparison used local branching as re-engineered by the RINS authors (05 §1.1).

<a id="method-2"></a>

## Method 2: Choose the test set for the question; write its rule and the direction of its bias

### Full-text evidence (08 §2, copied)

| Method | Cards (E / V / C) | Studies | Full or partial cards | E by period | Say–do after the full texts |
|---|---|---|---|---|---|
| M2 Choose the test set for the question; write its rule and bias | 29 (22 / 8 / 0) | 26 | 27 | 4 / 5 / 3 / 5 / 5 | ✅; the rule fixed before the runs from 1997, the direction of setup biases since 1989, a declared set bias in 2025 |

**Method 2 · Choose the test set for the question; write its rule and the direction of its bias**

- **Strongest practice.**
  - The frozen suite, 1997–98: "The test suite was selected before any of the experiments were performed." [D029 p. 6]; a written rule with named sources (every symmetric Harwell–Boeing matrix needing more than 100 million operations after minimum degree, plus named NASA and commercial sources) and the verdict shown to move with a subset (METIS ahead of AMD overall, about 4% behind without the three 3-D problems) [D030 preprint pp. 10, 12]; customer LPs taken from CPLEX 4.0 after its presolve, the over-representation of airline fleet models stated and justified: "This suite was chosen to represent a cross-section of large-scale LP problems available to us, and all were chosen before any results in this paper were generated." [D032 preprint pp. 3–4].
  - The CPLEX 6.5 LP study (co-signed): written filters (at least 10,000 rows after presolve, near-duplicates removed, one member per family, a memory filter) and stated bias directions: time-outs counted at the limit, "As a result the comparisons we made underestimated the actual improvements." [D035 pp. 8–9]; hardware and single-processor runs biased against barrier [D035 p. 12].
  - 2013: written exclusions (both algorithms under 0.01 s, neither within two hours; 809 of 1,242 LPs left) and the verdict at three thresholds [H001 pp. 17–19; T001 21:39–24:38].
  - 2014–16 (co-signed): models some Gurobi release solved within 10,000 s, disagreeing optima dropped, brackets by the slower run [D046 p. 11; D047 pp. 5–6]; readings that move with the bracket (dual fixing ×1.04 at 10 s, ×1.25 at 1,000 s) [D047 p. 24]; one clause held back (09, Held back).
  - 2025–26: a set built for the question with rule, provenance and declared bias: "The intent of studying this (very biased) set is avoid situations where you can reliably beat PDHG by simply not using PDHG." [D051 pp. 6, 8]; a public set for comparability and a 2,298-model mixed set for robustness, with their agreement reported [D053 pp. 6, 11]; generated graded families instead of the support-fed library: "Such benchmarking efforts have a significant limitation, though: they are point-in-time studies." [D054 pp. 2, 7–8; D054 p. 9, §3.4 only]; written windows, with inclusion conditioned on a baseline incumbent flagged [D055 pp. 6, 14–15]; one set per question, each rule said aloud [T007 5:49–7:31, 11:23–12:22, 42:14–42:40].
  - Earlier forms: the bias of the test material written next to the results (traces without Node-Query make them optimistic) [D001 p. 5]; the set's possible blind spots written into the report, with inputs imagined that would hurt each method [D005 pp. 47–48; D009 pp. 79–80]; the instance space covered through a validated model: "It is inadequate to simulate a sample of data points and infeasible to simulate all possibilities." [D004 pp. 3, 5]; instance classes chosen for the question, anecdotal entries marked [D025 pp. 2–3] (co-signed); two sets chosen because they differ, with instance features that explain why the verdict changes [D037 pp. 7–9, 12–13] (co-signed).
- **Stated.** Evaluation matrices must represent the sizes people would factor on the target machines [D027] (abstract); in 2013 the LP set was chosen so as not to favour either compared algorithm [T001 53:22–53:52]; in 2025 his LP set holds only models Gurobi can solve, so those with most to gain are missing [T007 11:23–12:22].
- **Say–do update.** ✅. Era: before 1997 sets are described rather than ruled (a variety of sizes and sparsities [D003 TR p. 6]; cut to three matrices for space, the rest asserted similar [D008 TR p. 5]; chosen for the question with the limit named afterwards [D012 TR pp. 8, 23]); the rule fixed before the runs from 1997–98 [D029 p. 6; D030 preprint p. 10; D032 preprint p. 3]; neutrality between compared algorithms in 2013 [T001 53:22–53:52]; a deliberately biased, declared set in 2025 [D051 p. 8].
- **Variants.** The bias direction printed for setups rather than sets [D022 pp. 3–5; D038 pp. 3, 7]; the best parameter per matrix reported without naming the upward bias of that reporting rule [D007 p. 6]; no printed bias direction for the 2014–16 knock-out sets, which are conditioned on Gurobi having solved each model [D046 p. 11; D047 p. 5]; no rule in an abstract [D026] or a patent [D050 p. 15].
- **Proposed text.**
  - Practice: add the frozen suites of 1997–98 and the 2000 LP filters with their bias directions [D029 p. 6; D030 preprint p. 10; D032 preprint pp. 3–4; D035 pp. 8–9, 12].
  - Step 2: for a component inside a pipeline, take its test inputs as the pipeline delivers them, after presolve and in the application's own order [D032 preprint pp. 3–4; D030 preprint p. 11].
  - Step 3 widened: §5 B.
  - Step 4 precision: say which summary moves; in 2013 the win count reversed while the geometric mean favoured barrier at every threshold (§3.2 item 1).
  - Limitations: the 2014–16 sets print no bias direction [D046 p. 11; D047 p. 5].

**New heuristic folded into step 3 (08 §5 B, copied)**

**B. Method 2 step 3 widened · Resolve every open setup choice against your claim, and say which way it cuts**

- **One line**: where an experimental setup leaves a choice (time-out accounting, simulator and model assumptions, error propagation, input order, the rival's hardware), take the option that biases against the claim and write the direction next to the result.
- **Cards**: time-outs counted at the limit, "As a result the comparisons we made underestimated the actual improvements." [D035 p. 9], and runs biased against barrier named [D035 p. 12]; "All of these assumptions minimize the burden on the communication controller and hence expose more fundamental limitations." [D022 p. 3; same in D038 p. 3], with a base speed ratio called generous to the less aggressive designs [D038 p. 7]; errors assumed to compound and confidence intervals added [D025 pp. 4, 9]; "We use the initial ordering given by the application to avoid unfairly penalizing minimum degree methods." [D030 preprint p. 11]; the rival's times adjusted in its favour [D003 TR p. 13; D002 pp. 14–15]; the alternatives deserve the best hardware [T007 12:35–14:02].
- **Checks**: §4 row 2. Co-signed except the 2025 statement; label it so.

**The SIM13 correction (08 §3.2 item 1, copied)**

1. **Method 2, practice (SIM13 threshold).** The skill says raising the threshold *changes which algorithm looks better*. The slides show the win count reversing (dual 541 against barrier 483 above 0.01 s; 121 against 207 above 1 s) while the geometric mean favours barrier at all three thresholds (0.95, 0.70, 0.49) [H001 pp. 18–19]; the talk says the same [T001 21:33–24:38]. Change: *the win count reverses; the geometric mean favours barrier at every threshold, from 5% to about twofold*.

### Added in T3.6

- **Evidence condensed**. Stated → "This suite was chosen to represent a cross-section of large-scale LP problems available to us, and all were chosen before any results in this paper were generated." [D032 preprint p. 3]. Practice → the frozen suite and the verdict that moves with a subset [D030 preprint pp. 10, 12]; the LP filters with bias directions [D035 pp. 8–9, 12]; the written exclusions and three thresholds [H001 pp. 17–19]; the declared biased set [D051 pp. 6, 8]; the generated graded families [D054 pp. 2, 6–8]. Say–do with the 08 §2 counts and its era line.
- **Variant bullets**: ✗ the SIM13 threshold correction [H001 pp. 18–19] (08 §3.2 item 1); neutrality in 2013 against a declared bias in 2025 [T001 53:22–53:52; D051 p. 8]; no bias direction for the 2014–16 sets [D046 p. 11; D047 p. 5]; sets described, not ruled, before 1997 [D003 TR p. 6; D008 TR p. 5].
- **Steps**: step 2 + pipeline inputs [D032 preprint pp. 3–4] (08 §2 proposed text; pool candidate *test a component on the inputs the pipeline delivers*, two works of one collaboration, used as practice) and EP5; step 3 widened by 08 §5 B [D035 p. 9; D022 p. 3; D030 preprint p. 11], co-signed except the 2025 statement [T007 12:35–14:02], and EP4, EP6; step 4 precision (which summary moves) [H001 pp. 18–19] and the conditioned-inclusion check [D055 p. 14], EP7.
- **Limitations**: the Say–do sentence on Gurobi's 2018 retraction (a company act) moved to the Honest Boundary's company-level line, which already carried it; nothing else removed.
- **Not carried into SKILL.md** (kept above): [D029 p. 6] (in Workflow C), [D032 preprint pp. 3–4] beyond step 2, [T001 21:39–24:38], [D047 pp. 5–6, 24], [D054 pp. 2, 7–8; D054 p. 9, §3.4 only] quote, [D055 pp. 6, 14–15], [T007 5:49–7:31, 11:23–12:22, 42:14–42:40], [D001 p. 5], [D005 pp. 47–48; D009 pp. 79–80], [D004 pp. 3, 5], [D025 pp. 2–3], [D037 pp. 7–9, 12–13], the abstract [D027], and the variants [D022 pp. 3–5; D038 pp. 3, 7], [D007 p. 6], [D026], [D050 p. 15].
- **Earlier keys → cards**: SIM13 slide 17, [23:30]–[24:38] = [H001 p. 17; T001 23:30–24:38]; ZR16-44 pp. 2–4 = [D047 pp. 4–6]; EAR26 pp. 7–8 = [D054 pp. 7–8]; MIPH26 pp. 6–7, 14 = [D055 pp. 6–7, 14]; GLP25 [10:03]–[12:00] = [T007 11:23–12:22] (08 §3.2 item 3).

### Fixed after the T3.6 review (2026-12-05)

- **Stated** labelled *co-signed* (D032 is co-signed with Hendrickson).
- **Say–do**: the link breakdown stays here (29 cards: 22 evidence, 8 variant).
- **Variant bullets**: the ✗ bullet marked *Correction, in the method's favour*. Moved here as history (verbatim): *⚠ Before 1997 sets are described, not ruled [D003 TR p. 6; D008 TR p. 5].*
- One clause of the copied 2014–16 line above is held back ([Held back](#held-back)).

### Before T3.6 (moved verbatim)

**Method 2: Choose the test set for the question; write its rule and the direction of its bias *(overturned in part)***
**One line**: Fix the question first, pick or build the set that answers it, write its selection rule before the runs and its bias in the paper, and show whether the verdict moves with the "hard" threshold.
**Evidence**:
- Stated: his LP set holds only models Gurobi can already solve, so those with most to gain are missing (GLP25 [10:03]–[12:00], captions); the support-fed library is partly pathological, fit for robustness rather than typical performance, and short of model families (EAR26 §3.4); fewer solved models may be a selection effect when inclusion required a baseline incumbent (MIPH26 p. 14).
- Practice: 1,242 LPs filtered to 809 by a written rule, and raising the "hard" threshold from 0.01 s to 1 s changes which algorithm looks better (SIM13 slide 17, [23:30]–[24:38]); models whose optimum differs between versions excluded (ZR16-44 pp. 2–4, co-authored); six LLM-generated families of 100 graded instances with realistic limits in the prompt (no fleet larger than any real airline's; EAR26 pp. 7–8); MIPLIB 2017 narrowed to 87 models by a written window, read by node-count bracket (MIPH26 pp. 6–7).
- Say–do consistency: ✅. Gurobi's 2018 retraction of claims on a self-selected MIPLIB subset is a company act, not his documented practice.
**Steps**:
1. Write the question: typical performance, payoff where the family competes, robustness, or growth with size.
2. Choose the source by the question: the support library for robustness; generated graded families for typical performance and growth; the family-wins subset for "does this improve the family"; a public set for comparability.
3. Write the selection rule (runtime window, solved by some version, disagreeing optima removed) and the bias direction before the runs.
4. Report at two or more thresholds or brackets; say whether the verdict moves; check for inclusion conditioned on the baseline.
**Applies to stage**: experiment design; writing.
**Different from standard practice**: the set follows the question and its bias is printed; no claim of neutrality.
**Limitations**: proprietary sets cannot be rerun; a presolve gain reported on Gurobi's internal set came out roughly neutral when SCIP 10 re-implemented the idea on MIPLIB 2017, not a replication (arXiv:2511.18580; 05 C7); generated data are synthetic by his own account.

<a id="method-3"></a>

## Method 3: Bound the payoff before building: phase accounting, a ceiling, then the residual

### Full-text evidence (08 §2, copied)

| Method | Cards (E / V / C) | Studies | Full or partial cards | E by period | Say–do after the full texts |
|---|---|---|---|---|---|
| M3 Bound the payoff before building | 34 (22 / 13 / 0) | 32 | 30 | 6 / 4 / 1 / 7 / 4 | ✅ before building in the parallel work of 1989–1999, the talks and MIPH26; ⚠ after building, as attribution, in the release and presolve studies, CC25 and HYB26 |

**Method 3 · Bound the payoff before building: phase accounting, a ceiling, then the residual**

- **Strongest practice.**
  - Ceilings before the algorithm changes: "Since the triangular system solve steps comprise roughly half of the ICCG computation, overall speedups would be limited to a factor of at most two." [D008 TR p. 20]; the sequential solve's 17 MB/s on a 67 MB/s bus allows at most four productive processors [D008 TR p. 4]; the loss then chased data structure by data structure before the algorithm is touched [D008 TR pp. 7–15].
  - The thesis, now read at chapter level: "It is our belief that the best way to understand parallel performance is to compare achieved performance with simple performance upper bounds" [D009 p. 100]; maximum-load and critical-path bounds, a budget of named losses accounting for about 50% utilisation, and ceilings before scaling (twice the concurrency needs eight times the work; a 100-fold speedup needs about 10 billion flops) [D009 pp. 100–110]; panel methods judged unfit for large machines [D009 p. 116].
  - Separately measured losses predict a speedup: "These two factors combine to give a relatively accurate performance prediction." [D012 TR p. 20]; runtime accounted by resource before anything is built, "The major bottleneck in sparse factorization on a high performance workstation is not the number of floating point operations, but rather the cost of fetching data from main memory." [D002 pp. 3–4]; a lock-share ceiling against measured speedups, the residual traced to idle time, grain and contention, redundant work ruled out with a counter [D001 pp. 5–6].
  - The DSM study, whose acknowledgements thank him for help with its methodology, "We would like to thank Edward Rothberg for his help with the methodology of this paper." [D022 p. 17]: lost efficiency split into latency and contention before any conclusion, the residual traced to the busy controller [D022 pp. 6–9]; in the journal version a cheap model fitted on one run predicts the design space within 1–2% [D038 pp. 11–13] (co-signed).
  - Gurobi talks: phase shares by core count and threshold explain barrier's stalled speedup, and Amdahl's law with the root's share bounds MIP [T001 27:26–30:41, 38:40–39:39]; crossover measured as the 16-core bottleneck [T004 22:05–24:26]; the MIP cap traced to root share, node count, load balance and topology [T004 28:07–37:39]; a per-model cost model over 2,576 LPs with a break-even line before any head-to-head [T007 7:45–11:23]; machine ceilings from the kernel's class and measured saturation [T007 17:07–25:23]; the residual stated, 11x faster factorization giving 2.5–3x on barrier [T007 45:02–45:31].
  - 2014–2026: crossover's share of barrier time accounted before the work and initial basis selection named "the dominant cost in several models" [D045 pp. 4, 31] (a colleague's slides); crossover's cost split by cause and the reachable cause chosen [D052 p. 4]; a phase quality test on 1,065 MIPLIB models before design, LP reoptimization measured as the dominant root cost [D055 pp. 6–7, 10].
- **Stated.** [D009 p. 100]; the talks above; and on the turnover of bottlenecks, "a sizable part of the process which is basically just being exposed to new bottlenecks and tackling them" [T002 27:22–27:50].
- **Say–do update.** ✅ before building in the parallel work of 1989–1999 [D001 pp. 5–6; D002 pp. 3–4; D008 TR pp. 4, 20; D009 pp. 100–110; D012 TR p. 20; D022 pp. 6–9], in the talks [T001 27:26–30:41; T004 22:05–24:26; T007 7:45–11:23] and in MIPH26 [D055 pp. 6–7]. ⚠ After building, as attribution, in five texts: the LP bottleneck found by profiling, with no ceiling computed [D035 p. 5]; shares attributed by nested knock-outs once the code exists [D046 pp. 11–15; D047 p. 8] (co-signed); CC25 takes its scope from crossover's growing share, with no ceiling first [D051 pp. 2, 6–7]; HYB26 states the conditions for benefit after building [D053 p. 13]. MIPH26 measured where incumbents arise, not on how many models PDHG could speed up the root LPs, which decided the aggregate [D055 pp. 2, 15].
- **Variants.** An analytic ceiling against an ideal resource of the same size [D004 pp. 5, 12]; phase accounting projected forward: presolve nearly linear in nonzeros, so a shrinking share; crossover's growth often steeper than the interior-point iterations'; on one family the ordering grows faster than the factorization it is meant to cheapen [D054 p. 14], and growth ranks the algorithms opposite to their accuracy [D054 pp. 18–19]; the ordering's cost set against the downstream factorization and tied to how often one ordering is reused [D030 preprint pp. 12, 19; D032 preprint pp. 1, 6]; sizing a machine from workload demand [D011] (abstract); analytic operation and storage counts for a repeatedly called oracle [D050 pp. 21, 27] (co-invented).
- **Proposed text.**
  - Practice: add the 1989–1999 ceilings and the thesis principle [D008 TR pp. 4, 20; D009 pp. 100–110; D012 TR p. 20; D002 pp. 3–4; D022 pp. 6–9, 17] and the T007 times above.
  - Say–do: the ✅/⚠ split above, so a reader knows the ceiling-first form is his parallel-computing and talk practice and that his release and presolve studies attribute after building.
  - Step 2 addition: *Calibrate the cheap model on a few measured runs, say where it errs, then use it across the whole instance set and for per-instance choices* [D004 pp. 3–5; D009 pp. 85–88, 98–99, 113–114; D038 pp. 11–14; T007 7:45–11:23].
  - Variant: projected accounting by growth [D054 pp. 14, 18–19].
  - Keys and precision: §3.2 items 2–3; THESIS92 is now read [D009].

**The IJCAI89 and GLP25 corrections (08 §3.2 items 2–3, copied)**

2. **Method 3, practice (IJCAI89).** *Lock-time predictions of 7x or more*: the paper gives the ceiling as "7 or more" from the lock share, without its arithmetic, against measured 3.9, 1.6 and 6.5 [D001 p. 5]. Change: say *a ceiling from the lock share* rather than a prediction per program.
3. **Method 3 and Method 2, stated (GLP25 times).** The per-model cost model runs [T007 7:45–11:23] (4:48 is the list of barrier steps), and its numbers (about 100 barrier and about 10,000 PDHG iterations, 2,576 models) are legible in the captions; garbled are a runtime at 43:43 and an exponent at 35:41. The set-bias statement sits at [T007 11:23–12:22], not 10:03–12:00. Change the times and narrow the limitation *the 2025 numbers rest on garbled captions* to those two passages.

### Added in T3.6

- **Evidence condensed**. Stated → "It is our belief that the best way to understand parallel performance is to compare achieved performance with simple performance upper bounds" [D009 p. 100]. Practice → the phase-share and bus ceilings [D008 TR pp. 4, 20]; latency and contention split in a study that thanks him for help with its methodology [D022 pp. 6–9, 17]; the per-model cost model with its legible numbers [T007 7:45–11:23]; the phase quality test [D055 pp. 6–7, 10]. Say–do: the ✅/⚠ split of 08 §2 (ceiling first before building in 1989–99, the talks and MIPH26; attribution after building in five texts), with the counts.
- **Variant bullets**: attribution after building [D035 p. 5; D046 pp. 11–15; D053 p. 13]; MIPH26's missing count [D055 pp. 2, 15]; projected accounting by growth [D054 p. 14] (08 §2 Variants); ✗ the IJCAI89 and GLP25 corrections [D001 p. 5; T007 7:45–11:23] (08 §3.2 items 2–3).
- **Step 2** + the cheap calibrated model (08 §2 proposed text, §4 row 6) [D004 pp. 3–5; D038 pp. 11–14], PD2, PD3. **Step 4** + the machine ceiling from the kernel's benchmark class (08 §6 pool, *Method 3 practice*) [T007 17:07–25:23], EP8 (moved to Practice in the review fix).
- **Limitations**: *the 2025 numbers rest on garbled captions* narrowed (08 §3.2 item 3) and then left to the Honest Boundary's spoken-evidence line [T007 35:41, 43:43]; the say–do split added.
- **Not carried into SKILL.md** (kept above): [D012 TR p. 20], [D009 pp. 100–110, 116], [D002 pp. 3–4], [D001 pp. 5–6], [D038 pp. 11–13], [T001 27:26–30:41, 38:40–39:39], [T004 22:05–24:26, 28:07–37:39], [T007 17:07–25:23, 45:02–45:31], [D045 pp. 4, 31], [D052 p. 4], the statement [T002 27:22–27:50], the variants [D004 pp. 5, 12], [D030 preprint pp. 12, 19; D032 preprint pp. 1, 6], [D011], [D050 pp. 21, 27], and the [D009 pp. 85–88, 98–99, 113–114] calibration cases.
- **Earlier keys → cards**: SIM13 [39:28] = [T001 39:28]; PAR20 [22:22]–[24:26] = [T004 22:05–24:26]; GLP25 [4:48]–[11:23] = [T007 7:45–11:23]; MIPH26 pp. 7, 10 = [D055 pp. 7, 10]; IJCAI89 pp. 203, 205 = [D001 pp. 5, 7]; THESIS92 = [D009].

### Fixed after the T3.6 review (2026-12-05)

- **Practice**: the DSM study is *a co-signed study that thanks him for help with its methodology* [D022 pp. 6–9, 17], not one *whose methodology is credited to him*; the machine ceiling from a kernel's benchmark class and its measured saturation [T007 17:07–25:23] moved here from step 4, since a single-talk candidate (08 §6) is evidence for the method, not a step of it; the phase test keeps its numbers (models with at least 10 nodes; geometric-mean gap 262% after preprocessing, 20% after one cut pass, 1.8% after the root [D055 pp. 6–7]).
- **Step 3** + inside a MIP root, cost the cut-loop reoptimizations too, the root's dominant cost, not the first LP alone [D055 pp. 10–12].
- **Say–do**: the link breakdown stays here (34 cards: 22 evidence, 13 variant).
- **Variant bullet** moved here as a correction of wording only (verbatim): *✗ IJCAI89's "7 or more" is a lock-share ceiling, not a prediction per program [D001 p. 5]; the GLP25 cost model's numbers are legible [T007 7:45–11:23].*

### Before T3.6 (moved verbatim)

**Method 3: Bound the payoff before building: phase accounting, a ceiling, then the residual *(new; machine step deepened)***
**One line**: Before implementing, measure where the solver spends its time or finds its incumbents on the target set; compute the most a change to that phase could give; build for the phase that can pay; explain the predicted-measured gap by the machine resource.
**Evidence**:
- Stated: 20% of runtime at the root caps the parallel speedup at five (SIM13 [39:28]); on 16 cores crossover, not factorization, dominates barrier (PAR20 [22:22]–[24:26], captions); a per-model cost model over 2,576 LPs (factorization work times about 100 barrier iterations against matrix-vector products times about 10,000 PDHG iterations) leaves most models without benefit (GLP25 [4:48]–[11:23], garbled captions); LP reoptimization was almost always the costliest root step (MIPH26 p. 10).
- Practice: lock-time predictions of 7x or more met measured 3.9x, 1.6x and 6.5x on 14 processors, traced by idle-time measurement to grain-size variance (IJCAI89 pp. 203, 205); his thesis's performance model ruled out his own panel methods for large machines (THESIS92); a phase test on 1,065 MIPLIB models (geometric-mean gap 1.8% after the root for models with at least 10 nodes) set the scope to the root cut loop (MIPH26 p. 7).
- Say–do consistency: ✅.
**Steps**:
1. Instrument the solver by phase on the target set (presolve, root LP, cut loop, root heuristics, tree; for LP: ordering, factorization, iterations, crossover), per model and bracket.
2. Compute the ceiling: making a phase free gives at most 1/(1 − share); a sequential share caps a parallel speedup.
3. For an engine swap, count the models a per-model cost model puts on each side; for heuristics, measure solution quality after each phase. Below the needed gain, stop or rescope.
4. Build for the phase singled out; explain the residual by data movement, bandwidth, contention or idle time before touching the algorithm; when the phase stops dominating, the next one is the next project.
**Applies to stage**: problem choice; design; debugging.
**Different from standard practice**: the ceiling comes before the code, and the residual is chased to the machine.
**Limitations**: needs phase instrumentation (open solvers print phase statistics); cost models assume iteration counts; the 2025 numbers rest on garbled captions.

<a id="method-4"></a>

## Method 4: Stay inside the general framework

**2026-12-12 evidence.** X001 credits cheap restricted MIPs, an LNS talk by Shaw and diversification as influences. The account separates LP cost and misguidance and reports that broader diversification within RINS did not work out [X001 p. 3]. EP18’s replay and ablations are new developer tests. The earlier RINS companion supplies the fixing mechanism [D037 pp. 5–6].


### Full-text evidence (08 §2, copied)

| Method | Cards (E / V / C) | Studies | Full or partial cards | E by period | Say–do after the full texts |
|---|---|---|---|---|---|
| M4 Stay inside the general framework | 19 (12 / 7 / 0) | 18 | 16 | 0 / 0 / 4 / 6 / 2 | ✅ 2003–2026; a kernel-reuse form in 1991–92; hybrids with the incumbent since 1993 (§5 C) |

**Method 4 · Stay inside the general framework**

- **Strongest practice.**
  - RINS in its CPAIOR 2003 companion (co-signed): fix the integer variables on which the incumbent and the node relaxation agree and solve the rest as a sub-MIP under a node limit of 1,000, called every 100 nodes and less often for diversity [D037 pp. 5–7]; the paper reads it as integrating local search within MIP to give an improved generic solver [D037 p. 14]; "The added expense of solving the sub-MIP does not pay off when solutions are easy to find." [D037 p. 9].
  - Polishing, the full patent (sole inventor): mutation fixes a random fraction f of the integer variables at a pool solution's values and solves the sub-MIP under a node limit, f starting at 50% and moving with each outcome; combination fixes the variables on which two parents agree; a fixed-size pool with an optional distance admission rule; called about every 100 nodes, mutation first so one incumbent suffices [D058 pp. 10–12]; "If too few are fixed, the space of possible alternatives may be too large, and the tree search may not be significantly easier than the search on the original MIP model." [D058 p. 10]; domain independence is an object of the invention [D058 p. 9].
  - The conflict refiner (co-inventor): presolve, bound strengthening, the LP-relaxation IIS finder and complete branch-and-cut as QuickXplain's consistency oracle [D059 pp. 10–12]; "Only a complete MIP tree exploration results in a provably minimal conflict." [D059 p. 12].
  - Presolve calls the MIP solver on disconnected and biconnected components [D047 pp. 54–56] (co-signed).
  - 2025–26: PDHG under nearly all of Gurobi's heuristics, with sub-MIPs kept on the default LP because their models are much smaller [D055 pp. 1–2, 13]; the new linear solver placed inside barrier with a hand-over to the direct solver, and PDHG entering as one more concurrent option whose output feeds crossover [T007 28:07–30:25, 40:36–41:03, 51:28–52:27].
- **Stated.** "If the problem changes, that procedure may no longer be effective." and "if you've described your problem in a way that we understand, and we make improvements to our product, then your model gets better." [T006 34:01–36:34]; "A MIP model typically conveys little information about the underlying problem structure." [D040] (abstract, co-signed); Bixby: "you could fairly point to this [RINS] idea that ed played a major role in" [T005 37:11] (observed).
- **Say–do update.** ✅ 2003–2026.
- **Variants.** Kernel reuse in 1991–92: one set of shared primitives under three factorization approaches [D005 pp. 12, 15, 25, 31; D009 pp. 28–29, 34, 59] and new blocked primitives under the existing task-pool framework [D007 p. 5]; structure-specific priorities inside a general interior-point code [D028 pp. 1, 11] (draft, co-signed); customer-side engineering around the solver with domain hints, consistent with step 4 [D057 pp. 27–36; D049] (co-invented); a constraint-generation oracle inside one branch-and-bound pass [D050 pp. 14–16, 24–25] (co-invented); activity bounds framed as optimisation over relaxations but kept on the cheap rungs by cost [D046 pp. 8–9].
- **Proposed text.**
  - Practice: add RINS's application protocol [D037 pp. 5–7, 9, 14], polishing's mechanics [D058 pp. 10–12], the conflict refiner [D059 pp. 10–12], presolve's component sub-MIPs [D047 pp. 54–56] and the barrier hand-over [T007 28:07–30:25].
  - Step 2 widened: §5 C.
  - Limitations: the incumbent precondition, now listed as others' critique, is stated by him in 2006 [D058 p. 7], and mutation runs first so one incumbent suffices [D058 p. 12].
  - Anatomy of RINS and polishing: §3.2 items 5–7.

**New heuristic folded into step 2 (08 §5 C, copied)**

**C. Method 4 step 2 widened · Hybrid with the incumbent at a measured cut-off**

- **One line**: when the new method and the incumbent each win in a different regime, split the work at a measured cut-off and keep the incumbent where it is strongest, instead of replacing it.
- **Cards**: nested dissection on the top levels and minimum degree below n/32 and on the separators [D029 p. 5; D030 preprint pp. 8–9], better than either alone on 21 and 24 of 25 matrices at essentially no extra runtime [D030 preprint pp. 15, 17]; AMF on the separators of a vertex-separator ordering for LP [D032 preprint pp. 3, 5]; the block method above domains that the efficient sequential column code factors [D012 TR pp. 19–20]; multifrontal on the subtrees whose stack fits in memory [D033] (abstract); PDHG for the rough work and interior point for the finish [D053 pp. 3–4, 8]; PDHG at the root while sub-MIPs keep the default LP [D055 p. 13]; the iterative solver inside barrier with a hand-over to the direct solver [T007 28:07–30:25].
- **Checks**: §4 row 3.
- **Steps**: (1) find the regimes where each method wins (tree level, accuracy band, model size); (2) put the cut-off in one parameter; (3) measure the hybrid against both pure methods; (4) keep the hand-over path to the incumbent.

**Corrections (08 §3.2 items 5 and 7, copied)**

5. **Method 4, limitation (Ghosh on RINS's comparison).** The CPAIOR companion says the authors re-implemented local branching and found their version consistently better than the original [D037 p. 6], i.e. the rival was strengthened. Change: add this beside Ghosh's account (05 §1.1), which stays an outside view.
7. **Method 4, limitation (incumbent needed).** Listed as others' critique; he states it himself in the patent [D058 p. 7].

### Added in T3.6

- **Evidence condensed**. Stated → "If the problem changes, that procedure may no longer be effective." [T006 34:47] with the passive-improvement argument [T006 35:53–36:34] (his own voice, replacing the co-signed RINS05 abstract and the PAT06 background as the stated line; both stay in the Before block). Practice → RINS's protocol [D037 pp. 5–7]; polishing's mechanics [D058 pp. 10–12]; the conflict refiner [D059 pp. 10–12]; PDHG under the heuristics, its disabled features priced [D055 pp. 1–2, 12–14]; the barrier hand-over [T007 28:07–30:25].
- **Variant bullets**: ✗ the incumbent precondition stated by him [D058 pp. 7, 12] (08 §3.2 item 7); the kernel-reuse form [D005 pp. 12, 15, 25]; customer-side engineering [D057 pp. 27–36]; structure-specific priorities [D028 pp. 1, 11].
- **Steps**: step 1 + the adaptive sub-MIP size [D058 pp. 10–11], DM4; step 2 widened by 08 §5 C [D030 preprint pp. 8–9, 15; D053 pp. 3–4, 8], DM8.
- **Different from standard practice**: + *or beside the incumbent at a measured cut-off* (08 §5 C).
- **Limitations**: + *as his patent says too [D058 p. 7]*; + *and does not pay when solutions are easy [D037 p. 9]*; *RINS and polishing full texts unread* → the evaluations of RINS05 and POL07 unread [D040; D042] (08 §3.2 items 6, 8).
- **Not carried into SKILL.md** (kept above): [D037 pp. 9, 14] beyond Limitations, [D058 p. 9], [D047 pp. 54–56], [T007 40:36–41:03, 51:28–52:27], the statements [D040] and [T005 37:11] (the latter in How to Use and the RINS anatomy), the variants [D009 pp. 28–29, 34, 59], [D007 p. 5], [D049], [D050 pp. 14–16, 24–25], [D046 pp. 8–9].
- **Earlier keys → cards**: RINS05 abstract = [D040]; PAT06 abstract and background = [D058 pp. 1, 7–9]; MIPH26 pp. 1, 9, 13–15 = [D055 pp. 1, 9, 13–15]; ACH23 is Achterberg's interview, not a card.

### Fixed after the T3.6 review (2026-12-05)

- **Practice** + NoRel, for models whose root relaxation is too hard (a rough solution, then small sub-MIPs), his idea and first implementation by Achterberg's account (ACH23 [59:00]–[59:56], observed, captions; restored from the Before block, which gives [58:46]–[59:42]).
- **Step 1**: the clause *steer the sub-MIP's size by its outcome [D058 pp. 10–11]* left the step: it is a single-work pool candidate (08 §6, *adaptive sub-MIP difficulty*), placed by 08 under Practice, where polishing's adaptive share stands [D058 pp. 10–12]; Workflow B step 1 keeps it as an example.
- **Step 2**: the hybrid clause reworded as a hand-over inside one solve, so it no longer contradicts the One line; + PDHG in a MIP root loses degenerate moves, Gomory cuts and parallel root threads [D055 p. 12], and every root step is sorted into less effective, slower or impossible and quantified [D055 pp. 10–13] (DM13, PD12, EP10).
- **Different from standard practice**: *or beside the incumbent at a measured cut-off* removed: that cluster's exclusivity holds only in part (08 §4 row 3: hybrids are common in numerical software).
- **Say–do**: the link breakdown stays here (19 cards: 12 evidence, 7 variant).
- **Variant bullets** moved here as history that changes no step (verbatim): *⚠ 1991–92 form: shared primitives under three factorization approaches [D005 pp. 12, 15, 25].* and *⚠ Structure-specific priorities inside a general interior-point code (a draft) [D028 pp. 1, 11].*

### Before T3.6 (moved verbatim)

**Method 4: Stay inside the general framework: the solver as its own subroutine, the new engine under every component *(deepened)***
**One line**: Build new search operators as MIP solves on what the formulation carries; put a new engine under the existing components instead of building a stand-alone method beside them.
**Evidence**:
- Stated: neighbourhoods are usually tailored to structure a MIP model barely carries, hence neighbourhoods from relaxation and incumbent (RINS05 abstract, co-authored); domain-dependent fixing does not carry over to general MIP, and bit-string genetic algorithms lose linear feasibility (PAT06 background); RINS is the most effective of Gurobi 13.0's 52 heuristics, and techniques in tandem make a robust whole (MIPH26 pp. 1, 9).
- Practice: RINS and guided dives (in CPLEX 9 per a co-author's summary, DOI 10.1007/s10288-004-0042-x); polishing mutates by fixing part of the integers at a seed solution and recombines by fixing what parents agree on, each a sub-MIP (PAT06 abstract); NoRel, his idea and first implementation by Achterberg's account (ACH23 [58:46]–[59:42], captions); PDHG put under nearly all of Gurobi's heuristics, three features disabled with each loss measured, a monolith judged likely to miss many incumbents (MIPH26 pp. 1, 13–15).
- Say–do consistency: ✅.
**Steps**:
1. Ask whether the operator can be a MIP solve: fix what two sources agree on (incumbent and relaxation; two parents; a rough solution) and solve the rest recursively, using only what the matrix carries.
2. Put a new engine under the existing components (sub-MIP heuristics, root loop); list the features it disables and measure each loss (H9).
3. Count incumbents by the component that found them; check every new-engine solution with the solver's own feasibility checks (Method 5).
4. If it needs structure the matrix does not carry, it is an option or customer-side engineering, not a default.
**Applies to stage**: idea; design.
**Different from standard practice**: operators are sub-MIPs, and a new engine goes under every component.
**Limitations** (no reply by him found, [05 §1.1](05-peer-critique.md)): improvement heuristics need an incumbent (feasibility pump, DOI 10.1007/s10107-004-0570-3); the fixed share must give an easy sub-MIP (Undercover, DOI 10.1007/s10107-013-0635-2); RINS can use up the root's budget (DOI 10.1016/j.cor.2014.11.018); DINS was claimed to beat it under its own protocol (DOI 10.1007/978-3-540-72792-7_24); proximity search argues for searching around an integer solution instead (DOI 10.1007/s10732-014-9266-x). RINS and polishing full texts unread.

<a id="method-5"></a>

## Method 5: Accuracy is part of the result

### Full-text evidence (08 §2, copied)

| Method | Cards (E / V / C) | Studies | Full or partial cards | E by period | Say–do after the full texts |
|---|---|---|---|---|---|
| M5 Accuracy is part of the result | 14 (9 / 6 / 0) | 13 | 14 | 0 / 0 / 0 / 4 / 5 | ✅ 2013–2026; before that, equal tolerances, exclusion or equal-cost comparisons instead of measured violations |

**Method 5 · Accuracy is part of the result**

- **Strongest practice.**
  - 2013: barrier timed with crossover, because interior solutions are not actionable and the deliverable is a basic solution [T001 30:48–31:51; H001 p. 18]; "It's simplex versus Barrier with some simplex." [T001 30:36].
  - 2014 (a colleague's slides): the numerical quality of crossover's initial basis reported beside speed, overall and on the subset with condition number above 1e8 [D045 pp. 24–25, 31].
  - 2016 (co-signed): component sub-MIPs in presolve run without presolve, because a presolved optimal solution can violate the tolerances once mapped back to the master problem [D047 p. 54]; the aggregator named a main source of numerical trouble [D047 p. 25].
  - 2025: the residual chain on one model (a 1e-4 relative PDHG point, then absolute, after unscaling, after undoing presolve, above 10 on the original model) [T007 34:05–35:57]; a constructed model with a million pairwise rows beside one capacity row, then real violations of 22% and 4% on public models [T007 38:03–40:18]; three PDHG tolerances each timed with its crossover cost [T007 41:31, 43:30–48:47].
  - 2025–26: equal accuracy by construction, every method ending at a basic optimal solution [D051 pp. 1–3]; one maximum-violation metric on the original model, cross-checked with others [D053 pp. 6–7]; the question of how much accuracy is enough left to the consumers of solutions [D054 p. 18]; the pairwise-exclusion hazard, strict checks on heuristic solutions, the 2-norm tolerance that hides new cut violations and a degraded-baseline control [D055 pp. 3, 13–14].
- **Stated.** "as a solver vendor my answer is it's not up to me so really it's up to the user what uh what what tolerances are acceptable" [T007 37:20], with his gut view that users need tighter tolerances [T007 40:18–40:36].
- **Say–do update.** ✅ for 2013–2026. Before 2013 accuracy enters as barrier timed to a basic solution [D035 p. 10], as the exclusion of models whose optima disagree [D046 p. 11; D047 p. 5], or as an equal-cost comparison [D009 pp. 127, 140].
- **Variants.** The accuracy of the yardstick rather than of the output: approximate references calibrated against exact values, and authors asked to publish the reference values they use [D025 pp. 3–4, 6] (co-signed); what the result certifies as part of the output (proved against possible conflict members) [D059 pp. 12, 16].
- **Proposed text.**
  - Practice: add D047 p. 54 as the earliest written instance of judging accuracy on the original model (2016, co-signed, a decade before HYB26), T007's residual chain and constructed instance, and T001's deliverable argument.
  - New step 5 (design side): §5 A.
  - Limitations: before 2013 accuracy enters by tolerance, exclusion or equal cost, not by measured violations.

**New step 5 (08 §5 A, copied)**

**A. Method 5 step 5 (design side) · Set each phase's stopping point by what the next phase needs**

- **One line**: inside a solver the consumer of a phase's output is the next phase; tune the upstream tolerance by the downstream total, per consumer, and stop on the quantity the consumer uses.
- **Cards**: the Gurobi 13 PDHG default (1e-6) chosen to balance PDHG time against crossover time [D051 p. 5], with the ladder of crossover starts trimmed by where the winners started [D051 pp. 7–8]; crossover works best from 1e-6 and the interior-point warm start from 1e-4 [D053 p. 8]; a 1e-4 2-norm criterion absorbs the violation of new cuts and ends the cut loop early, so 1e-6 is kept [D055 p. 13]; an auxiliary PDHG solve stopped once the primal residual is back to tolerance, because crossover needs only the primal point [D052 p. 6]; tighten barrier before crossover, cheap under quadratic convergence [D054 pp. 5, 11]; three PDHG tolerances timed with crossover per model, the best differing by model [T007 41:31, 43:30–48:47]; with crossover in the loop the user effectively chooses what tolerance crossover will accept [T007 50:32–51:15]; time the path to the deliverable, not the algorithm's natural stopping point [T001 30:48–31:51]; analogue in 1998: an ordering judged by how many factorizations reuse it [D030 preprint p. 19; D032 preprint p. 6].
- **Checks**: §4 row 4.
- **Steps**: (1) name the consumer of the phase's output (crossover, a warm start, the cut loop, the next factorization); (2) sweep the upstream tolerance and record the total including the consumer, per model; (3) set the default per consumer, and where the best point differs by model, race the candidates (Method 6) rather than guess; (4) stop the upstream phase on the quantity the consumer uses.

**Correction (08 §3.2 item 15, copied)**

15. **Method 5, evidence.** The earliest written instance of accuracy on the original model is 2016, co-signed [D047 p. 54].

### Added in T3.6

- **Evidence condensed**. Stated → PDHG comparisons typically not like for like [D051 p. 1] (the earlier CC25 p. 1 line, now on its card). Practice → barrier timed with crossover [T001 30:48–31:51]; component sub-MIPs without presolve [D047 p. 54]; the residual chain, the constructed instance and the real violations [T007 34:05–40:18]; one metric cross-checked [D053 pp. 6–7]; the pairwise hazard, strict checks and the degraded baseline [D055 pp. 3, 13–14].
- **Variant bullets**: accuracy before 2013 by tolerance, exclusion or equal cost [D035 p. 10; D047 p. 5; D009 p. 140]; the yardstick's accuracy [D025 pp. 3–4, 6]; what a result certifies [D059 pp. 12, 16]; ✗ 2016 as the earliest written instance [D047 p. 54] (08 §3.2 item 15).
- **Steps**: EP9 and EP10 on steps 2–3; **new step 5** from 08 §5 A with [D051 p. 5; D053 p. 8; D055 p. 13] and DM9.
- **Applies to stage** + *design (step 5)*; **Different from standard practice** + *an upstream tolerance is tuned by its consumer*.
- **Limitations**: *his statements pull two ways on how much accuracy users need* → *how much accuracy users need stays open (Inner Tensions)*; the before-2013 limitation moved into the variant bullet.
- **Not carried into SKILL.md** (kept above): [H001 p. 18], [D045 pp. 24–25, 31], [D047 p. 25], [T007 37:20, 38:03–40:18, 41:31, 43:30–48:47], [D051 pp. 1–3], [D054 p. 18], the §5 A cards [D051 pp. 7–8], [D052 p. 6], [D054 pp. 5, 11], [T007 50:32–51:15], [D030 preprint p. 19; D032 preprint p. 6].
- **Earlier keys → cards**: CC25 p. 1 = [D051 p. 1]; HYB26 pp. 3, 6–7, 9 = [D053 pp. 3, 6–7, 9]; EAR26 p. 18 = [D054 p. 18]; MIPH26 pp. 3, 13–14 = [D055 pp. 3, 13–14].

### Fixed after the T3.6 review (2026-12-05)

- **Practice**: the degraded-baseline figures keep their sample, *over 68 models* [D055 p. 14].
- **Say–do**: the link breakdown stays here (14 cards: 9 evidence, 6 variant); step 5 is marked a heuristic-level addition whose exclusivity holds only in part (08 §4 row 4: tuning a barrier tolerance before crossover is common).
- **Different from standard practice**: *and an upstream tolerance is tuned by its consumer* removed for the same reason; step 5 keeps the practice.
- **Variant bullets** moved here (verbatim): *⚠ Before 2013 accuracy enters by tolerance, exclusion or equal cost, not by measured violations [D035 p. 10; D047 p. 5; D009 p. 140].* and *✗ Accuracy judged on the original model is in print from 2016, co-signed [D047 p. 54], a decade before HYB26.* (the 2016 instance stays in Practice).

### Before T3.6 (moved verbatim)

**Method 5: Accuracy is part of the result *(new)***
**One line**: No speed comparison without equal accuracy: measure violations on the user's original model after postsolve, check with a second metric, and inside a MIP solver isolate accuracy effects with a degraded baseline.
**Evidence**:
- Stated: PDHG comparisons are usually not like for like, its errors being orders of magnitude larger (CC25 p. 1); accuracy can degrade when a solution is mapped back to the user's model (HYB26 p. 3); more accuracy is not necessarily better (HYB26 p. 9); the consumers of solutions will settle how much is enough (EAR26 p. 18); a PDHG point within tolerance can violate a pairwise exclusion x1 + x2 ≤ 1 (MIPH26 p. 3).
- Practice: one maximum-violation metric (primal, dual, gap) on the original model, matched to what users read, rerun with other metrics with qualitatively similar results (HYB26 pp. 6–7); a degraded-baseline control: mean gap 0.8% baseline, 3.3% degraded baseline, 4.9% PDHG over 68 models (MIPH26 p. 14); heuristic solutions checked strictly (MIPH26 p. 13).
- Say–do consistency: ✅.
**Steps**:
1. Before timing anything, set tolerances so both sides deliver comparable accuracy.
2. Undo presolve and scaling; measure the largest single violation and the agreeing objective digits on the user's model; rerun with another metric.
3. Inside a MIP solver, run the default engine degraded to the new engine's accuracy; credit the engine only with what remains.
4. Count heuristic solutions the feasibility check rejects; report the time-accuracy trade and leave the choice to the solution's consumer.
**Applies to stage**: experiment design; judging results.
**Different from standard practice**: accuracy is measured on the original model, not read off the stopping tolerance.
**Limitations**: evidence mostly LP and PDHG (2013–2026), to be translated to LP re-solves in the tree and heuristic acceptance; his statements pull two ways on how much accuracy users need (Inner Tensions).

<a id="method-6"></a>

## Method 6: Defaults that measure themselves and step aside

### Full-text evidence (08 §2, copied)

| Method | Cards (E / V / C) | Studies | Full or partial cards | E by period | Say–do after the full texts |
|---|---|---|---|---|---|
| M6 Defaults that measure themselves and step aside | 19 (8 / 11 / 0) | 19 | 19 | 0 / 1 / 1 / 4 / 2 | ✅; one rule in five era forms (structure or model, trial window, adaptation, work budget, race) |

**Method 6 · Defaults that measure themselves and step aside**

- **Strongest practice.**
  - 2000 (co-signed): the barrage of cooperating defaults with automatic switch-off [D035 pp. 3, 12–13]; node presolve's 100-node trial window and periodic re-check; five dive heuristics raced at the root, the most successful kept for the tree [D035 pp. 13–16]; the LP changes held to the same rule of not getting in the way where they do not help [D035 pp. 6–7]. Precision: a concrete switch-off rule is described only for node presolve [D035 p. 15] and the root race only for the heuristics; the six cut families have their own defaults [D035 p. 16].
  - 2014–16 (co-signed): "Thus, we use a work limit to terminate the algorithm prematurely if it turns out to be too expensive for a given problem instance." [D046 p. 7]; full-LP redundancy checks and OBBT only where they seem to pay, reductions that do not pay library-wide left off [D046 pp. 4, 9, 12]; probing work counted in touched non-zeros with a success-scaled limit, local probing gated by its own work share and success rate [D047 pp. 49, 66]; most single techniques worth at most 6% (the card's tally of the single-technique tables) [D047].
  - Talks and 2026: the concurrent LP default notices which algorithm suits a model [T004 17:24–17:41]; Gurobi 12's iterative barrier solver triggered per model, with hidden options to force it [T007 29:12–29:42] (team); Gurobi 13's heuristics chosen per cut pass by problem traits and past success, steps capped by stopping them early [D055 pp. 9–10]; a release holds 20–30 ideas worth 1–2% each [T002 26:51–27:50].
- **Say–do update.** ✅, the form changing by era:
  - 1990–92: per-instance settings computed before the run from structure or a validated model (the split rule from elimination-tree height; the cache-blocking factor per matrix size; amalgamation by model cost; panel size from the bounds) [D003 TR pp. 10–11; D004 p. 6; D009 pp. 98–99, 112–114]: "Choosing a fixed block size to optimize the average case penalizes those cases for which a good blocking factor exists." [D004 p. 6].
  - 1998–2000: an optional step made cheap enough to stay on [D030 preprint pp. 4, 12–13]; trial windows during the solve [D035 pp. 13–16].
  - 2006: a parameter that adapts with each sub-solve and persists across calls [D058 pp. 10–11].
  - 2014–16: work and success budgets inside each technique [D046 pp. 7, 10; D047 pp. 49, 66].
  - 2013–2025: races where the winner cannot be predicted [H001 p. 24; T004 17:24–17:41; D051 pp. 4–5; T007 51:59–52:27].
- **Variants.** A component kept on at no measured gain (Chvátal–Gomory strengthening at ×1.00) [D047 p. 14]; RINS at a fixed frequency without a per-model switch-off, its loss on easy instances printed [D037 pp. 7, 9]; a fixed escalation per call instead of a self-measuring default [D059 p. 12]; whole-solve races that share results because no single algorithm wins consistently [D057 pp. 25–26] (co-invented); adaptive call rules listed as options with no default [D050 p. 25] (co-invented); a race replacing the trial window [D051 pp. 4–5, 8].
- **Proposed text.**
  - Practice: the era line above, so the method reads as one rule in five forms.
  - Step 1 rationale (robust defaults): judge a default by its worst case and spread, not only its mean, and prefer costs bounded by construction: "A less ambitious goal for a general-purpose factorization method is that it provide robust levels of performance, near the best performance of all other methods in almost all cases." [D005 p. 48]; the spread reported beside the mean and a block preferred for its much lower deviation [D004 pp. 5–7]; a robust fixed default first, then a cheap per-instance rule that reached at least 95% of the best [D009 pp. 112–114]; compression kept on at under 3% of ordering time when useless [D030 preprint pp. 12–13].
  - Step 4 note: in the thesis a 5–20% gain from a more complex scheme was judged not worth its complexity [D009 p. 111], while a product release is built from 20–30 ideas of 1–2% [T002 26:51–27:50]; the threshold belongs to the setting (a research code against a shipped default).
  - Limitations: add the precision on cuts [D035 p. 16].

**Correction (08 §3.2 item 14, copied)**

14. **Method 6, practice.** Add that a switch-off rule is written in the CPLEX 6.5 paper only for node presolve [D035 p. 15] and a root race only for the heuristics [D035 p. 16].

### Added in T3.6

- **Evidence condensed**. Stated (co-signed) → the barrage [D035 pp. 3, 12–13] and the tuning caveat [D035 p. 3] (both in the earlier text as GAP00). Practice → the trial window and the root race [D035 pp. 13–16], with Bixby's attribution (OPT101 p. 4) kept; work and success budgets [D047 pp. 49, 66]; the robust default plus a per-instance rule [D009 pp. 112–114]; heuristics chosen per cut pass [D055 pp. 9–10]. Say–do: the five era forms of 08 §2, with the counts.
- **Variant bullets**: in the CPLEX 6.5 paper a switch-off rule only for node presolve [D035 p. 15], the root race for the heuristics [D035 p. 16] (08 §3.2 item 14; corrected 2026-12-21); races where the winner cannot be predicted [D051 pp. 4–5; T004 17:24–17:41]; components on at no measured gain and RINS at a fixed frequency [D047 p. 14; D037 pp. 7, 9]; the self-adapting parameter [D058 pp. 10–11].
- **Steps**: step 1 + work in touched non-zeros [D047 p. 49] and the robust-default rationale (08 §2 proposed text, §4 row 7) [D005 p. 48; D030 preprint pp. 12–13], DM1, DM2; step 2 DM3; step 4 + the setting-dependent threshold [D009 p. 111] (08 §2 proposed text).
- **Limitations**: the precision on cuts moved into the variant bullet.
- **Not carried into SKILL.md** (kept above): [D035 pp. 6–7], [D046 pp. 4, 7, 9, 10, 12], [D047 pp. 53, 62, 64], the single-technique tally [D047], [T004 17:24–17:41, 42:55–43:39] beyond the bullet, [T007 29:12–29:42, 51:59–52:27], [T002 26:51–27:50] (in taste mark 3), the era cards [D003 TR pp. 10–11; D004 p. 6; D009 pp. 98–99], [D030 preprint p. 4], [H001 p. 24], [D057 pp. 25–26], [D059 p. 12], [D050 p. 25], and the D004 quote on fixed block sizes.
- **Earlier keys → cards**: GAP00 pp. 3, 12–16 = [D035 pp. 3, 12–16] (file = printed); OPX19 [27:06] = [T002 26:51–27:50].

### Fixed after the T3.6 review (2026-12-05)

- **Different from standard practice** corrected: *each component carries its own per-model switch-off instead of a global parameter* → *techniques that can lose carry their own per-model switch-off instead of a global parameter*: in CPLEX 6.5 much of the work went into turning off what does not help [D035 pp. 12–13], but a switch-off rule is written only for node presolve [D035 p. 15], while the heuristics are raced at the root and the six cut families keep their own defaults [D035 p. 16] (08 §3.2 item 14; corrected 2026-12-21). See [Corrections](#corrections).
- **Say–do**: the link breakdown stays here (19 cards: 8 evidence, 11 variant).

### Before T3.6 (moved verbatim)

**Method 6: Defaults that measure themselves and step aside *(deepened; the prior's "over per-model tuning" overturned)***
**One line**: Ship many cheap cooperating techniques by default; give each a per-model trial window during the solve and drop it where it does not pay; run competing variants at the root and keep the winner for the tree.
**Evidence**:
- Stated (co-authored): progress came from a "barrage" of cooperating default techniques, each helping where it applies and costing little elsewhere, with much effort spent on detecting automatically that one is not helping (GAP00 pp. 3, 12–13); some instances will always need tuning or reformulation (p. 3). A release holds 20–30 ideas worth 1–2% each (OPX19 [27:06], captions).
- Practice: in CPLEX 6.5, node presolve (Bixby credits node presolve, probing and bound strengthening to him, OPT101 p. 4) strengthens bounds incrementally without matrix changes, runs on the first 100 nodes, is kept or dropped by its effect and re-checked every 100 nodes; node heuristics are dives of at most five LP solves, all tried at the root and the most successful then run periodically (GAP00 pp. 13–16).
- Say–do consistency: ✅ co-authored design; his share rests on Bixby's attribution.
**Steps**:
1. Implement each technique in its cheapest helpful form: incremental, bounds before matrix changes, a cap on LP solves per call.
2. Give it a trial window inside each solve (e.g. the first 100 nodes); keep or drop it by its measured effect on this model; re-check periodically.
3. Where variants compete, run all at the root and keep the most successful for the tree.
4. Expect 1–2% per idea on the broad set; ship many, track each change's percentage, judge each across the whole library, and leave tuning for the models defaults cannot serve.
**Applies to stage**: design; shipping defaults.
**Different from standard practice**: each component carries its own per-model switch-off instead of a global parameter.
**Limitations**: designed for single-thread solvers of 1998–2000, so trial-window decisions must now be deterministic (H1); early nodes can mislead; closed, co-authored code.

<a id="workflows"></a>

## Stage workflows

### Added in T3.6

The five workflows, their inputs, checkpoints and outputs are unchanged in substance; their steps now name concrete techniques with the cards behind them (08 §7, the [technique catalog](../technique-catalog.md)). No sixth workflow: 08 supports none beyond these.
- **A, step 2**: the per-model cost model with a break-even line [T007 7:45–11:23]; quality after each phase by node bracket [D055 pp. 6–7]; the kernel's benchmark class and saturation point (EP8; [T007 17:07–25:23]). **Step 3**: list the conditions under which the verdict formed (H7 widened, 08 §5 E; the Gomory case [D035 pp. 17–18]); the hybrid at a measured cut-off as a third entry point (08 §5 C).
- **B, step 1**: the sub-MIP size steered by each outcome [D058 pp. 10–11] (DM4). **Step 2**: work limits in touched non-zeros, success-scaled [D047 p. 49]. **Step 3**: count each engine's cores (08 §5 H); collect in parallel, apply in one sequential pass [D047 p. 52]; phase tolerances by their consumer (08 §5 A); the complexity priced (08 §5 F). **Output** + *phase tolerances*.
- **C, step 1**: the frozen set [D029 p. 6]; pipeline inputs [D032 preprint pp. 3–4]. **Step 2**: rivals at their best case (08 §5 B). **Step 3**: the residual traced through unscaling and undone presolve [T007 34:05–35:57]; the degraded baseline [D055 p. 14]. **Step 4**: brackets by the slower run, ±10% counts, shift 1 [D046 pp. 10–12].
- **D, step 2**: node ratios beside time ratios [D046 pp. 12–13]; a surprising small-set win rerun [D047 p. 40]. **Checkpoint**: anecdotes counted alike [D053 p. 12]; the source keys MIPH26 p. 15 and HYB26 pp. 9, 12 → [D055 p. 15] and [D053 pp. 9, 12].
- **E, step 1**: measured, expected and believed kept apart (H6 widened, 08 §5 D). **Step 2**: numbered observations with gain and cost [D029 pp. 6–7; D030 preprint p. 18]; pre-readers by name [D051 p. 10]; 04 E18 kept.
- Left here: contention before blaming the algorithm [D051 pp. 6–7] in D step 2 (it stays in H5); the cards of 08 §7 not named above.

### Fixed after the T3.6 review (2026-12-05)

- **A, step 3**: the third entry point reads *a hand-over to the incumbent inside one solve at a measured cut-off* (Method 4 step 2).
- **B, step 2** + node reductions only where rounding can occur (DM18; [D035 p. 14]). **Step 3**: the race is deterministic (DM7) or, like the LP default once determinism was priced, mildly non-deterministic [T004 3:54–4:52, 18:57–19:43]; + DM10 (a ladder of launches for a switch-over point) and DM13, PD12 (a first-order LP in the root). **Output** + *with its determinism and price*.
- **C, step 1** + roots of a few hundred seconds over many easy LPs lie outside PDHG's sweet spot [D055 p. 15]; **step 3** + EP10; **step 4** + the time limit (1 h [D051 p. 6]; 10,000 s, and 50,000 s for some PDHG runs [D055 p. 6]) and the variability check: a surprising small-set win rerun [D047 p. 40]; a seed protocol is the team's (five seeds for 0.5% effects, by Achterberg's account [T005 19:05–20:04], observed) and is labelled not Rothberg-style, since his own papers report single runs [D051 p. 6]. **Output** + *time limit*, *variability*.
- **D, step 2** + EP13; **step 3** + EP14; **checkpoint**: a per-model switch-off for a cut family is the skill's extension, labelled *inferred* [D035 p. 16].

### Before T3.6 (moved verbatim)

**Stage Workflows**

**Workflow A: Problem choice and scoping**
**Input**: the idea; phase profiles on the target models; the largest models that now struggle.
**Steps**:
1. Name the bottleneck the last release exposed on the biggest real models (H4).
2. Profile by phase and compute the ceiling: a per-model cost model for an engine swap, quality after each phase for heuristics (M3).
3. Find the verdict that held the idea back and its context (H7); choose the entry point: a sub-MIP operator or the engine under every component (M4).
**🔴 Checkpoint**: stop or rescope if the ceiling cannot reach the gain the user needs (none given: report the ceiling; the next two tests decide), if almost no model lands on the winning side, or if a default needs structure the matrix lacks.
**Output**: a scope note: phase shares, ceiling, predicted winners, entry point, alternatives dropped.

**Workflow B: Design**
**Input**: the scope note; source access to the solver.
**Steps**:
1. Build a domain-independent operator from existing components (M4).
2. Make it cheap where it cannot help; add a per-model trial window; race competing variants at the root (M6).
3. Do one-time work at the root (H2); spend spare cores on a deterministic race and measure what determinism costs (H1); make the better variant cheap, and price it (H7, H8).
**🔴 Checkpoint**: no per-model switch-off rule, no default; if determinism costs more than the gain, rethink the parallel plan.
**Output**: a design note: switch-off rule, trial window, parallel plan, expected cost.

**Workflow C: Experiment design**
**Input**: the implementation, candidate sets, hardware.
**Steps**:
1. Write the question; choose the set; write its rule and bias before the runs (M2).
2. Baselines: the user's default with its concurrency plus the family baseline, on current hardware (M1).
3. Equal accuracy on the original model, a second metric (M5); main-solve-only ablation plus a degraded baseline for confounds (H9).
4. Summary: shifted geometric means, ±10% counts, several thresholds (H10); per-model time-to-quality for heuristics (H3).
**🔴 Checkpoint**: if the default beats the family baseline by a wide margin on the set, change sets and declare the bias (M1 step 3); if tolerances or hardware generations differ, fix them first.
**Output**: a protocol table: question, sets, baselines, hardware, tolerances, ablations, statistics.

**Workflow D: Judging results**
**Input**: the result tables.
**Steps**:
1. Put cost, losses and exceptions next to the gain (H8).
2. Rule out selection, variability, contention and other routes to the same win (H5); compare with the Method 3 prediction and chase the residual to the machine.
3. Optional heuristic: read the frontier; default: read the broad set and its threshold sensitivity (H3, H10).
**🔴 Checkpoint**: count anecdotal gains and losses alike (HYB26 p. 12), then give one outcome. A gain that survives costs, losses and H5 → a verdict with conditions; shipping is the code owners' call (Integrity Rule 3). No aggregate advantage but subset or frontier wins → say so first (MIPH26 p. 15), then Workflow B for a per-model switch-off (M6), not a global parameter tuned on the set. Neither → a plain negative verdict, losses printed (HYB26 pp. 9, 12).
**Output**: a plain verdict with conditions, dropped variants and a table of losses and costs.

**Workflow E: Writing and reporting**
**Input**: the verdict and tables.
**Steps**:
1. One question in the abstract, answered at the end in plain words (H6).
2. Name the limits, the engineering question left out, resource limits and set biases; credit pre-readers by name, one from a rival school included ([04 E18](04-mentorship.md)).
**🔴 Checkpoint**: a paper that answers two questions or hides a losing comparison is split or completed.
**Output**: outline: question, protocol, results with costs, plain verdict, limits.

**Stages without evidence**: see the last Research Task Routing row.

<a id="heuristic-1"></a>

## Heuristic 1: Spend spare cores on diversity, deterministically, and price the determinism

### Full-text evidence (08 §2.7 and §5 H, copied)

| Heuristic | Cards | Strongest additions from the full texts | Variant or precision |
|---|---|---|---|
| H1 spare cores, determinism | 9: H001, T001, T004, D047, D051, D055, T007; variants T004, D051, D050, D057 (one link held back, 09, Held back) | "Moreover, this approach makes it virtually impossible to parallelize probing in a deterministic and still efficient way, because it forces the probing candidates to be evaluated in a sequential fashion." [D047 p. 52], hence collect in parallel, apply in one sequential pass; determinism priced at 13% on 4 cores and 20% on 16 [T004 19:10–19:31]; "One often-overlooked advantage of using simplex as the LP solver in MIP is the fact that it only uses one core, which opens up opportunities to exploit parallelism." [D055 p. 12] | after pricing, the LP default is the mildly non-deterministic race [T004 3:54–4:52, 18:57–19:43]; determinism not discussed for the crossover race [D051 pp. 4–5] or the co-invented concurrent tools [D050 p. 26; D057 pp. 25–27]; widened in §5 H |

**H. H1 widened · Count the cores each engine consumes; race on the idle resource and price the contention**

- **One line**: before spending spare cores, count what each engine uses (single-core simplex leaves room; PDHG takes many cores or a GPU), race on the resource the main engine leaves idle, and price the contention it causes.
- **Cards**: crossover threads on the CPU that GPU PDHG leaves nearly idle, a few threads reserved on CPU-only machines, losses traced to contention [D051 pp. 5–7]; the single-core argument and the parallel root threads lost to PDHG [D055 pp. 12, 19]; concurrent LP cores allocated by count [T004 16:55–17:24]; jobs per hour on a shared server as the measure for thread settings [T004 46:42–49:47] (one model, one server; stays claimed, not verified, as in the skill).
- **Checks**: §4 row 10.

### Added in T3.6

- Widened by 08 §5 H: *Count each engine's cores first: single-core simplex leaves room for root threads [D055 p. 12]; GPU PDHG leaves the CPU idle for crossover threads, their contention priced [D051 pp. 5–7]*; the determinism price now on its card [T004 19:10–19:31] (the earlier PAR20 line, captions).
- Moved here from SKILL.md (the Before block keeps them): the SIM13 cases (concurrent LP 0.49 to 0.38; 509 s against 23 s with another seed; [H001 pp. 24, 29; T001 33:51–38:26]) and the GLP25-to-CC25 thread (crossover threads floated at [T007 49:17], built in CC25 [D051 p. 2]); the seed case is now warning sign 3.
- Not carried: [D047 p. 52] (in Workflow B), [T004 16:55–17:24, 46:42–49:47] (the throughput metric stays claimed, not verified), the variants [D050 p. 26; D057 pp. 25–27].

### Fixed after the T3.6 review (2026-12-05)

- ⚠ clause added from the variant column above: once priced, the LP default stays a mildly non-deterministic race with a few discrete outcomes, and only highly non-deterministic algorithms are kept out [T004 3:54–4:52, 18:57–19:43] (a team account); CC25 leaves its race's determinism undiscussed [D051 pp. 4–5]. Workflow B step 3 and the Roundtable Card's default follow it.
- One passage of the copied row above is held back ([Held back](#held-back)); the row's card count drops by its link.

### Before T3.6 (moved verbatim)

New (H1–H6), then deepened (H7–H10):
1. **H1 Spend spare cores on diversity, deterministically, and price the determinism** *(new)*: if tree parallelism is capped, race algorithms, seeds or variant roots, decide by work estimates rather than wall clock, and measure the overhead. Cases: concurrent LP cut the geometric mean from 0.49 to 0.38, and one model took 509 s by default and 23 s with another seed (SIM13 [33:51]–[38:26]); determinism cost about 13% on 4 cores and 20% on 16 (PAR20, captions); a crossover thread floated in a webinar (GLP25 [49:17]) became CC25's 25–50% gain (p. 2).

<a id="heuristic-2"></a>

## Heuristic 2: Do the work at the root, and find where the incumbents come from

### Full-text evidence (08 §2.7, copied)

| Heuristic | Cards | Strongest additions from the full texts | Variant or precision |
|---|---|---|---|
| H2 root work, incumbents' source | 8: D035, H001, T001, T002, T004, D055, D057; variant D008 | "Better to discover something at the root than rediscover it at every node" [H001 p. 32]; all heuristics and probing at the root, two examples closed at the root [D035 pp. 16, 23–24]; root work pays because branching is not that effective [T004 31:46–32:16]; the source and time of every incumbent logged [D057 p. 26] | one-time preprocessing bought to cut a per-iteration cost [D008 TR p. 3] |

### Added in T3.6

- Evidence on cards: the quote "Better to discover something at the root than rediscover it at every node" [H001 p. 32] (the earlier key was SIM13 slide 36, which holds the related point that better MIP algorithms move time to the root [H001 p. 36], now cited in Misreading 3); root work pays because branching is not that effective [T004 31:46–32:16] (PAR20 [31:46]–[32:16]); where incumbents arrive [D055 pp. 6–7] (MIPH26 pp. 4, 7).
- Not carried: GAP00 p. 15 = [D035 pp. 15–16, 23–24]; [T001 41:26–41:35, 45:27–47:48]; [T002 49:13–49:43]; [D057 p. 26]; the variant [D008 TR p. 3].

### Before T3.6 (moved verbatim)

2. **H2 Do the work at the root, and find where the incumbents come from** *(new)*: find once at the root what can be found there; aim heuristic work at the phase where incumbents arrive (GAP00 p. 15; SIM13 slide 36; PAR20 [31:46]–[32:16]; MIPH26 pp. 4, 7).

<a id="heuristic-3"></a>

## Heuristic 3: Score an optional heuristic by the quality-time frontier, and count anecdotes both ways

### Full-text evidence (08 §2.7, copied)

| Heuristic | Cards | Strongest additions from the full texts | Variant or precision |
|---|---|---|---|
| H3 frontier, anecdotes both ways | 4: D037, D053, D055, T007 | quality over time with losses printed [D037 pp. 9–12]; "Our experience is that, despite significant anecdotal wins, PDHG does not show significant advantages versus existing alternatives when considered over a broad test set, even with very loose convergence tolerances." [D053 p. 12]; the frontier stated as the criterion [D055 p. 2]; losing cases kept in the talk [T007 44:00–49:03] | — |

### Added in T3.6

- Evidence on cards: the frontier criterion with the 20-of-87 and airline figures [D055 pp. 2, 15] (MIPH26 pp. 2, 15); anecdotes counted the same way, at one 10% threshold [D053 p. 12] (HYB26 p. 12). The pointer to Inner Tensions kept.
- Not carried: quality over time with losses printed [D037 pp. 9–12]; the losing cases kept in the talk [T007 44:00–49:03]; the pool candidate *fixed, recomputable reference values for heuristic quality* [D025 pp. 3, 6; D057 p. 38] (08 §6: two works, one co-invented).

### Before T3.6 (moved verbatim)

3. **H3 Score an optional heuristic by the quality-time frontier, and count anecdotes both ways** *(new)*: judge it by whether it expands the solution-quality-versus-time frontier on some models, not by the set average (MIPH26 p. 2; about 20 of 87 models improved, an airline customer about 10 times faster, p. 15); count unfavourable cases the same way (HYB26 p. 12). For PDHG itself he judged by broad-set averages (Inner Tensions).

<a id="heuristic-4"></a>

## Heuristic 4: Take the next problem from the bottleneck the last release exposed

### Full-text evidence (08 §2.7, copied)

| Heuristic | Cards | Strongest additions from the full texts | Variant or precision |
|---|---|---|---|
| H4 next bottleneck | 9: D001, D003, D035, H001, T001, T002, T003, T007, D054 | three programs, each answering the bottleneck the last exposed [D001 p. 4]; larger LPs exposing simplex's bottleneck [D035 p. 5]; crossover named in 2013 as the growing sequential piece [T001 28:05–30:41] and in 2025 as the exposed bottleneck [T007 6:39–7:45]; better solvers bring larger models [D054 p. 2] | — |

### Added in T3.6

- Evidence on cards: his phrase "a sizable part of the process which is basically just being exposed to new bottlenecks and tackling them" [T002 27:22–27:50] (OPX19 [26:17]–[27:37]); crossover named in 2013 [T001 28:05–30:41] and attacked in 2025 [D051 p. 2]; NoRel (ACH23) kept.
- Moved here from SKILL.md: *faster solvers invite larger models (EAR26 p. 2)* = [D054 p. 2] (kept as the clause *faster solvers invite larger models*); the airline MIP whose root LP took 18 hours (SIM13 [4:51]–[6:20]; card H001: [H001 p. 7]).
- Not carried: [D001 p. 4]; [D035 p. 5]; [T007 6:39–7:45]; [T003 4:41–4:56, 7:00–7:28, 8:01–8:18].

### Before T3.6 (moved verbatim)

4. **H4 Take the next problem from the bottleneck the last release exposed** *(new)*: faster solvers invite larger models (EAR26 p. 2), which expose the next bottleneck (OPX19 [26:17]–[27:37]): an airline MIP whose root LP took 18 hours (SIM13 [4:51]–[6:20]); NoRel for models whose root LP is too expensive (ACH23).

<a id="heuristic-5"></a>

## Heuristic 5: Look for other explanations before crediting a win or a loss

### Full-text evidence (08 §2.7 and §5 G, copied)

| Heuristic | Cards | Strongest additions from the full texts | Variant or precision |
|---|---|---|---|
| H5 other explanations | 16: D001, D003, D005, D022, D030, D037, D038, D045, D046, D047, D051, D055, H001, T001, D009, D012 | "Instead, removing the dependent equations leads to larger search trees." [D046 p. 13] (node ratio beside time ratio); "Nevertheless, such a small set of problem instances does not provide any meaningful results, and indeed, additional tests that we have conducted showed that the speed-up in Table 23 is just an artifact of performance variability." [D047 p. 40]; another route to the same win priced [D030 preprint p. 15]; contention before the algorithm is blamed [D051 pp. 6–7]; a cheaper explanation tried and printed as failing [D022 p. 9] | widened in §5 G (mechanism reading) |

### Added in T3.6

- Widened by the mechanism reading of 08 §5 G: time and node ratios read together, "Instead, removing the dependent equations leads to larger search trees." [D046 p. 13]; a surprising small-set win rerun [D047 p. 40]; contention before the algorithm [D051 pp. 6–7] (CC25 p. 6). The earlier key MIPH26 pp. 14, 19 = [D055 pp. 14, 19].
- Not carried: another route to the same win priced [D030 preprint p. 15]; a cheaper explanation tried and printed as failing [D022 p. 9]; [D001; D003; D005; D037; D038 p. 11; D045; H001 p. 29; T001 36:55–38:26; D009; D012].

### Before T3.6 (moved verbatim)

5. **H5 Look for other explanations before crediting a win or a loss** *(new)*: selection effects, contending threads, variability, and other routes to the same win (MIPH26 pp. 14, 19; CC25 p. 6).

<a id="heuristic-6"></a>

## Heuristic 6: One question per paper; leave the integration out; answer plainly; name the limits

### Full-text evidence (08 §2.7 and §5 D, copied)

| Heuristic | Cards | Strongest additions from the full texts | Variant or precision |
|---|---|---|---|
| H6 one question, plain answer | 5: D012, D032, D051, D053, D055 | one question, answered at the end [D012 TR pp. 7, 28; D032 preprint pp. 1, 8; D051 pp. 1, 9–10; D053 pp. 1, 13; D055 pp. 2, 19]; integration left out in plain words [D051 pp. 7–8] | widened in §5 D |

**D. H6 widened · Write what was measured, expected and believed apart; print the miss**

- **One line**: tag each causal claim as measured or believed, write the expected outcome before the run, and report where the expectation failed with the reason.
- **Cards**: a cost predicted before the table and confirmed after it [D002 p. 11]; beliefs marked as beliefs where measurement stops [D009 pp. 99, 110, 147; D012 TR pp. 9, 15]; an explanation offered as intuition, tested and declared incomplete [D030 preprint pp. 13–15]; "we suspect" for an untested hypothesis against a measured discovery [D032 preprint pp. 5, 7]; an expectation that a rival would win, stated and refuted [D037 p. 13]; a section on what the authors expect to see before the results [D038 p. 5]; conjectures labelled [D046 p. 13; D047 pp. 28, 53]; "Hoping for a practical benefit was perhaps wishful thinking, and indeed our experiments did not find a consistent advantage." [D053 p. 12]; a surprising growth result read against what is known [D054 p. 14].
- **Checks**: §4 row 5.

### Added in T3.6

- Widened by 08 §5 D (practised, never stated as a rule; exclusivity ✗, so a widening, not a new heuristic): *write what was measured, expected and believed apart and print the miss*, with the quote "Hoping for a practical benefit was perhaps wishful thinking, and indeed our experiments did not find a consistent advantage." [D053 p. 12] and the refuted expectation [D037 p. 13]. The one-question evidence now on its card [D051 pp. 1, 9–10] (CC25 pp. 7–8).
- Not carried: [D012 TR pp. 7, 28; D032 preprint pp. 1, 8; D053 pp. 1, 13; D055 pp. 2, 19] and the §5 D cards [D002 p. 11; D009 pp. 99, 110, 147; D012 TR pp. 9, 15; D030 preprint pp. 13–15; D032 preprint pp. 5, 7; D038 p. 5; D046 p. 13; D047 pp. 28, 53; D054 p. 14]; the earlier keys HYB26 pp. 6, 13 and MIPH26 pp. 2, 19 = [D053 pp. 6, 13; D055 pp. 2, 19].

### Before T3.6 (moved verbatim)

6. **H6 One question per paper; leave the integration out; answer plainly; name the limits** *(new)*: CC25 pp. 7–8; HYB26 pp. 6, 13; MIPH26 pp. 2, 19.

<a id="heuristic-7"></a>

## Heuristic 7: Re-test an old verdict in its new context, and carry techniques across method boundaries

### Full-text evidence (08 §2.7 and §5 E, copied)

| Heuristic | Cards | Strongest additions from the full texts | Variant or precision |
|---|---|---|---|
| H7 re-test old verdicts, carry techniques | 22: D002, D003, D004, D005, D008, D009, D025, D028, D030, D031, D032, D035, D037, D045, D051, D052, D053, D058, D059, T001, T002, T007 | "This situation, where memory system costs are dwarfed by the cost of performing floating-point arithmetic, no longer holds in current machines, and we see no reason to believe that it will hold in future machines either." [D008 TR p. 18]; "Times have changed. Linear-programming solvers are better and we know cuts should be added in groups; moreover, we don't expect cuts to solve the entire problem." [D035 p. 18]; "MIP solvers have improved significantly since the original comparisons were done, and several new techniques have been proposed for finding good feasible solutions to MIP models." [D037 p. 3]; "these are exactly the problems that people cite when talking about pdhg so there may be scope to go back and reexamine iterative solvers within barrier" [T007 29:12] | the near-promotion of §4 row 1; widened with steps in §5 E |

**E. H7 widened · Re-open a verdict by listing the conditions under which it formed**

- **One line**: before accepting or dismissing a technique by reputation, write down the conditions of the tests that formed the verdict, check which still hold, and re-measure under today's ones against today's strongest baseline; if the expensive option wins, look for the cheap approximation.
- **Cards**: Gomory cuts reconsidered by listing what has changed since their early tests [D035 pp. 17–18]; the interior-point warm-start reputation traced to a different problem (reoptimizing a modified LP) [D053 pp. 1, 4]; an idea rejected for interior point re-examined because PDHG's convergence order changes the trade-off [D051 p. 4]; earlier parallel speedups re-run on a machine whose arithmetic is no longer cheap relative to memory [D008 TR pp. 2–3, 17–18]; hybrid methods re-compared with an improved MIP solver [D037 pp. 1, 3]; a field's ordering default re-tested on a new problem class [D032 preprint pp. 3, 8]; "Contrary to popular belief, we find that minimum local fill produces significantly better orderings than minimum degree, albeit at a greatly increased runtime." [D031] (abstract), followed by a cheap approximation; iterative solvers in barrier re-opened because PDHG is forgiven the same faults [T007 28:39–29:29]; crossover's exact-start assumption named as the hinge for rethinking it [T007 55:13–56:01]; a technique carried to the neighbouring component and its negative result printed [D045 p. 30]; techniques carried across method boundaries [D002 pp. 6, 11; D028 p. 6; D052 pp. 4–5; D058 pp. 8–11; D059 pp. 8–10].
- **Checks**: §4 row 1.

### Added in T3.6

- Widened with steps by 08 §5 E (the near-promotion of 08 §4 row 1, kept a heuristic because exclusivity holds only in part): *list the conditions under which the verdict formed, check which still hold, re-measure against today's strongest baseline; if the expensive option wins, look for a cheap approximation*. Cases on cards: the Gomory quote "Times have changed." [D035 p. 18] (the full sentence in 08's row above); the warm-start reputation [D053 pp. 1, 4] (HYB26 p. 1); iterative solvers in barrier re-opened [T007 28:39–29:29]. Kept from the earlier line: SIMAX98 (now *minimum local fill, then a cheap variant*) and BPC25 pp. 4–5 (the corner step; = [D052 pp. 4–5]).
- Not carried: [D051 p. 4]; [D008 TR pp. 2–3, 17–18] and its quote; [D037 pp. 1, 3] and its quote; [D032 preprint pp. 3, 8]; [D031] (abstract); [T007 55:13–56:01]; [D045 p. 30]; [D002 pp. 6, 11; D028 p. 6; D058 pp. 8–11; D059 pp. 8–10]; [D009 pp. 46, 76–77, 85, 88] (08 §6 pool, *design for the next hardware generation*, an H7 example).
- Fixed after the review: the keys SIMAX98 and BPC25 pp. 4–5 → [D031] and [D052 pp. 4–5].

### Before T3.6 (moved verbatim)

7. **H7 Re-test an old verdict in its new context, and carry techniques across method boundaries** *(deepened)*: minimum local fill beat minimum degree against popular belief, then a cheap approximation made it shippable (SIMAX98); interior-point warm starting got its reputation in another context (HYB26 p. 1); an interior-point corner step carried into PDHG (BPC25 pp. 4–5).

<a id="heuristic-8"></a>

## Heuristic 8: Price every gain

### Full-text evidence (08 §2.7 and §5 F, copied)

| Heuristic | Cards | Strongest additions from the full texts | Variant or precision |
|---|---|---|---|
| H8 price every gain | 18: D001, D002, D003, D004, D005, D008, D009, D012, D029, D030, D031, D035, D037, D046, D047, D053, T007; variant D007 | the failed finer split priced at +46% sequential time [D001 pp. 6–7]; each component's runtime beside its gain, and a second metric the change may hurt [D029 pp. 6–7]; the barrage's cost and probing's explosion named [D035 pp. 12, 23]; 11x factorization giving 2.5–3x barrier [T007 45:17–45:31] | widened in §5 F (complexity) |

**F. H8 widened · Price the complexity too**

- **One line**: count implementation and maintenance complexity among the costs; build the simple, regular version first, measure what the simplicity loses, and say it.
- **Cards**: rigid global partitions chosen over locally tailored blocks, the loss measured as minor [D012 TR pp. 10–11, 14–15], the rival called much more complex [D012 TR pp. 27–28]; a 5–20% gain judged not worth its complexity [D009 p. 111]; the coarsening saving left untried in a modular code, and said [D030 preprint pp. 18–19]; highly non-deterministic algorithms kept out of the product [T004 3:26–4:52]; the iterative barrier solver kept in its simplest parallel form [T007 1:01:15–1:01:48] (team).
- **Checks**: §4 row 8.

### Added in T3.6

- Title + *the complexity included*; widened by 08 §5 F (*count implementation complexity among the costs and build the simple, regular version first*) [D012 TR pp. 10–11]; a 5–20% gain not worth its complexity [D009 p. 111]; "we've just concluded that they just cause more trouble than they're worth" [T004 3:26].
- Moved here from SKILL.md (Before block): SISC98 (ordering time beside quality; = [D030 preprint pp. 1, 15, 18]), PAR20 (determinism overhead; = [T004 19:10–19:31]), MIPH26 pp. 13–14 (= [D055 pp. 13–14]), HYB26 p. 9 (35 of 43 solved; = [D053 p. 9]); their claims stay in the SKILL text as *ordering time beside quality, determinism overhead, disabled features with their losses*.
- Not carried: the quote "Our hope is that a regular computation will be an efficient computation." [D012 TR p. 10] (in 08's §4 row 8); [D001 pp. 6–7]; [D029 pp. 6–7]; [D035 pp. 12, 23]; [T007 45:17–45:31]; [D030 preprint pp. 18–19]; [T007 1:01:15–1:01:48]; the variant [D007].

### Before T3.6 (moved verbatim)

8. **H8 Price every gain** *(deepened)*: ordering time beside quality (SISC98); determinism overhead (PAR20); disabled features with measured losses (MIPH26 pp. 13–14); 35 of 43 models solved by his hybrid (HYB26 p. 9).

<a id="heuristic-9"></a>

## Heuristic 9: Isolate the effect

### Full-text evidence (08 §2.7 and §5 G, copied)

| Heuristic | Cards | Strongest additions from the full texts | Variant or precision |
|---|---|---|---|
| H9 isolate the effect | 9: D005, D008, D009, D029, D030, D038, D046, D047, D055 | shared code under all variants [D005 pp. 12, 15, 25]; one modification at a time, each with its own figure [D008 TR pp. 9–17]; "We checked that the communication controller instruction cache miss rate remains unchanged for the instrumented code and does not cloud our results." [D038 p. 15]; master-solve-only knock-outs [D047 p. 5]; a three-arm accuracy control [D055 p. 14] | widened in §5 G |

**G. H9 widened · Nested knock-outs, the rival's design inside your own code, and the side metric**

- **One line**: attribute a gain by knocking out the whole component, then its family, then each member against one default; put the rival's key design choice into your own code to isolate it; when inflating a cost artificially, check the side metric that could confound the result.
- **Cards**: presolve off, the multi-row family off, each member off, all against Gurobi's default [D046 pp. 11–15]; class totals before members, small totals read as overlap [D047 pp. 8, 20, 26]; time and node ratios read together to locate the mechanism [D046 pp. 12–13; D047 pp. 9, 28, 33]; edge against vertex separators and balanced against unbalanced runs inside one code [D030 preprint p. 12]; occupancy inflated with NOPs while the instruction-cache miss rate is checked [D038 p. 15]; a matched control that removes the suspected cause at equal work [D009 p. 150]; a ladder of variants on shared code, each adding one design choice to the last [D005 pp. 12, 15, 25; D009 pp. 34, 59].
- **Checks**: §4 row 9.

### Added in T3.6

- Widened by 08 §5 G: nested knock-outs [D046 pp. 11–15]; the rival's design inside your own code [D030 preprint p. 12]; the main-solve-only rule on its card [D047 p. 5] (ZR16-44 p. 3); the degraded baseline now points to Method 5 step 3 (MIPH26 pp. 5, 13–14 = [D055 pp. 5, 13–14]).
- Not carried: the side-metric check [D038 p. 15]; the matched control [D009 p. 150]; the ladder on shared code [D005 pp. 12, 15, 25; D009 pp. 34, 59]; [D008 TR pp. 9–17]; [D047 pp. 8, 20, 26]; time and node ratios [D046 pp. 12–13; D047 pp. 9, 28, 33] (in H5).

### Before T3.6 (moved verbatim)

9. **H9 Isolate the effect** *(deepened)*: switch a component off in the main solve only when sub-MIPs also use it (ZR16-44 p. 3, co-authored); add a baseline degraded in any confound (MIPH26 pp. 5, 13–14); build the switches in first.

<a id="heuristic-10"></a>

## Heuristic 10: Show how the answer moves with the threshold

### Full-text evidence (08 §2.7, copied)

| Heuristic | Cards | Strongest additions from the full texts | Variant or precision |
|---|---|---|---|
| H10 thresholds | 12: D004, D005, D009, D022, D035, D046, D047, H001, T001, T004, T007; variant D029 | means and standard deviations across all sizes [D004 pp. 5–9]; size brackets defined by the machine [D005 p. 11]; runtime and node brackets [T004 20:47–21:34, 34:58–35:54] | era: harmonic means of MFLOPS in 1991–92 [D005 p. 11; D009 p. 32]; geometric means of ratios from 1997 [D029 pp. 6–7] and 2000, with arithmetic means of ratios rejected as misleading [D035 p. 3]; the 1 s shift from 2014 [D046 p. 11; D051 p. 6] |

### Added in T3.6

- The era line of 08 §2.7 in brief: the 1 s shift from 2014 [D046 p. 11]; arithmetic means of ratios rejected as misleading in 2000 [D035 p. 3]; brackets by runtime and node count [T004 20:47–21:34, 34:58–35:54]; *say which summary moves* points to Method 2 step 4 (08 §3.2 item 1). The earlier keys GAP00 p. 3, SIM13 slides 17, 35, CC25 p. 6 and MIPH26 pp. 6–7 = [D035 p. 3; H001 pp. 17, 35; D051 p. 6; D055 pp. 6–7].
- *Already known* line: its keys now on cards, SIM13 slide 35 = [H001 p. 35] (20.9 cumulative from 1.0 to 5.6), OPX19 [23:51]–[24:49] = [T002 23:51–24:49].
- Not carried: [D004 pp. 5–9]; [D005 p. 11]; [D009 p. 32]; [D029 pp. 6–7]; [D047]; [T001 23:49–24:38]; [T007]; the pool candidate *per-model driver plots* [H001 pp. 28, 30; T001 35:58–39:39] (08 §6: one study, an H10 example).

### Before T3.6 (moved verbatim)

10. **H10 Show how the answer moves with the threshold** *(deepened; otherwise field standard)*: shifted geometric means of ratios (1 s shift), ±10% win/loss counts, several thresholds or brackets (GAP00 p. 3; SIM13 slides 17, 35; CC25 p. 6; MIPH26 pp. 6–7).
**Already known**: release-over-release speedups as geometric means on large internal libraries, about 21x from Gurobi 1.0 to 5.6 (SIM13 slide 35) and about 53x over 1.0 by 2019 (OPX19 [23:51]–[24:49], captions).

<a id="misreadings"></a>

## Common misreadings

### Full-text evidence (08 §2.7 and §3.2 item 10, copied)

- **Common Misreadings.** 1: sets are chosen by a rule before the results, not by badness [D029 p. 6; D030 preprint p. 10; D032 preprint p. 3], and the 2014–16 sets hold models some release solved [D046 p. 11; D047 p. 5]. 2: a robust fixed default plus a cheap per-instance rule already in 1992 [D009 pp. 112–114]; some instances will always need tuning or reformulation [D035 p. 3]; support tunes customer models with distributed tuning [T004 45:22–45:37]. 3: 2.18x on 4 cores and 3.28x on 12 [H001 p. 27]; the *none below about 1,000 nodes* point is in the talk [T001 35:05–36:29], not in the slide text [H001 p. 28]; just over 2x on 4 and close to 4x on 16 cores [T002 48:59–50:28]; 4.22x on 16 cores above 1,000 s [T004 26:49–27:51]. 4: [D051 p. 9; T007 17:07–22:55, with his self-correction that even compute-bound kernels now saturate memory, 22:13–22:55]; an early parallel in 2003, latency easier to hide than a shortage of bandwidth [D038 p. 17].
10. **Common Misreading 3.** *None below about 1,000 nodes* comes from the talk [T001 35:05–36:29]; cite it there.

### Added in T3.6

- 1: [D029 p. 6] (the set fixed by a rule before the results), [D047 p. 5] (ZR16-44 p. 3), [T007 11:23–12:22] (GLP25 [11:40]); EAR26 §3.4 kept as a key.
- 2: [D035 pp. 13–16] (GAP00 pp. 13–16) and the 1992 robust default with a per-instance rule [D009 pp. 112–114] (new); [D035 p. 3]; [T004 45:22–45:37] (PAR20 [44:50]–[45:37]).
- 3: the figures on their cards, 2.18x and 3.28x [H001 p. 27] (SIM13 *2.2x and 3.3x*), *none below about 1,000 nodes* now cited to the talk [T001 35:05–36:29] (08 §3.2 item 10), 4.22x on 16 cores [T004 26:49–27:51] (new), releases cutting tree parallelism [H001 p. 36] (OPX19 [49:43]–[49:58] stays here).
- 4: [D051 p. 9] (CC25 p. 9); the kernel saturation account [T007 17:07–22:55] (new); [D053 p. 12] (HYB26 p. 12).
- Not carried: [D030 preprint p. 10]; [D032 preprint p. 3]; [D046 p. 11]; [T002 48:59–50:28]; the self-correction [T007 22:13–22:55]; [D038 p. 17].
- Fixed after the review: 1 *His sets* → *The sets in his papers (co-signed until 2025)*, and *EAR26 §3.4* pinned to p. 9 above the §4 heading; 3 *He measured* → *His talks report Gurobi's figures*; 4 MIPH26 → [D055 pp. 1–2, 13].

### Before T3.6 (moved verbatim)

**Common Misreadings**

1. **Common picture: he benchmarks on customer models the solver handles badly.** His sets are filtered to models some version solves (SIM13 slide 35; ZR16-44 p. 3); he names that bias (GLP25 [11:40]) and declines the support-fed library for typical-performance questions (EAR26 §3.4).
2. **Common picture: robust defaults instead of per-model tuning.** The defaults adapt per model during the solve (GAP00 pp. 13–16); the same paper says some instances will always need tuning or reformulation (p. 3), and in 2020 Gurobi support tuned customer models routinely with a distributed tuning tool (PAR20 [44:50]–[45:37], captions).
3. **Common picture: MIP tree search is embarrassingly parallel.** He measured 2.2x on 4 cores and 3.3x on 12, none below about 1,000 nodes; releases cut nodes and with them tree parallelism (SIM13 [35:05]–[36:43], slide 36; OPX19 [49:43]–[49:58]).
4. **Common picture: PDHG wins on GPUs because GPUs are massively parallel.** He calls that not strictly accurate: the limit is memory bandwidth (CC25 p. 9); at equal tolerances he finds no significant broad-set advantage (HYB26 p. 12), yet uses PDHG inside MIP heuristics (MIPH26).

<a id="anatomy-cc25"></a>

## Anatomy: Concurrent Crossover for PDHG (arXiv:2510.24429, 2025)

### Full-text evidence (card D051, sole author, read in full)

- Origin and trigger: the idea floated in the March 2025 webinar [T007 49:17]; PDLP and its GPU implementations made PDHG competitive on GPUs [D051 p. 1]; Andersen and Ye's crossover from earlier interior-point iterates was, to his knowledge, never adopted, likely because interior point converges locally quadratically, while PDHG's linear convergence changes the trade-off [D051 p. 4].
- Why then: crossover has little ability to exploit parallelism, so its relative cost grows with core counts [D051 p. 2]; the 16-core barrier profile puts crossover first [T007 5:49–7:45].
- Key insight: a geometric ladder of crossover launches on idle CPU threads, the first basic optimal solution wins and stops the others; with εcross = 1e-2 and εrel = 1e-6 up to four threads plus the main one [D051 pp. 4–5]; the Gurobi 13 default 1e-6 chosen to balance PDHG and crossover time [D051 p. 5]; average gain 25–50% [D051 p. 2].
- Minimum evidence: on the 43-model public set 2.08x (CPU, 29 wins, 2 losses) and 1.49x (GPU), losses traced to contention [D051 pp. 6–7]; the default concurrent LP 5.10x and 2.75x ahead of baseline PDHG, so the set is set aside as unable to show practical impact [D051 p. 7]; on the 90-model friendly set 1.53x (CPU) and 1.20x or 1.24x (GPU) [D051 pp. 8–9]; one GH200 machine for all GPU–CPU comparisons, with component speed ratios [D051 p. 6].
- Abandoned paths: product integration left out [D051 pp. 7–8]; loose starting rungs that rarely win [D051 p. 8].
- Not discussed in the paper: the race's determinism [D051 pp. 4–5] (08 §2.7, H1 row).

### Added in T3.6

Origin: GLP25 [49:17] → [T007 49:17]; the trigger line + [D051 p. 1]. Why then: GLP25 [4:48]–[8:03] → [D051 p. 2] (08 §3.2 item 3 places the list of barrier steps at 4:48) + the re-opened idea [D051 p. 4]. Key insight + [D051 pp. 4–5, 2]. Minimum evidence: the numbers on their pages [D051 pp. 6–9]. Abandoned paths + the loose rungs [D051 p. 8]. Methods + H7 (the re-opened idea).

Fixed after the review: Minimum evidence + *no determinism, variability or per-model data reported [D051 pp. 4–9]* (card D051: the race's determinism is not discussed; no seeds, permutations or per-model table).

### Before T3.6 (moved verbatim)

**Concurrent Crossover for PDHG (arXiv:2510.24429, 2025), sole author**
| Dimension | Content |
|---|---|
| Origin | Floated in a March 2025 webinar (GLP25 [49:17], captions); trigger: PDLP (arXiv:2106.04756) and GPU versions |
| Why then | GPU PDHG in the product; crossover the sequential bottleneck (GLP25 [4:48]–[8:03]) |
| Key insight | Race crossover from PDHG iterates against further iterations, so no rule must guess the switch-over point; 25–50% average gain (p. 2) |
| Minimum evidence | Public-set gains discounted (default far ahead); declared-biased 90-model set (pp. 6–8) |
| Abandoned paths | Product integration, left out (pp. 7–8) |
| Reception | Too recent; Gurobi 14.0 lists concurrent crossover (G14) |
| Methods | M1, M2, M5, H1 |

<a id="anatomy-miph26"></a>

## Anatomy: Using a MIP Solver as a PDHG-Based MIP Heuristic (arXiv:2607.14483, 2026)

### Full-text evidence (card D055, sole author, read in v2)

- Origin: what happens if a state-of-the-art MIP solver's LP solver is replaced by PDHG [D055 p. 2].
- Key insight: PDHG runs under nearly all of Gurobi's root heuristics, sub-MIPs keep the default LP because their models are much smaller [D055 pp. 1–2, 13]; incumbents come from many heuristics, the customer's best from a very obscure one, so a monolith would likely have missed them [D055 p. 15].
- Minimum evidence: the phase test on 1,065 MIPLIB models (for at least 10 nodes the geometric-mean gap is 262% after preprocessing, 20% after one cut pass, 1.8% after the root) [D055 pp. 6–7]; the three-arm control over 68 models (0.8%, 3.3%, 4.9%) [D055 p. 14].
- Reception: no aggregate advantage on MIPLIB or on the 87 models, about 20 of 87 improved, an airline customer's near-optimal solutions about 10x faster [D055 p. 15].
- 08 §11 (copied): MIPH26 v1. Only v2 was read [D055]; the v1-to-v2 reversal in SKILL.md's anatomy is not checked by the cards.

### Added in T3.6

Origin, Key insight, Minimum evidence, Reception: page refs from card D055 replace the MIPH26 keys (p. 2; pp. 1, 13, 15; pp. 6–7; p. 14; p. 15). Abandoned paths: + *The monolith [D055 p. 15]*; the v1–v2 sentence kept, with *(v1 compared on arXiv; only v2 carded)* (08 §11).

### Before T3.6 (moved verbatim)

**Using a MIP Solver as a PDHG-Based MIP Heuristic (arXiv:2607.14483, v1 July, v2 September 2026), sole author**
| Dimension | Content |
|---|---|
| Origin | What happens if a state-of-the-art MIP solver's LP solver is replaced by PDHG? (p. 2) |
| Why then | PDHG ships in Gurobi 13 |
| Key insight | PDHG under nearly all existing heuristics, not a monolith (pp. 1, 15) |
| Minimum evidence | Phase test on 1,065 models (p. 7); degraded-baseline control (p. 14) |
| Abandoned paths | The monolith. v1 disabled LP-heavy heuristics as about ten times costlier; v2 calls the costs comparable and re-enables them, **no reason given** |
| Reception | Gurobi 14.0 lists a PDHG-based MIP heuristic (G14); no overall advantage on 87 models, about 20 improved (p. 15) |
| Methods | M3, M4, M5, M2, H3, H9 |

<a id="anatomy-rins-polishing"></a>

## Anatomy: RINS (2005) and polishing (2007; US 8,924,341 B2)

**2026-12-12 update.** The inference about polishing’s origin below now has a first-person account. On t1717 he reports 31 of 92 reference ones always zero across the first 100,000 LP solutions, with no mask log. He reports limited applicability across models [X001 p. 3]. The retrospective supplies no new protocol for the two journal papers.

**2026-12-21 correction.** Reception, *its shipping in CPLEX unverified* → polishing did ship: papers citing the 2007 paper mostly use it as a CPLEX switch or cite it as a general refinement procedure (05 §1.2, observed). Its first release and whether it kept the patent’s settings are not in the record. It was off by default (IBM's CPLEX 22.1.1 parameter reference; 03, Gaps 5).


### Full-text evidence (08 §2 Method 4 and §3.2 item 6, copied)

6. **Signature Work Anatomy, RINS and polishing.** *Minimum evidence: Unknown (full texts unread)*: the companion gives the application protocol (every 100 nodes, node limit 1,000, default CPLEX and local branching as baselines, losses on easy instances printed) [D037 pp. 6–10]; RINS05's own evaluation stays unread [D040]. *Abandoned paths. Polishing: domain-dependent fixing, bit-string genetic algorithms*: these are others' approaches that the patent rejects [D058 pp. 8–9], not paths of his own. *Origin: whose idea is unknown*: Bixby says he played a major role [T005 37:11] (observed).

- From 08 §2, Method 4 (copied): RINS in its CPAIOR 2003 companion (co-signed): fix the integer variables on which the incumbent and the node relaxation agree and solve the rest as a sub-MIP under a node limit of 1,000, called every 100 nodes and less often for diversity [D037 pp. 5–7]; the paper reads it as integrating local search within MIP to give an improved generic solver [D037 p. 14]; "The added expense of solving the sub-MIP does not pay off when solutions are easy to find." [D037 p. 9].
- From 08 §2, Method 4 (copied): Polishing, the full patent (sole inventor): mutation fixes a random fraction f of the integer variables at a pool solution's values and solves the sub-MIP under a node limit, f starting at 50% and moving with each outcome; combination fixes the variables on which two parents agree; a fixed-size pool with an optional distance admission rule; called about every 100 nodes, mutation first so one incumbent suffices [D058 pp. 10–12].
- Card D058: the background names unproven "best known" solutions, neighbourhood pools short of diversity and genetic algorithms that lose linear feasibility, and states that a feasible solution is needed first [D058 pp. 7–9]; the patent reports no runs [D058].
- Card D037: the entry is a fresh look because MIP solvers have improved since the earlier comparisons [D037 pp. 1, 3].

### Added in T3.6

Origin: *whose idea is unknown* → Bixby's attribution [T005 37:11] (observed); polishing's origin on its card [D058 pp. 7–9]. Why then + the re-tested hybrids [D037 p. 3]. Key insight: MIPH26 p. 9 and PAT06 abstract → [D037 pp. 5–6] and [D058 pp. 10–12]. Minimum evidence: *Unknown (full texts unread)* → the companion's protocol [D037 pp. 6–10]; RINS05's own evaluation unread [D040]; no runs in the patent. Abandoned paths: *domain-dependent fixing, bit-string genetic algorithms* recast as others' approaches the patent sets itself against [D058 pp. 8–9]; his own dropped variants unknown. Methods + H7.

### Before T3.6 (moved verbatim)

**RINS (Math. Program. 102(1):71–90, 2005, DOI 10.1007/s10107-004-0518-7), with Danna and Le Pape, and polishing (INFORMS J. Comput. 19(4):534–541, 2007, DOI 10.1287/ijoc.1060.0189; US 8,924,341 B2)**
| Dimension | Content |
|---|---|
| Origin | RINS: ILOG work with PhD student Danna; whose idea is unknown. Polishing: unproven final solutions, pools short of diversity, genetic algorithms losing linear feasibility (PAT06 background) |
| Why then | *Inferred*: the solver had become fast enough to be its own search engine |
| Key insight | Fix where incumbent and relaxation agree and solve the rest (MIPH26 p. 9); mutation and combination as sub-MIPs (PAT06 abstract) |
| Minimum evidence | Unknown (full texts unread); RINS abstract: against default CPLEX and local branching on very difficult models |
| Abandoned paths | Polishing: domain-dependent fixing, bit-string genetic algorithms. RINS: unknown |
| Reception | RINS in CPLEX 9 (co-author's summary); critiques under Method 4. Polishing: INFORMS Test of Time Paper Award (PR26); its shipping in CPLEX unverified |
| Methods | M4, M1 |

<a id="anatomy-gap00"></a>

## Anatomy: MIP: Theory and Practice — Closing the Gap (2000)

### Full-text evidence (card D035, co-signed, read in full)

- The paper does not say which author did which part [D035]; Bixby's interview credits node presolve, probing and bound strengthening to him (OPT101 p. 4).
- Why then: integer-programming theory had barely reached commercial codes [D035 p. 2].
- Key insight: a barrage of cooperating default techniques, each helping where it can and hurting little elsewhere, much of the work spent on detecting that a technique is not helping and switching it off [D035 pp. 3, 12–13]; node presolve with a trial window and node heuristics with a root race [D035 pp. 13–16]; for LP, solves that run in time linear in the nonzeros touched when right-hand side and result are very sparse, after which further changes paid [D035 pp. 5–6].
- Minimum evidence (LP): size brackets from the 10 biggest to all models give 18.0 to 5.2 for the best of the three algorithms [D035 pp. 9–10]; written filters and stated bias directions [D035 pp. 8–9, 12].
- Abandoned or revised: the 1998 verdict that barrier was best for large LPs [D035 p. 12]; Gomory cuts taken back by listing the conditions of their early tests [D035 pp. 17–18].
- Examples in which the defaults are not enough [D035 pp. 3, 23–26].

### Added in T3.6

Origin + *the paper names no division of labour [D035]*. Why then and Key insight: GAP00 keys → [D035 p. 2; D035 pp. 3, 12–16] + the LP line [D035 p. 5]. Minimum evidence: + the LP brackets [D035 pp. 9–10]; Bixby's observed MIP speedup (BIX12) kept. Abandoned paths: GAP00 p. 12 → [D035 p. 12]; + the re-opened Gomory verdict [D035 pp. 17–18]. Reception: + the cards [D039; D041] (abstract and metadata).

Fixed after the review: Key insight *A barrage of cooperating defaults, each switching itself off where it does not pay [D035 pp. 3, 12–16]* → *A barrage of cooperating defaults [D035 p. 3]: node presolve and the heuristics switch themselves off where they do not pay, the six cut families keep their own defaults [D035 pp. 12–16]* (08 §3.2 item 14; [D035 p. 16]). Corrected on 2026-12-21: the paper writes out a switch-off rule only for node presolve [D035 p. 15]; the five heuristics all run at the root and the most successful then periodically in the tree [D035 p. 16].

### Before T3.6 (moved verbatim)

**MIP: Theory and Practice — Closing the Gap (IFIP/Kluwer 2000, pp. 19–49, DOI 10.1007/978-0-387-35514-6_2), with Bixby, Fenelon, Gu and Wunderling**
| Dimension | Content |
|---|---|
| Origin | The CPLEX 6.0 to 6.5 MIP rebuild under his R&D lead; by Bixby, MIP took off when Rothberg and Gu joined (OPT101 p. 4) |
| Why then | Integer-programming theory had barely reached commercial codes (p. 2) |
| Key insight | A barrage of cooperating defaults, each switching itself off where it does not pay (pp. 3, 12–16) |
| Minimum evidence | Observed: Bixby's more-than-tenfold 6.0-to-6.5 speedup (BIX12 pp. 116–117) |
| Abandoned paths | The authors' 1998 verdict that barrier was clearly best for large LPs (p. 12) |
| Reception | Followed by PROG04 and BR07 |
| Methods | M6, H2, H7, H10 |

<a id="anatomy-thesis"></a>

## Anatomy: Exploiting the Memory Hierarchy in Sequential and Parallel Sparse Cholesky Factorization (thesis, 1992) *(new)*

### Full-text evidence (card D009, sole author, read at chapter level)

- Origin: sparse Cholesky is the bottleneck of applications that run for days or weeks; the goal is cost-effective performance from inexpensive machines [D009 p. 15]; blocking had been studied for dense matrices [D009 p. 19]; processors outpace memory, so caches decide performance [D009 pp. 16–18]; the Stanford DASH machine [D009 p. 82].
- Key insight: express the factorization in larger structures so that data are reused in fast memory; with these primitives the left-looking, right-looking and multifrontal approaches perform alike [D009 pp. 19, 59, 162].
- Minimum evidence: "All speedups are computed relative to a left-looking supernode-supernode sequential code, the sequential code that gave the best overall performance." [D009 p. 147], given the same amalgamation [D009 p. 140]; "It is our belief that the best way to understand parallel performance is to compare achieved performance with simple performance upper bounds" [D009 p. 100], with maximum-load and critical-path bounds and a budget of named losses accounting for about 50% utilisation [D009 pp. 100–110].
- Dropped and reported: variants printed with the reason, among them a 5–20% gain not worth its complexity [D009 p. 111]; panel methods unfit for large machines [D009 pp. 5, 116].
- Defaults: a fixed panel size of 8 kept at least 75% of per-processor peak, and a cheap bounds-based rule reached at least 95% of the best [D009 pp. 112–114].
- Writing: chapters open with the disappointing result beside the good one; unmeasured attributions marked as belief [D009 pp. 91, 99, 110, 118, 131].
- Role: principal advisor Anoop Gupta; reading committee John Hennessy and Gene Golub [D009 p. 6].

### Added in T3.6

A new anatomy, because the thesis, read in full for the first time, shows Methods 1, 3 and 6 and Heuristics 8 and 9 in his sole-authored work of 1992 (08 §3.2 item 8). Rows condensed from the evidence above.

<a id="anatomy-bend"></a>

## Anatomy: Improving the Run Time and Quality of Nested Dissection Ordering (1998), with "Just Around the BEND" (1997) *(new)*

### Full-text evidence (cards D030, read in the authors' revised preprint, and D029; Hendrickson first author)

- Origin: nested dissection's theoretical appeal against its practical record [D030 preprint pp. 1, 3]; gains in neglected design choices, imbalance and the edge-cut proxy [D030 preprint pp. 3, 5–6].
- Key insight: minimise the vertex separator directly; take the smallest separator with no piece above 70%; refine by vertex Fiduccia–Mattheyses and iterated minimum-weight vertex cover; hybridise with minimum degree below n/32 and on all separator vertices [D030 preprint pp. 3, 5–9, 12]; the post-pass on separators traces to his own manuscript [D030 preprint p. 9; D029 p. 5].
- Minimum evidence: "The test suite was selected before any of the experiments were performed." [D029 p. 6]; the written selection rule [D030 preprint p. 10]; "Thus, the AMD code we use is a fairer basis for comparison." [D030 preprint p. 11]; the ablation ladder relative to AMD down to 0.61 for the hybrid [D030 preprint pp. 12–17]; the hybrid better than nested dissection alone on 21 and than AMD on 24 of 25 matrices at essentially no extra runtime [D030 preprint pp. 15, 17].
- Abandoned or left: edge separators, with a graph whose minimum edge separator gives n/2 − 1 separator vertices where 2 suffice [D030 preprint p. 13]; coarsening once, left untried in the modular code and said [D030 preprint pp. 18–19].
- Result: 39% fewer flops and 17% fewer nonzeros than minimum degree at 2.7 times MMD's runtime [D030 preprint pp. 1, 15, 18]; the trade tied to how many factorizations reuse one ordering [D030 preprint p. 19].
- Crossref count: 64 (works.json, 2026-12-04).

### Added in T3.6

A new anatomy: the SGI-era work read in full that shows the frozen suite (Method 2), the fairest reference (Method 1), the hybrid with the incumbent (Method 4 step 2, 08 §5 C) and the cheap always-on step (Method 6 step 1) in one study; SKILL.md cited it before only by abstract (SISC98).

### Moved here from SKILL.md in the T3.6 fix

The usefulness review asked for the presolve study in this slot ([its anatomy](#anatomy-pre20)). The table as SKILL.md carried it, with the 70% limit now cited to the page that states it [D030 preprint p. 12]:

**Improving the Run Time and Quality of Nested Dissection Ordering (SIAM J. Sci. Comput. 20(2):468–489, 1998, DOI 10.1137/S1064827596300656), with Hendrickson, and its condensation "Just Around the BEND" (1997)**

| Dimension | Content |
|---|---|
| Origin | Nested dissection's appeal against its record; choices never varied: imbalance and the edge-cut proxy [D030 preprint pp. 1–3, 5–6] |
| Why then | Not stated (*inferred*: SGI's factorization codes [D030 preprint p. 12]) |
| Key insight | Vertex separators directly, imbalance tolerated (no piece above 70%), minimum degree below n/32 and on the separators [D030 preprint pp. 3, 5–9, 12] |
| Minimum evidence | A frozen 25-matrix suite [D029 p. 6]; the hybrid better than either pure method on 21 and 24 of 25 matrices [D030 preprint pp. 12–17] |
| Abandoned paths | Edge separators, with a counterexample [D030 preprint p. 13]; one-time coarsening left untried, and said [D030 preprint pp. 18–19] |
| Reception | 39% fewer flops than minimum degree at 2.7 times MMD's runtime [D030 preprint pp. 1, 15, 18]; 64 Crossref citations |
| Methods | M1, M2, M4, M6, H8, H9 |

<a id="anatomy-pre20"></a>

## Anatomy: Presolve Reductions in Mixed Integer Programming (ZIB-Report 16-44, 2016; PRE20), with the RAMP 2014 multi-row study *(added in the T3.6 fix)*

### Full-text evidence (cards D047 and D046, co-signed, read in full)

- Entry: presolve can decide between intractable and solvable; few publications for its importance; the CPLEX feature studies (with him) ranked presolve and cuts first [D047 pp. 3–4; D046 pp. 1–2]. Authors alphabetical, no division of labour stated [D046 p. 1; D047 p. 3].
- Scope: the 2014 paper narrows to the multi-row reductions [D046 p. 2]; the 2016 report covers all of Gurobi 6.5's presolve, node presolve included, in six classes [D047 pp. 4, 67].
- Limits that keep each reduction cheap and safe: "Thus, we use a work limit to terminate the algorithm prematurely if it turns out to be too expensive for a given problem instance." [D046 p. 7]; multiplier caps [D046 p. 7]; propagation guards [D047 p. 11]; probing work in touched non-zeros with a success-scaled limit [D047 p. 49]; local probing gated by its work ratio and success ratio [D047 p. 66]; component sub-MIPs solved without presolve so that uncrushed solutions stay within tolerance [D047 p. 54].
- Protocol: the release default as reference, a reduction disabled in the master solve only and kept in sub-MIPs [D047 pp. 4–5]; the whole, then the class, then each member [D046 pp. 11–15; D047 p. 8]; brackets by the slower run, ±10% counts, shifted geometric means with shift 1, an affected subset [D046 pp. 10–12; D047 pp. 5–6]; "Instead, removing the dependent equations leads to larger search trees." [D046 p. 13]; one surprising win rerun and found to be performance variability [D047 p. 40].
- Defaults set by the measurement: multi-row redundancy checks off as not worth their cost [D046 p. 12]; dependent-equation removal off because it grows the tree [D046 pp. 12–13]; one component on at ×1.00 [D047 p. 14].
- Limits: single runs; a set conditioned on Gurobi having solved each model, its bias direction not printed [D047 p. 5]; the journal version PRE20 read by abstract only [D048].
- Reception: SCIP 10's re-implementation of one reduction came out roughly neutral on MIPLIB 2017, not a replication (arXiv:2511.18580; 05 C7).

### Added in the T3.6 fix

A new SKILL.md anatomy in place of the BEND anatomy (moved [here](#anatomy-bend)): the usefulness review asked for the team's MIP evaluation template, whose parts were spread over Method 6, H5, H9, H10, Workflows C and D and the catalog (EP7, EP11, DM2). Rows condensed from the evidence above.

<a id="anti-patterns"></a>

## Research anti-patterns

### Added in T3.6

- Sources on cards: GLP25 [12:35]–[14:02] → [T007 12:35–14:02]; CC25 pp. 1, 3 and HYB26 p. 3 → [D051 pp. 1, 3; D053 p. 3]; CC25 p. 7 → [D051 p. 7]; HYB26 p. 12 → [D053 p. 12]; IJCAI89 pp. 200, 205 → [D001 pp. 2, 7] + [D003 TR p. 12]; PAT06 background, FOR21 → [D058 pp. 8–9; T006 34:01–34:58]; PAR20 → [T004 3:26–4:52].
- New row: *Timing the algorithm, not the path to what the user acts on*, with "It's simplex versus Barrier with some simplex." [T001 30:36] and [H001 p. 18] (08 §2 Method 5; §5 A; catalog EP9), pointing to Method 5 step 5.
- Fixed after the review: row 9 gains an independent card, a basic solution as LP's deliverable [D051 pp. 3–4] (CC25 on why a basis matters: reoptimization, sparsity, conciseness).

### Before T3.6 (moved verbatim)

**Research Anti-patterns**

| Anti-pattern | His reason (source) | Alternative |
|---|---|---|
| Newest GPU against old CPUs | The alternatives deserve the best hardware too (GLP25 [12:35]–[14:02]) | M1 step 2 |
| Speed at unequal accuracy; accuracy on the presolved model | Not like for like (CC25 pp. 1, 3; HYB26 p. 3) | M5 |
| A win over a baseline the default already beats | Not practical impact (CC25 p. 7) | M1 step 3 |
| Anecdotes as a general advantage | No significant broad-set advantage (HYB26 p. 12) | H3 |
| Parallel speedups over slow codes or machines | IJCAI89 pp. 200, 205; PAN96 | M1 step 2 |
| Domain-dependent procedures as general methods | They break when the problem changes (PAT06 background; FOR21) | M4 |
| Highly non-deterministic algorithms in a product (team rule he stated) | More trouble than they are worth (PAR20, captions) | H1 |
| Judging a method only in its own class | A Bixby–Rothberg remark applied by Achterberg and Raack (DOI 10.1007/s12532-010-0015-3; observed) | M6 step 4 |

<a id="trajectory"></a>

## Research trajectory

### Full-text evidence (08 §8, §3.2 items 12 and 18, §9, copied)

**8. Trajectory as seen in the full texts**

| Period | Cards (full or partial) | Topics | Representative texts |
|---|---|---|---|
| 1989–93 | 13 (9) | parallel AI; sparse Cholesky on workstations and shared-memory machines; cache blocking; the thesis | D001, D002, D003, D004, D005, D007, D008, D009, D012 |
| 1994–98 | 18 (7) | distributed-memory Cholesky (Intel); DSM architecture; orderings (BEND, AMF, local fill); parallel CPLEX barrier; Held–Karp; stochastic-programming orderings | D022, D025, D028, D029, D030, D032; abstracts D014/D027, D026, D031 |
| 1999–2003 | 5 (3) | out-of-core factorization; the CPLEX 6.5 release; RINS application; the DSM journal version | D035, D037, D038; abstract D033 |
| 2004–08 | 6 (2) | MIP progress reports; RINS; polishing; the conflict refiner (filed 2006–07) | D058, D059; abstracts D039, D040, D042; metadata D041 |
| 2009–13 | 3 (2) | parallel LP and MIP at Gurobi | H001, T001 |
| 2014–18 | 3 (3) | crossover basis selection; presolve | D045, D046, D047 |
| 2019–23 | 9 (7) | interviews and webinars; power-grid unit commitment | T002–T006, D050, D057 |
| 2024–26 | 6 (6) | PDHG inside LP and MIP | D051–D055, T007 |

- **Turns.** (1) 1989: parallel AI ends with "a major new insight is needed" [D001 p. 7]; from 1989 sparse factorization on workstations is the topic [D002]; the reason for the switch is not stated. (2) 1995–98: linear algebra meets LP: orderings measured on CPLEX's own matrices after presolve [D032 preprint pp. 3–4], the parallel CPLEX barrier [D026], and his own account that LP and MIP are heavy users of linear algebra [T002 16:56–17:54]. (3) 1998–2000: LP to MIP inside CPLEX [D035]. (4) 2006–07: MIP heuristics and diagnosis as inventions [D058; D059]. (5) 2025: back to LP engines (PDHG, GPUs), with MIP entering through heuristics [D051–D055; T007].
- **Constant across all periods.** The best existing code on current hardware as the reference [D001 p. 2; D030 preprint pp. 10–11; D051 pp. 6–8]; a ceiling and the residual chased to the machine resource [D008 TR pp. 4, 20; T007 17:07–25:23]; received verdicts re-opened when their conditions change (§5 E); new methods hybridised with the incumbent (§5 C); costs and losses printed (§2.7 taste mark 2).
- **What changed.** The test-set rule written before the runs from 1997 [D029 p. 6], a declared set bias only in 2025 [D051 p. 8]; per-instance choices by structure or model (1990–92), trial windows (2000), work budgets (2014–16), races (2013–25) (§2 M6); the summary statistic from harmonic means to shifted geometric means (§2.7 H10); co-signed work to sole authorship in 2025–26; seeds absent from his own papers, present in the team's protocol (§2.7 Inner Tensions).
- **Topics he does not write on.** Branching rules, cut selection and in-tree conflict analysis appear only in co-signed descriptions or talk explanations (§3.2 item 4).

12. **Research Trajectory.** Missing: the computer-architecture strand with Stanford's DASH and FLASH group (1993 working sets, 1994 communication modelling, the 1995 DSM report that thanks him for help with its methodology, its 2003 journal version) [D011; D016; D022 p. 17; D038 pp. 1, 19]; the SGI-era collaborations outside linear algebra (the Held–Karp bound with Johnson and McGeoch [D025]; orderings for multistage stochastic programs [D028]); the conflict refiner, which the patent says is embodied in CPLEX 10.0 [D059 p. 13]; the 2014 crossover basis selection shipped in Gurobi 5.5 [D045 p. 31]; the power-grid line 2019–22 [D049; D050; D057].
18. Not resolved and not changed: Bixby ties his joining CPLEX to the 6.5 work of 1998 [T005 5:31–6:08] where team.json says 1997; his remark that the 2025 work is probably his only foray beyond modest parallelism [T007 59:09–59:34] against his distributed-memory record of 1993–1997.

**9. Collaboration pattern**

| Period | Coauthors (cards) | His position |
|---|---|---|
| 1989–93, Stanford | Anoop Gupta (13 works: D001–D003, D005–D008, D010–D013, D016, D021); Lam and Wolf (D004); Ng and Peyton (D007); Singh (D011) | first author with Gupta; alphabetical with Lam and Wolf; sole author of the thesis, advised by Gupta [D009 p. 6] |
| 1993–99, Intel and SGI | Schreiber (4: three 1994–95 papers on distributed sparse Cholesky and the out-of-core paper D033); Singh (D016, D022, D038), with Hennessy, Holt and Heinrich on D022 and D038; Hendrickson (D029, D030, D032); Pothen, Simon, Wang (D017); Eisenstat (D031); Lustig (D026); Johnson and McGeoch (D025); Berger, Mulvey, Vanderbei (D028); McCalpin (D034) | first author on D032; second on D029/D030; second to fifth in the architecture papers, thanked for help with the methodology of one [D022 p. 17]; sole author on D014/D027 and D024 |
| 2000–07, CPLEX | Bixby, Fenelon, Gu, Wunderling (D035, D039); Danna and Le Pape (D037, D040); Bixby (D041); Wunderling (D059) | alphabetical team papers; second of three behind Danna; sole author of polishing (D042) and sole inventor (D058) |
| 2008–24, Gurobi | Bixby and Gu (D044, D045, D046, D047, D048; T005); Achterberg and Weninger (D046, D047, D048); Maes (D045); Pan, Holzer, Chen (D049, D050, D057), with Veeramany (D049, D057) and Ma (D049) | alphabetical team papers; fourth author or inventor in each power-grid work; talks alone |
| 2025–26 | none; pre-readers thanked: Achterberg, Lu, Luce, Torres Sanchez [D051 p. 10]; Lu, Torres Sanchez [D053 p. 13]; Dutton [D054 p. 19]; Kempke and Lahrs for draft feedback, Maes for the valid-bound reminder [D055 p. 19] | sole author of all five |

The pattern: a long first-author apprenticeship with one advisor, a decade of short collaborations with specialists in each neighbouring field (orderings, architecture, experimental algorithmics, stochastic programming), then two company teams with stable partners (Bixby and Gu since 1997–98; Achterberg since the Gurobi presolve work), and finally sole authorship with named pre-readers from both his company and the academic PDHG school.

### Added in T3.6

- Rows: 1989–1992 + advisor [D009 p. 6] and the 1989 negative [D001 p. 7] (reason for the switch not stated); 1993–1997 + the DASH/FLASH strand [D022 p. 17] and the Held–Karp and stochastic-programming collaborations [D025; D028], the trigger on its card [T002 16:56–17:54] (OPX19 [17:20]–[17:36]); 1997–2005 + the conflict refiner [D059 p. 13] and the cards of RINS's companion and the polishing patent [D037; D058]; 2008–2024 + the crossover basis selection shipped in Gurobi 5.5 [D045 p. 31] (a colleague's slides) and the power-grid line [D049; D050; D057].
- The paragraph *Across the full texts* condenses 08 §8 (constant and changed).
- Left here: the 1995–98 turn into LP through CPLEX's own matrices [D032 preprint pp. 3–4]; the 2003 DSM journal version [D038 pp. 1, 19]; 08 §9's collaboration pattern; the unresolved dates (PhD 1992 or 1993, joining CPLEX 1997 or 1998, the "only foray" remark) are in the Honest Boundary.
- Fixed after the review: the 1993–1997 row reads *one thanking him for help with its methodology* [D022 p. 17] instead of *one crediting its methodology to him*; the copied 08 lines above say the same.

### Before T3.6 (moved verbatim)

**Research Trajectory**

| Period | Direction | Trigger | Representative work |
|---|---|---|---|
| 1989–1992 | Parallel AI, then sparse Cholesky for caches and multiprocessors (Stanford) | None stated (*inferred*: limited speedups in parallel AI) | IJCAI89; TOMS91; THESIS92 |
| 1993–1997 | Distributed-memory Cholesky (Intel); orderings, out-of-core factorization, parallel barrier for CPLEX (SGI) | LP and MIP as heavy users of linear algebra (OPX19 [17:20]–[17:36], captions) | SISC94; PAN96; ORL96; SIMAX98; SISC98; OOC99 |
| 1997–2005 | CPLEX R&D: the 6.5 MIP rebuild, RINS, polishing | MIP theory barely in commercial codes (GAP00 p. 2) | GAP00; RINS05; POL07 |
| about 2006–2008 | ILOG's FPO product, off CPLEX (LUS08; ACH23 [40:04]–[40:21]) | — | — |
| 2008–2024 | Gurobi executive; presolve study, NoRel, power-grid feasibility work (DOI 10.1109/TPWRS.2020.3005407) | A new solver | PRE20 |
| 2025–2026 | Sole-author PDHG papers inside LP and MIP | GPU first-order LP | CC25; BPC25; HYB26; EAR26; MIPH26 |

**Latest**
- 2026: HYB26 (March), EAR26 (April), MIPH26 (July; v2 September); INFORMS Test of Time Paper Award for polishing (PR26, June); Gurobi 14.0 ships concurrent crossover and a PDHG-based MIP heuristic (G14, 17 November; company release). No talk found after March 2025.

<a id="lineage"></a>

## Academic lineage

### Full-text evidence (08 §3.2 item 11, copied)

11. **Academic Lineage.** *Advisor inferred from co-authorship*: the thesis names Anoop Gupta as principal advisor, with John Hennessy and Gene Golub on the reading committee [D009 p. 6].

### Added in T3.6

*Advisor inferred from co-authorship* → *principal advisor Gupta; reading committee Hennessy and Golub [D009 p. 6]*; collaborators + *Singh and the DASH/FLASH architects* [D022; D038] and *Berger, Mulvey, Vanderbei* [D028] (08 §9); the pre-readers on their card [D051 p. 10].

### Before T3.6 (moved verbatim)

**Academic Lineage**

Anoop Gupta's group at Stanford (advisor *inferred* from co-authorship) → collaborators Schreiber; Hendrickson, Eisenstat; Lustig; D. S. Johnson, McGeoch; at CPLEX Bixby, Gu, Fenelon, Wunderling, Danna, Le Pape → Gurobi: Gu, Bixby, Achterberg, Weninger. No students on record. Influence: RINS, NoRel, the Achterberg–Raack design rule; polishing paralleled by Berthold's independently developed crossover (05 §1.2); 2025–26 pre-readers include Achterberg and Haihao Lu, whose survey with Yang credits his feedback (arXiv:2506.02174; 04 E19). Full map: [04 mentorship](04-mentorship.md).

<a id="inner-tensions"></a>

## Inner tensions

### Full-text evidence (08 §2.7 and §3.2 item 13, copied)

- **Inner Tensions.** Noise: the co-signed 2016 report re-runs one surprising win and finds it variability [D047 p. 40], and Achterberg describes a team protocol of five seeds for 0.5% effects [T005 19:05–20:04] (observed), while his talks and sole-author papers give single figures [T001 35:18–35:28, 48:39–49:27; D051 p. 6; D055 p. 14]; the tension is between his own record and the team's protocol. Sceptic and builder: PDHG a welcome entrant that sometimes wins and sometimes loses [T007 51:28–53:42]. Accuracy: [T007 37:20, 40:18–40:36] confirmed.
13. **Inner Tension (noise).** Precision of §2.7: controlled once in co-signed work and in the team protocol, not in his own papers [D047 p. 40; T005 19:05–20:04].

### Added in T3.6

- Which evidence counts: CC25 p. 7, HYB26 p. 12, MIPH26 pp. 2, 15 → [D051 p. 7; D053 p. 12; D055 pp. 2, 15].
- Noise: precision of 08 §3.2 item 13: the co-signed rerun [D047 p. 40] and the team protocol [T005 19:05–20:04] (observed) set against his own single figures [H001 p. 29; T001 35:18–35:28; D051 p. 6].
- Defaults against tuning: [D035 pp. 3, 12–13; T004 45:22–45:37]; CLIP19 kept.
- Sceptic and builder: [T007 1:00:40; D053 p. 12]; the 08 line *PDHG a welcome entrant that sometimes wins and sometimes loses [T007 51:28–53:42]* left here.
- Accuracy: [T007 40:18–40:36; D055 p. 14; D054 p. 18] (confirmed by 08 §2.7).
- Failures reported: [D053 pp. 9, 12].
- Fixed after the review: the keys PAR20 and MIPH26 abstract → [T004 39:54] and [D055 p. 1]; the 2013 seed strategy → [T001 47:52–49:05]; CLIP19 kept as a key (no card). The copied 08 line above now cites [D047 p. 40] only; one page is held back ([Held back](#held-back)).

### Before T3.6 (moved verbatim)

**Inner Tensions**

- **Which evidence counts**: broad sets for PDHG, anecdotes discounted (CC25 p. 7; HYB26 p. 12); per-model frontiers and an airline customer for heuristics (MIPH26 pp. 2, 15).
- **Noise stated, exploited, not controlled**: one seed turned 509 s into 23 s (SIM13), yet his 2025–26 papers use no seeds; seeds were his best concurrent strategy in 2013, concurrent MIP disappointed in 2020 (PAR20).
- **Defaults against tuning**: self-switching defaults as the product's value (GAP00 pp. 3, 12–13; CLIP19), routine tuning by support (PAR20 [45:37]).
- **Sceptic and builder**: GPUs for general MIP will be hard and PDHG shows no broad advantage (GLP25 [1:00:40]; HYB26 p. 12), yet a GPU PDHG root heuristic often finds good solutions faster (MIPH26 abstract).
- **How much accuracy users need**: his gut says tighter tolerances (GLP25 [40:18]), yet the MIP-heuristic loss from lower accuracy is modest (MIPH26 p. 14) and the question is open (EAR26 p. 18).
- **Failures reported, a reversal unexplained**: losses printed (HYB26), the MIPH26 v1-to-v2 reversal not explained.
- **Fairness demanded, evidence closed**: proprietary sets and unreleased code cannot be rerun ([05 P1, C14, C16](05-peer-critique.md)); he reports the public set too.

<a id="mentor-voice"></a>

## Mentor Voice

### Full-text evidence (08 §2.7 and §3.2 item 9, copied)

- **Mentor Voice.** Precision: he supplies the customer share (zero) when quantum computing is raised; in the captions the share question may have come from others [T002 45:26–45:54]. Add: declines to make up a number [T002 9:51]; hands a modelling question to the interviewer [T002 52:58–53:27]; keeps regularities apart from guarantees in short empirical answers [T001 33:26–33:34]; voices the listener's question and answers it with a table [T004 18:57–19:10, 21:51].
9. **Mentor Voice.** *Asks for the customer share before taking a trend seriously*: he supplies the share [T002 45:26–45:54].

### Added in T3.6

*asks for the customer share before taking a trend seriously (OPX19 [45:40])* → *supplies the customer share (zero) when a trend is raised [T002 45:26–45:54]* (08 §3.2 item 9); added: declines to make up a number [T002 9:51], keeps regularities apart from guarantees [T001 33:26–33:34], voices the listener's question and answers it with a table [T004 18:57–19:10, 21:51]; the other features on their cards [T007 59:09–59:34; D053 p. 12; T007 49:17]. Left here: hands a modelling question to the interviewer [T002 52:58–53:27].

### Before T3.6 (moved verbatim)

**Mentor Voice**

Documented features only (talks and papers): asks for the customer share before taking a trend seriously (OPX19 [45:40]); gives plain verdicts on his own failed variants (HYB26 p. 12); declines to opine past his evidence (GLP25 [59:09]–[59:34]); thinks aloud in talks before writing the paper (GLP25 [49:17] → CC25). No students and no supervision style on record.

<a id="roundtable-card"></a>

## Roundtable Card

### Added in T3.6

- Likely disagreements: source keys → cards (GAP00 pp. 13–16 = [D035 pp. 13–16]; CC25 pp. 6–8 = [D051 pp. 6–8]; MIPH26 p. 2 = [D055 p. 2]; SIM13 = [H001 p. 27]; PAR20 = [T004 31:46–32:16]; PRE20 = [D047 p. 5]); the disagreements themselves unchanged (still inferred from methods, none documented).
- Blind spots: *designing cuts, branching rules, conflict analysis, symmetry handling* → *no design method of his own for cuts, branching rules, conflict analysis or symmetry (co-signed descriptions only)* (08 §3.2 item 4); *no seeds in 2025–26* → *no seeds in his own papers* (08 §3.2 item 13); *RINS and polishing protocols unread* → *RINS05 and POL07 evaluations unread* (08 §3.2 items 6, 8).
- Fixed after the review: Default recommendation *race spare cores deterministically* → *race spare cores, deterministically unless determinism's measured price says otherwise (H1)* [T004 3:54–4:52, 18:57–19:43]; Blind spots + *or talk remarks* [D047 p. 65; T001 40:30–45:17; T004 31:46–32:16].

### Before T3.6 (moved verbatim)

**Roundtable Card**

- **Lens (one line)**: Bound the payoff before building; then beat what the user can already run, at equal accuracy on current hardware, on a set chosen for the question, inside the general solver.
- **Leads when**: a new LP engine or GPU path enters the MIP solver; a primal heuristic is designed or judged; a component seeks default status; a speedup claim needs auditing; spare cores need a use; a project needs scoping.
- **First questions asked**: What would the user run without it? What share of time or incumbents sits in the changed phase? Equal tolerances, on the original model? Set rule and bias? Inside existing components? Per-model switch-off? Cost?
- **Default recommendation**: profile by phase, compute the ceiling; build inside the solver with a per-model trial window; test against the full default on current hardware at equal accuracy, on a set with written rule and bias plus a public set; print costs and losses; race spare cores deterministically.
- **Will push back on**: weak or old baselines; newest GPU against old CPUs; unequal tolerances; anecdotes as general wins; unwritten set rules; parallel claims without an Amdahl bound; problem-specific defaults; gains without costs.
- **Likely disagreements** (inferred from methods; no dispute documented; recheck once the other members are distilled):
  - *Achterberg (guest)*: static matrix detector (DOI 10.1007/s12532-010-0015-3) against per-model trial windows (GAP00 pp. 13–16); seeds against seedless 2025–26 papers; sets fixed outside the code against sets chosen by the question (CC25 pp. 6–8).
  - *Berthold*: a dedicated heuristic measure (DOI 10.1016/j.orl.2013.08.007, not read) against per-model frontiers (MIPH26 p. 2).
  - *Perregaard*: near-linear Xpress scaling (DOI 10.1080/10556788.2017.1333612, abstract) against modest MIP speedups (SIM13); test: same-release speedup per node bracket. Cut strength (DOI 10.1007/s10107-002-0317-y, not read) against payoff and switch-off.
  - *Gamrath*: strong branching sharpened by propagation (DOI 10.1007/s13675-014-0021-8) against root work (PAR20); open-solver presolve study (DOI 10.1007/s12532-015-0083-5) against internal knock-outs (PRE20).
- **Blind spots**: designing cuts, branching rules, conflict analysis, symmetry handling; no seeds in 2025–26; proprietary sets; improvement heuristics need an incumbent; LP-centred recent work; RINS and polishing protocols unread; closed code.

<a id="honest-boundary"></a>

## Honest Boundary

**Increment on 2026-12-12.** Coverage now includes one embedded personal retrospective [X001 pp. 2–3], read online via both the publisher PDF and HTML. The 58 non-recording entries include 31 full and two partial readings. The remaining 19 abstracts, five metadata-only entries, one skip, seven captioned recordings and 114 quotes are unchanged. The earlier gap about the origin of polishing is narrowed, while the attribution of the initial RINS idea is still open. Historical counts and gap decisions below describe the earlier pass.


### Full-text evidence (08 §1 and §11, copied)

**1. Coverage**

| Item | Count | Source |
|---|---|---|
| Card entries | 63 in 12 batch files: round 1 b01 (1), c01–c05 (22), s01–s02 (9), t01–t03 (7); round 2 a2-01 (24) | digests; 07 |
| Read level | full 37 (30 written works and the 7 talks) · partial 2 (an unfinished draft, D028; a patent application read without most drawing sheets and later claims, D057) · abstract 19 · metadata 5 | digests |
| Works with a card | 63 of the 64 INDEX rows; the one without is D019, an ISMP 1994 abstract with Role = skip | INDEX.md after `mark_read_from_cards.py` (carded 37, skimmed 2, abstract 19, metadata 5, — 1) |
| Coverage row (`team_status.py`) | 0 Scholar rows · 57 distinct works indexed · 32 open full texts · 30 read in full · 2 in part · 19 abstract only · 5 metadata only · 1 skipped · 0 book material · 7 / 7 talks carded · 114 quotes verified | 07 |
| Quote gate (2026-12-05) | 114 quotes: 113 exact, 1 equal up to spacing or symbols, 0 not found, no time problem | `verify_card_quotes.py` |
| Open texts | all 39 files with text (32 works, 7 caption transcripts) have a full or partial card | INDEX.md |
| Method links | 194 link entries on 48 cards (156 to Methods 1–6): all 39 full or partial cards and 9 abstract cards (D011, D016, D023, D026, D027, D033, D040, D042, D049). The digests of c03, t01, t02 also link heuristics, misreadings and taste marks; the other batches name heuristics in card prose, counted in §2.7 | digests |
| Pool material | 81 new-pattern-candidate entries on 38 cards; 231 proof-device entries (204 on full or partial cards); 215 transferable-technique entries (202 on full or partial cards) | digests |
| Full or partial cards by period (digest year) | 1989–94: 10 · 1995–99: 6 · 2000–04: 3 · 2005–09: 0 · 2010–14: 6 · 2015–19: 4 · 2020–24: 4 · 2025–26: 6 (the two ILOG patents count under their grant years 2012 and 2014; filed 2006–07) | digests |

**What the reading changes in scope.** SKILL.md was built from web research; of his own texts it had read in full the five preprints of 2025–26, the 1989 IJCAI paper, the 1992 Oak Ridge paper and pages of the 2000 CPLEX paper, the 2016 presolve report in part, and the rest by abstract. The cards now cover every open text: the Stanford reports and the thesis (1989–1992), the papers on shared- and distributed-memory factorization, the BEND orderings and the interior-point orderings, the DSM architecture study in both versions, the Held–Karp and stochastic-programming collaborations, the CPLEX 6.5 release study, the RINS application paper, the polishing and conflict-refiner patents, the 2013 slides, the 2014 crossover slides, both presolve reports, three power-grid patent documents and seven talks. RINS05, POL07, PROG04, BR07, ORL96 and the journal versions of the read reports stay at abstract or metadata level (§11).

**11. Open gaps**

- **Works without an open text.** RINS05 [D040]: its own protocol and dropped variants (the CPAIOR companion covers one application only [D037]). POL07 [D042]: polishing's computational evaluation; the patent has none, and which CPLEX release first shipped polishing stays unverified (that it shipped: later papers use it as a CPLEX switch, 05 §1.2). PROG04 and BR07 [D039; D041]: what the CPLEX feature studies measured and how. ORL96 [D026]: the parallel CPLEX barrier's baseline and set. SIMAX98 [D031] and OOC99 [D033]: test sets and protocols. PRE20 [D048]: differences from the read report. TOMS91, SISC94 and PAN96 are covered by their read report versions or not at all (PAN96 by abstract only [D027]).
- **MIPH26 v1.** Only v2 was read [D055]; the v1-to-v2 reversal in SKILL.md's anatomy is not checked by the cards.
- **Divisions of labour.** Unstated in every co-signed text except the few shares in the header; the CPLEX 6.5 components credited to him rest on Bixby's interview, not on the paper [D035].
- **Spoken evidence.** T002–T007 are automatic captions not checked against the audio; the T005 panel has one attributable turn of his.
- **Variability.** No seeds or repeats in his own papers; the team protocol is known only from Achterberg's account [T005 19:05–20:04].
- **Dates.** PhD 1992 or 1993 [D009 p. 5; D038 p. 19]; joining CPLEX in 1997 or 1998 [T005 5:31–6:08]; his "only foray" remark [T007 59:09–59:34] against the 1993–97 distributed-memory record.
- **Closed code.** Gurobi's and CPLEX's implementations are known only through team accounts and co-signed papers; current defaults are not inferable from these cards.

### Added in T3.6

- **Full-text coverage** (new first bullet): the coverage row of `team_status.py --coverage` (2026-12-05) and the open gaps of 08 §11 in one line each, with [D040; D042; D009; D028; D057].
- **Tacit gaps**: *the origins of RINS and polishing* kept; Bixby's attribution of RINS is in How to Use and the RINS anatomy [T005 37:11].
- **Unread full texts** (the earlier bullet *RINS, polishing, BR07, PROG04, ORL96, the thesis: protocols and dropped variants unknown*) folded into the coverage bullet: the thesis and the polishing patent are now read [D009; D058]; RINS05, POL07, BR07, PROG04 and ORL96 stay at abstract or metadata level [D040; D042; D041; D039; D026] (08 §3.2 item 8).
- **Closed code**: + the team account of Gurobi's barrier [T001 57:13–57:18] (08 §3.2 item 17; the second account, essentially the same barrier code for about 15 years [T007 26:21–27:21], left here).
- **Spoken evidence**: *seven talks exist only as automatic captions, some garbled; the 2020 panel has no speaker labels and only two passages are his* → six of the seven carded talks as automatic captions, two garbled figures [T007 35:41, 43:43] (08 §3.2 item 3), one attributable turn in the panel [T005 34:08–35:14] (08 header; card T005 treats a second reply as only probably his).
- **Field boundary**: rewritten from 08 §3.2 item 4 [D035 pp. 16–18; D047 pp. 46–48, 62–64; D059 pp. 7, 10–13]; it now says how to read *his record is silent* in Activation Rules (a hand edit of that line is proposed to the operator). The talk explanations [T001 41:43–45:17; H001 pp. 33–34] are left here.
- **Claimed but unverified**: ATE20 → [T005 34:08–35:56]; PAR20 [46:58] → [T004 46:42–49:47] (one model, one server, per 08 §10 item 5); HYB26 p. 7 → [D053 p. 7]; the other keys unchanged.
- **Unanswered critiques and contradictions**: + the unresolved dates [D009 p. 5; D038 p. 19; T005 5:31–6:08] (08 §3.2 items 16, 18).
- **Validation**: + *Not rerun after the deep reading.* **Research date**: 2026-12-05 (deep reading; web research 2026-12-04).
- **Corrections from the full texts** (new subsection): one line per correction, detail in [Corrections](#corrections).

### Fixed after the T3.6 review (2026-12-05)

- **Spoken evidence**: *two figures garbled [T007 35:41, 43:43]*, stated for all six caption-only talks → the garbled passages the cards flag: two GLP25 figures [T007 35:41, 43:43], a percentage in the 2019 fireside chat [T002 10:07–12:30] and passages of the 2020 panel [T005 20:58–22:12, 35:33–35:56]; the 2019 clip CLIP19 has no card.
- **Field boundary** + branching and cut selection: one co-signed sentence, probing statistics as a secondary branching criterion [D047 p. 65], and talk remarks [T001 40:30–45:17; T004 31:46–32:16]. The instruction to read *his record is silent* as *no design method of his own* stays until the operator hand-edits the Activation Rules line.
- **Claimed but unverified**, keys → cards: ATE20 → [T005 34:08–34:59] (his content inside the attributable turn); OPX19 [59:32]–[1:01:08] → [T002 59:47–1:01:23] (the card's time); SIM13 [46:30] → [T001 46:30–46:39].
- **Corrections from the full texts**: cut to the corrections that change advice (Method 1's set aside, Method 2's thresholds, Method 6's cut families, the field boundary, Heuristic 1's determinism, the spoken evidence); the list as first written is kept in [Corrections](#corrections).

### Before T3.6 (moved verbatim)

**Honest Boundary**

This skill is distilled from public information, with these limits:
- **Tacit gaps**: how he reads a phase profile or triages a slow model; how a release's 20–30 ideas are chosen; his part in CPLEX's off-site idea meetings (a main source of ideas, by Achterberg's account, 04 E11); the origins of RINS and polishing.
- **Unread full texts**: RINS, polishing, BR07, PROG04, ORL96, the thesis: protocols and dropped variants unknown.
- **Closed code**: Gurobi and CPLEX internals cannot be checked; his share of alphabetical team papers, who wrote Gurobi's barrier and when NoRel shipped are unknown.
- **Company-level events**: Gurobi's 2018 benchmark retraction, its 2020 GPU support article and its 2024 withdrawal from Mittelmann's benchmarks are company acts (05 E1–E3); his role is undocumented and none is his practice.
- **Spoken evidence**: seven talks exist only as automatic captions, some garbled; the 2020 panel has no speaker labels and only two passages are his.
- **Era and resources**: proprietary libraries of thousands of models, closed code with built-in switches, GH200 and cluster hardware, authority to ship defaults: the rules transfer, the test material does not.
- **Field boundary**: no record on cut design or selection (the CPLEX 6.5 cuts were Gu's, by Bixby's account, OPT101 p. 4), branching, conflict analysis, symmetry, MINLP or decomposition; recent work is LP-centred, bordering lp-team.
- **Claimed but unverified** (stated, no practice evidence; not methods): machine learning pays most on the solver decisions studied least (ATE20); throughput per server is the metric that matters (PAR20 [46:58]); expertise comes from exposure to many models (OPX19 [59:32]–[1:01:08]); users judge by largest violation and agreeing digits (HYB26 p. 7); Gurobi excludes highly non-deterministic algorithms (product practice, his role unseparated); no Gurobi version of 2009–2013 trailed the state of the art (SIM13 [46:30]; contested by Mittelmann's November 2011 table, EURO 2019 slide 16).
- **Unanswered critiques and contradictions**: no reply by him to any critique in [05](05-peer-critique.md); accounts of how long he led CPLEX disagree (04 C1); see also Inner Tensions.
- **Sealed items**: five items of his record are sealed for validation and absent here, with any method that would rest only on them.
- Validation 2026-12-04: sealed-item test 7 with the skill / 7 without (5 items; 2 points or less is a tie); task test 2 supported and 0 fabricated grounds with the skill; recorded in `FIDELITY.md`, which restates the sealed items: do not open it while this skill is used.
- **Research date**: 2026-12-04. He is living and active; work after Gurobi 14.0 (17 November 2026) is not covered. Re-run the research periodically (yearly, or after a new paper or talk) and update this skill.

<a id="corrections"></a>

## Corrections from the full texts

Every claim of the earlier SKILL.md that the full texts change, as 08 §3.2 lists it (copied below), and where SKILL.md now carries the change. The full texts win over web snippets and abstracts.

| 08 §3.2 item | Changed in SKILL.md |
|---|---|
| 1 SIM13 threshold | Method 2, ✗ variant and step 4; Corrections list |
| 2 IJCAI89 "7 or more" | Method 3, ✗ variant; Corrections list |
| 3 GLP25 times | Method 3 (Practice, ✗ variant, Limitations); Misreading 1; Honest Boundary (spoken evidence) |
| 4 Field boundary | How to Use (weak spots); Roundtable Card (blind spots); Honest Boundary (field boundary, with how to read Activation Rules) |
| 5 Ghosh on RINS's comparison | Method 1 (✗ variant, Limitations) |
| 6 RINS and polishing anatomy | the anatomy's Origin, Minimum evidence and Abandoned paths rows |
| 7 Incumbent needed | Method 4 (✗ variant, Limitations) |
| 8 Unread full texts | Honest Boundary (coverage); Method 4 Limitations |
| 9 Mentor Voice | Mentor Voice; warning sign 2 |
| 10 Misreading 3 | Misreading 3 |
| 11 Academic Lineage | How to Use (who and what); Academic Lineage; trajectory |
| 12 Research Trajectory | trajectory rows |
| 13 Inner Tension (noise) | Inner Tensions; Roundtable Card; warning sign 3 |
| 14 Method 6, practice | Method 6, ⚠ variant |
| 15 Method 5, evidence | Method 5, ✗ variant |
| 16 PhD year | How to Use keeps 1992; Honest Boundary lists both dates |
| 17 Closed code, barrier | Honest Boundary (closed code) |
| 18 Not resolved | Honest Boundary (dates) |
| §3.1 D057 contradiction | Method 1 (✗ variant, Limitations) |
| §2 Method 3 say–do split | Method 3 Say–do and Limitations; Corrections list |

(*Corrections list* in this table means the list as first written in T3.6, kept below; since the review SKILL.md's list keeps only the corrections that change advice.)

**Corrections made after the T3.6 review (2026-12-05)**

| Claim | Correction | Where |
|---|---|---|
| Method 1, Different from standard practice: *a set where the default already wins is disqualified, not reported* | Reported as context, set aside as evidence of practical impact: CC25 prints the public-set gains, then discounts the set [D051 pp. 6–7] | Method 1; Corrections list |
| Method 6, Different from standard practice: *each component carries its own per-model switch-off*; the 2000 anatomy's *each switching itself off where it does not pay* | In the CPLEX 6.5 paper a switch-off rule only for node presolve [D035 p. 15]; the heuristics are raced at the root and the six cut families keep their own defaults [D035 p. 16]. Until 2026-12-21 this row, 08 and its copies here gave the heuristics a switch-off rule too, and the claim audit of 2026-12-05 passed that wording (10, k = 19, and k = 6 in its reason) | Method 6; the 2000 anatomy; Workflow D checkpoint (*inferred* for cut families); Corrections list |
| Heuristic 1 read as determinism without exception | Once priced, the LP default stays a mildly non-deterministic race; only highly non-deterministic algorithms are kept out [T004 3:54–4:52, 18:57–19:43] | H1; Workflow B step 3; Roundtable Card; Corrections list |
| Voices, Method 3 and Trajectory: the 1995 DSM study *credits its methodology to him* | Its acknowledgements thank him for help with the methodology; he is fourth of its five authors [D022 pp. 1, 17] | How to Use; Method 3; Trajectory; catalog EP12; 08 and its copies here; 06 |
| Honest Boundary: two garbled figures for six caption-only talks; earlier *only two passages are his* | Garbled passages in three talks [T007 35:41, 43:43; T002 10:07–12:30; T005 20:58–22:12, 35:33–35:56]; one attributable turn [T005 34:08–35:14] | Honest Boundary; Corrections list |
| Field boundary silent on branching and cut selection | One co-signed sentence [D047 p. 65] and talk remarks [T001 40:30–45:17; T004 31:46–32:16]; no design method of his own | How to Use; Honest Boundary; Roundtable Card |
| 08's pre-readers of MIPH26: Kempke, Lahrs, Maes | Kempke and Lahrs for draft feedback; Maes for the reminder that noisy duals give valid bounds [D055 p. 19] | 08 §9 and its copies here and in 06; catalog PD12 |

**SKILL.md's Corrections list as first written in T3.6 (moved here verbatim; its link re-pointed)**

One line each; detail in the [ledger](#corrections).
- Method 2: the 2013 win count reverses with the threshold, the geometric mean does not [H001 pp. 18–19].
- Method 3: IJCAI89's "7 or more" is a lock-share ceiling [D001 p. 5]; GLP25's cost model [T007 7:45–11:23] and set bias [T007 11:23–12:22] are legible; the release studies attribute after building [D046 pp. 11–15].
- Field boundary: co-signed records on cuts, conflicts and symmetry exist [D035 pp. 16–18; D047 pp. 62–64; D059 pp. 10–13].
- Methods 1 and 4: the RINS companion strengthened its rival [D037 p. 6]; he states the incumbent precondition himself [D058 p. 7].
- Method 1: a weak contradiction in a co-invented patent application [D057 pp. 37–38].
- RINS and polishing anatomy: the protocol from the companion [D037 pp. 6–10]; the abandoned paths are others' [D058 pp. 8–9]; Bixby's attribution [T005 37:11].
- Methods 5 and 6: accuracy on the original model in print from 2016 [D047 p. 54]; switch-off rules only for node presolve and heuristics [D035 p. 16] *[corrected 2026-12-21: in the CPLEX 6.5 paper only for node presolve; the heuristics are raced at the root]*.
- Unread texts: the thesis and the polishing patent are now read [D009; D058]. Mentor Voice: he supplies the customer share [T002 45:26–45:54]. Misreading 3: *none below about 1,000 nodes* comes from the talk [T001 35:05–36:29].
- Lineage and trajectory: Gupta is the named advisor [D009 p. 6]; the DSM strand, the conflict refiner and other strands were missing [D022 p. 17; D059 p. 13].
- Inner Tensions: variability is controlled in co-signed work, not in his own papers [D047 p. 40].

**08 §3.2 (copied)**

**3.2 Claims of SKILL.md that the full texts change (full texts win over web snippets and abstracts)**

1. **Method 2, practice (SIM13 threshold).** The skill says raising the threshold *changes which algorithm looks better*. The slides show the win count reversing (dual 541 against barrier 483 above 0.01 s; 121 against 207 above 1 s) while the geometric mean favours barrier at all three thresholds (0.95, 0.70, 0.49) [H001 pp. 18–19]; the talk says the same [T001 21:33–24:38]. Change: *the win count reverses; the geometric mean favours barrier at every threshold, from 5% to about twofold*.
2. **Method 3, practice (IJCAI89).** *Lock-time predictions of 7x or more*: the paper gives the ceiling as "7 or more" from the lock share, without its arithmetic, against measured 3.9, 1.6 and 6.5 [D001 p. 5]. Change: say *a ceiling from the lock share* rather than a prediction per program.
3. **Method 3 and Method 2, stated (GLP25 times).** The per-model cost model runs [T007 7:45–11:23] (4:48 is the list of barrier steps), and its numbers (about 100 barrier and about 10,000 PDHG iterations, 2,576 models) are legible in the captions; garbled are a runtime at 43:43 and an exponent at 35:41. The set-bias statement sits at [T007 11:23–12:22], not 10:03–12:00. Change the times and narrow the limitation *the 2025 numbers rest on garbled captions* to those two passages.
4. **Field boundary and blind spots** (Activation Rules, Honest Boundary, Roundtable Card). The skill says his record is silent on cut design, conflict analysis and symmetry. The full texts hold co-signed records: six cut families in CPLEX 6.5 with separation details and the argument for taking Gomory cuts back [D035 pp. 16–18] *[narrowed]*; Gurobi 6.5's conflict analysis (Farkas proofs in a pool of 100) and its symmetry handling (symmetric aggregation, orbital fixing) [D047 pp. 46–48, 62–64]; conflict refinement for infeasible MIPs as co-inventor [D059 pp. 7, 10–13]; his own talk explanations of clique cuts and symmetry detection at the root [T001 41:43–45:17; H001 pp. 33–34]. Change: *co-signed descriptions exist; no design method of his own for these components is documented*; the hand-offs stay.
5. **Method 4, limitation (Ghosh on RINS's comparison).** The CPAIOR companion says the authors re-implemented local branching and found their version consistently better than the original [D037 p. 6], i.e. the rival was strengthened. Change: add this beside Ghosh's account (05 §1.1), which stays an outside view.
6. **Signature Work Anatomy, RINS and polishing.** *Minimum evidence: Unknown (full texts unread)*: the companion gives the application protocol (every 100 nodes, node limit 1,000, default CPLEX and local branching as baselines, losses on easy instances printed) [D037 pp. 6–10]; RINS05's own evaluation stays unread [D040]. *Abandoned paths. Polishing: domain-dependent fixing, bit-string genetic algorithms*: these are others' approaches that the patent rejects [D058 pp. 8–9], not paths of his own. *Origin: whose idea is unknown*: Bixby says he played a major role [T005 37:11] (observed).
7. **Method 4, limitation (incumbent needed).** Listed as others' critique; he states it himself in the patent [D058 p. 7].
8. **Honest Boundary, unread full texts.** The thesis is now read at chapter level [D009] and the polishing patent in full [D058]; RINS05, POL07, BR07, PROG04 and ORL96 remain abstract or metadata level [D040; D042; D041; D039; D026].
9. **Mentor Voice.** *Asks for the customer share before taking a trend seriously*: he supplies the share [T002 45:26–45:54].
10. **Common Misreading 3.** *None below about 1,000 nodes* comes from the talk [T001 35:05–36:29]; cite it there.
11. **Academic Lineage.** *Advisor inferred from co-authorship*: the thesis names Anoop Gupta as principal advisor, with John Hennessy and Gene Golub on the reading committee [D009 p. 6].
12. **Research Trajectory.** Missing: the computer-architecture strand with Stanford's DASH and FLASH group (1993 working sets, 1994 communication modelling, the 1995 DSM report that thanks him for help with its methodology, its 2003 journal version) [D011; D016; D022 p. 17; D038 pp. 1, 19]; the SGI-era collaborations outside linear algebra (the Held–Karp bound with Johnson and McGeoch [D025]; orderings for multistage stochastic programs [D028]); the conflict refiner, which the patent says is embodied in CPLEX 10.0 [D059 p. 13]; the 2014 crossover basis selection shipped in Gurobi 5.5 [D045 p. 31]; the power-grid line 2019–22 [D049; D050; D057].
13. **Inner Tension (noise).** Precision of §2.7: controlled once in co-signed work and in the team protocol, not in his own papers [D047 p. 40; T005 19:05–20:04].
14. **Method 6, practice.** Add that a switch-off rule is written in the CPLEX 6.5 paper only for node presolve [D035 p. 15] and a root race only for the heuristics [D035 p. 16].
15. **Method 5, evidence.** The earliest written instance of accuracy on the original model is 2016, co-signed [D047 p. 54].
16. **Who and what (PhD year).** The thesis report is dated November 1992 [D009 p. 5]; the 2003 journal biography gives a 1993 PhD [D038 p. 19]. Not resolved (report date against conferral); keep 1992 and note the second date only if the year matters.
17. **Closed code, barrier.** *Who wrote Gurobi's barrier* is unknown; the team account is an in-house parallel sparse Cholesky [T001 57:13–57:18] and essentially the same barrier code for about 15 years [T007 26:21–27:21]. Authorship stays unknown.
18. Not resolved and not changed: Bixby ties his joining CPLEX to the 6.5 work of 1998 [T005 5:31–6:08] where team.json says 1997; his remark that the 2025 work is probably his only foray beyond modest parallelism [T007 59:09–59:34] against his distributed-memory record of 1993–1997.

<a id="promotions"></a>

## Promotions, new heuristics and the candidate pool

### Full-text evidence (08 §4, §5 intro and §6, copied)

**4. Promotions**

**None.** The skill keeps its six core methods. Eleven clusters reach three or more distinct works read in full or in part; none passes all four checks as a method distinct from the six. The one that comes closest (row 1) fails exclusivity only in part and is already Heuristic 7, which gains steps instead (§5 E).

| Cluster (merged by meaning) | Works read in full or part | 1 Recurrence | 2 Say–do | 3 Executable, non-standard | 4 Exclusivity | Result |
|---|---|---|---|---|---|---|
| 1. Re-open a received verdict by the conditions under which it formed | D003, D004, D005, D008, D009, D025, D030, D032, D035, D037, D051, D052, D053, T007 (14; abstract D031) | ✅ 1990–2026 | ✅ stated [D008 TR p. 18; T002 25:24–25:53; T007 29:12] and practised | ✅ list the old test's conditions and check each [D035 pp. 17–18; D053 pp. 1, 4; D051 p. 4] | ⚠ re-testing received wisdom is a habit of strong empirical researchers; the procedure is his | H7 widened with steps (§5 E) |
| 2. Bias the setup against your own claim and say which way it cuts | D002, D003, D022, D025, D030, D035, D038 (7) | ✅ 1989–2003; stated again 2025 | ✅ [D022 p. 3; D038 p. 3; D035 p. 9] (co-signed) and [T007 12:35–14:02] (his) | ✅ | ⚠ a classical a fortiori virtue, shared with the experimental-algorithmics and architecture groups he wrote with [D025; D022]; overlaps Method 1 step 2 and Method 2 step 3 | Method 2 step 3 widened (§5 B) |
| 3. Hybrid with the incumbent at a measured cut-off | D012, D029, D030, D032, D053, D055, T007 (7; abstract D033) | ✅ 1993–2026 | ✅ stated [T007 28:07–30:25] and practised | ✅ | ⚠ hybrids are common in numerical software; overlaps Method 4 step 2 | Method 4 step 2 widened (§5 C) |
| 4. Set each phase's stopping point by what the next phase needs | D051, D052, D053, D054, D055, T001, T007 (7) | ✅ four papers 2025–26, talks 2013 and 2025; analogues 1998 [D030 preprint p. 19; D032 preprint p. 6] | ✅ stated [T007 50:32–51:15; T001 30:48–31:51] and practised [D051 p. 5; D053 p. 8; D055 p. 13] | ✅ | ⚠ tuning a barrier tolerance before crossover is common; tuning per downstream consumer is less so | Method 5 new step (§5 A) |
| 5. Write what was measured, expected and believed apart | D002, D009, D012, D030, D032, D037, D038, D046, D047, D053, D054 (11) | ✅ 1989–2026 | ✗ practised, never stated as a rule | ✅ | ✗ good scientific writing | H6 widened (§5 D) |
| 6. Validated cheap model used across the instance space and per instance | D004, D009, D012, D038, T007 (5; abstract D016) | ✅ 1991–2003, 2025 | ✅ [D009 p. 100] and practice | ✅ | ⚠ performance-modelling practice | Method 3 step 2 addition (§2) |
| 7. Judge a default by its worst case and spread; prefer bounded costs | D004, D005, D009, D030, D046, D047 (6) | ✅ 1991–2016 | ✅ [D005 p. 48; D004 p. 6] and practice | ✅ | ⚠ robustness is a general software value | Method 6 step 1 rationale (§2) |
| 8. Simple, regular design first; print what the simplicity costs | D009, D012, D030, T004, T007 (5) | ✅ 1992–2025 | ✅ "Our hope is that a regular computation will be an efficient computation." [D012 TR p. 10]; "we've just concluded that they just cause more trouble than they're worth" [T004 3:26] | ✅ | ✗ a general engineering habit | H8 widened (§5 F) |
| 9. Attribution by ladders and nested knock-outs on shared code | D005, D009, D046, D047 (4; two study lines) | ⚠ two lines | ⚠ practice only | ✅ | ✗ standard ablation practice | H9 widened (§5 G) |
| 10. Count the cores each engine uses; race on the idle resource | D051, D055, T001, T004 (4; co-invented D050, D057) | ✅ 2013–2026 | ✅ [D055 p. 12; T004 16:55–17:24] and [D051 pp. 5–7] | ✅ | ⚠ | H1 widened (§5 H) |
| 11. Size the parallel grain to the concurrency left, and price the split | D001, D003, D005, D007, D009 (5) | ⚠ 1989–92 only, outside MIP | ⚠ his MIP talks state the concurrency limit, not the grain rule [T001 34:50–36:39; T004 28:07–37:39] | ✅ | ✗ standard parallel-computing practice | Pool (§6) |

**5. New heuristics**

SKILL.md already has ten heuristics, the top of the framework's band (5–10). Eight clusters qualify at heuristic level (executable plus at least one other check). None is added as an eleventh entry: each is written into the nearest method step or heuristic, where it adds explanatory power without a duplicate. If the editor prefers a separate entry, A is the strongest; keeping ten would then need one merge, most naturally H10 into Method 2 step 4, since the skill already marks H10 as otherwise field standard.

**6. Candidate pool (not promoted)**

| Candidate | Cards | Why not promoted | Where it can live |
|---|---|---|---|
| Size the parallel grain to the concurrency left; price the split | D001 pp. 5–7; D003 TR pp. 9–11; D005 p. 47; D007 pp. 5–6; D009 pp. 106–114 (5) | 1989–92 only, outside MIP; standard parallel practice (§4 row 11) | Technique inventory (§7.2) |
| Fixed, recomputable reference values for heuristic quality | D025 pp. 3, 6; D057 p. 38 (2) | two works, one co-invented | H3 example if the editor wants one: "This can be a more accurate estimate, but it is not a well-defined number and is typically a moving target." [D025 p. 3] |
| Cheap screen or cheap tests before the exact evaluation | D050 pp. 23, 27; D059 p. 12 (2) | two patents | Method 6 step 1 example |
| Seed recurring models with earlier solutions, repaired; start from several sources | D057 pp. 33–34; D049 (one line of work) | one project | Pool |
| Test a component on the inputs the pipeline delivers | D030 preprint p. 11; D032 preprint pp. 3–4 (2) | two works of one collaboration | Method 2 step 2 (§2) |
| Per-model driver plots (speedup against nodes and against the root's share) | H001 pp. 28, 30; T001 35:58–39:39 (one event) | one study | H10 example |
| One metric per heuristic role | D040 (abstract) | abstract only | Pool |
| Aim machine learning at the least-studied solver decisions | T005 34:08–35:56 | one turn, qualified on air by two co-panelists | stays in the skill's claimed-but-unverified list |
| Count the bound as part of a method's value | T006 30:43–31:28, 37:03–37:21 | one business talk; no practice | Pool |
| Extreme constructed instance, then real instances | T007 38:03–40:18; D055 p. 3 (2) | two works, one idea | Method 5 practice (§2) |
| Machine ceiling from the kernel's benchmark class | T007 17:07–25:23 | one talk | Method 3 practice (§2) |
| Check that the target method's theory gives a variant a role | D053 p. 12 | one work | §5 E note |
| Convergence-order arbitrage | D053 pp. 3–4, 8–9; D054 pp. 5, 11 | merged | §5 A |
| Growth by phase on graded families | D054 pp. 14, 18–19 | one work | Method 3 variant (§2) |
| Heuristic mode licenses unsafe reductions behind a strict check | D055 p. 13 | one work | Technique inventory |
| Valid bounds from noisy duals when every variable is boxed (credited to Maes) | D055 pp. 10–11, 19 | one work | Technique inventory |
| Structure over size (keep the larger formulation the engine exploits) | D028 p. 4 | one unfinished draft | Pool |
| Design for the next hardware generation, measure on today's | D009 pp. 46, 76–77, 85, 88 | one work | H7 example |
| Mixed-integer-only node reductions; remove only LP-redundant rows; "affected" only where a path change is observable | D035 p. 14; D046 pp. 3–4, 12–13; D047 p. 6 | one work each | Technique inventory |
| Adaptive sub-MIP difficulty; steady-state pool | D058 pp. 10–12 | one work | Method 4 practice |
| Objective-cutoff conflicts | D059 pp. 7, 11–12 | one work | Technique inventory; field-boundary line |
| Lazy oracle in one branch-and-bound pass; oracle in the master's variables; shared oracle service | D050 pp. 14–16, 24–26 | one co-invented patent | Technique inventory |

**Withheld.** Three single-card candidates stand only on sealed material; they are named in the operator's report of this stage, not here, and wait for the validation that unseals them. Three further candidate entries of the §4 row 5 cluster rest on sealed pages and are not used; that cluster stands on its eleven unsealed cards. The growth-by-phase entry of this table rests partly on sealed pages; only its unsealed pages are cited.

### Added in T3.6

No promotion (08 §4): the six core methods stay. The eight heuristic-level clusters of 08 §5 went into SKILL.md where 08 put them: A → Method 5 step 5; B → Method 2 step 3 (and Method 1 step 2 practice); C → Method 4 step 2; D → H6; E → H7; F → H8; G → H9 (and H5's mechanism reading); H → H1. Three evidence additions from 08 §2 also went in: the calibrated cheap model (Method 3 step 2), the worst-case-and-spread rationale (Method 6 step 1) and the pipeline inputs (Method 2 step 2). No eleventh heuristic (08 §10 item 3). The pool candidates stay in the pool; the ones 08 assigns a place appear there: *extreme constructed instance, then real instances* (Method 5 Practice), *machine ceiling from the kernel's benchmark class* (Method 3 Practice, as 08 places it; first written into step 4 and moved in the review fix), *adaptive sub-MIP difficulty* (Method 4 Practice, polishing's adaptive share; first written into step 1 and moved in the review fix; Workflow B step 1 keeps it as an example), the design moves in the technique catalog.

<a id="rejected"></a>

## Rejected updates (08 §10, copied)

**10. Rejected updates**

1. **Promote H7 to a seventh core method.** Rejected: exclusivity only in part (§4 row 1); H7 gains steps instead (§5 E).
2. **A seventh method, *bias the setup against yourself*.** Rejected as a duplicate of Method 1 step 2 and Method 2 step 3; folded into Method 2 (§5 B).
3. **An eleventh heuristic for any of the eight §5 clusters.** Rejected under the 5–10 band; each is folded where it adds explanatory power.
4. **A grain-sizing heuristic.** Rejected: 1989–92 only, outside MIP; H1 carries his MIP-era answer (racing) (§6).
5. **Promoting *throughput per shared server* or *machine learning on the least-studied decisions*.** Rejected: one model on one server [T004 46:42–49:47]; one panel turn qualified on air [T005 34:08–35:56]; both stay in the skill's claimed-but-unverified list.
6. **Using the patents' speed claims (about 60x; 2–12x) as method evidence.** Rejected: no hardware, set or accuracy stated [D050 p. 15; D057 p. 33].
7. **Counting journal versions as extra evidence** (D006, D013, D014, D021, D048). Rejected: same studies as the read reports.
8. **D011's Method 3 variant (sizing a machine's caches from working sets) as payoff-bound evidence.** Rejected: a hardware design decision, not a solver change.
9. **The co-author's keynote account of D034 as Method 2 evidence.** Rejected: it is not the report.
10. **T003's adoption stories as method evidence.** Rejected: outreach without measurement; kept for Taste marks 5–6 only.
11. **A taste mark, *count the bound as part of a method's value*.** Rejected: one business talk without practice (§6).
12. **Heuristic links from card prose on abstract-level cards with pages** (e.g. D031). Rejected: abstract cards are cited by ID only.
13. **The cards' reading notes on inconsistencies inside works.** Not carried (header).

<a id="held-back"></a>

## Held back under the holdout rule

Withheld (08 §6, operator report): three single-card candidates that stand only on sealed material, and the digest links and page citations that rest on sealed pages. They are named in the operator's report of this stage, never their content, and wait for the validation that unseals them. Nothing in SKILL.md, this ledger or the technique catalog rests only on them. In the copies of 08 text above, one page range is narrowed (*[narrowed]*) to the pages that carry the point. The card index `07-paper-cards.md` is generated from the digests and some of its one-line rows restate sealed points; until those digest lines are rewritten it is closed like the card batch files.

**After the T3.6 review (2026-12-05).** Two further passages sit close to sealed points. Under the rule that a sealed point may not appear even where another work states it, they are held back as a precaution: one clause of the 2014–16 practice line under Method 2, with its matching page in the Inner Tensions line and in 08 §7.3, and one thesis passage in the H1 row and in the determinism design move (08 §7.2; catalog DM7). Their card links are left out of the counts; they are named in the operator's report of the review and return when the items are unsealed. Checked and kept: the thesis's general upper bounds [D009 pp. 100–106, 157–158] and EAR26's remark on growth against accuracy [D054 pp. 18–19]. Pages that open a sealed section are no longer cited: GAP00 stops at p. 18 [D035 pp. 16–18], and EAR26 p. 9 is cited only down to the end of §3.4 [D054 p. 9, §3.4 only], as SKILL.md's Misreading 1 now says.

<a id="sources"></a>

## Sources appendix

### Added in T3.6

- A **Deep reading** line pointing to the full-text index, the card index (named without a link, closed), 08, this ledger with its card key, and the technique catalog.
- The closing paragraph names every closed file (notes 01, 02, 03, 06; `holdout.md`; the card index; the card batch files; the 2019 interview excerpt; `FIDELITY.md`) and says that the local full texts and caption files carry sealed pages, so only cited pages or times are opened, and none while testing.
- Each source key now shows its card id and read level (08 §3.3): TOMS91 (D006, its report D002), ORNL92 (D007), THESIS92 (D009, chapter level), SISC94 (D021, its report D012), PAN96 (D027), ORL96 (D026), HK96 (D025), BEND97 (D029, with the page offset), SIMAX98 (D031), SISC98 (D030, preprint), OOC99 (D033), GAP00 (D035), PROG04 (D039), RINS05 (D040, companion D037), PAT06 (D058), POL07 (D042), BR07 (D041), ZR16-44 / PRE20 (D047, D046; D048), the five 2025–26 papers (D051–D055), the talks (T001–T007, slides H001); the DSC podcast URL is added for T003. The earlier read marks (*used: pp. 2–3, 12–16*, *used: pp. 4–5*, *used: §§1–3, p. 18*) → *open only the pages cited*.

### Before T3.6 (moved verbatim)

**Sources (Appendix)**

Notes 01, 02, 03 and 06 under `references/research/`, `holdout.md` and the talk excerpt `references/sources/talks/opex-2019-fireside-chat.methodology-passages.excerpt.transcript.txt` hold sealed validation material: do not open them while using or testing this skill. [00 prior](00-prior.md), [04 mentorship](04-mentorship.md) and [05 peer critique](05-peer-critique.md) hold none. Of GAP00, BPC25 and EAR26 read only the pages cited, and none while testing. All identifiers were checked on 2026-12-04 (Crossref, arXiv API, YouTube oEmbed, HTTP 200).

**Papers (primary)**
Read in full unless marked.
- IJCAI89: Rothberg, Gupta, "Experiences Implementing a Parallel ATMS on a Shared-Memory Multiprocessor", IJCAI 1989, pp. 199–205, https://www.ijcai.org/Proceedings/89-1/Papers/032.pdf
- TOMS91: Rothberg, Gupta, ACM TOMS 17(3):313–334, 1991, DOI 10.1145/114697.116809 (abstract)
- ORNL92: Rothberg, Gupta, Ng, Peyton, "Parallel sparse Cholesky factorization algorithms for shared-memory multiprocessor systems", 1992, https://www.osti.gov/biblio/10159845
- THESIS92: "Exploiting the memory hierarchy in sequential and parallel sparse Cholesky factorization", Stanford STAN-CS-92-1459, https://www.osti.gov/biblio/6363278 (abstract)
- SISC94: Rothberg, Gupta, DOI 10.1137/0915085 (abstract)
- PAN96: Rothberg, SIAM J. Sci. Comput. 17(3):699–713, 1996, DOI 10.1137/S106482759426715X (abstract)
- ORL96: Lustig, Rothberg, "Gigaflops in linear programming", Oper. Res. Lett. 18(4):157–165, 1996, DOI 10.1016/0167-6377(96)83270-6 (not read)
- HK96: Johnson, McGeoch, Rothberg, Held-Karp bound, SODA 1996, pp. 341–350, https://www.osti.gov/biblio/416817 (abstract)
- BEND97: Hendrickson, Rothberg, "Effective Sparse Matrix Ordering: Just Around the BEND", SIAM PP97, https://www.osti.gov/biblio/448063 (scan, pp. 8–9)
- SIMAX98: Rothberg, Eisenstat, SIAM J. Matrix Anal. Appl. 19(3):682–695, 1998, DOI 10.1137/S0895479896302692 (abstract)
- SISC98: Hendrickson, Rothberg, SIAM J. Sci. Comput. 20(2):468–489, 1998, DOI 10.1137/S1064827596300656 (abstract)
- OOC99: Rothberg, Schreiber, SIAM J. Sci. Comput. 21(1):129–144, 1999, DOI 10.1137/S1064827597322975 (abstract)
- GAP00: DOI 10.1007/978-0-387-35514-6_2; pages from the ILOG preprint of 30 March 2000, https://miplib2010.zib.de/miplib2003/paper/bixbyfenelongurothbergwunderling2000.pdf (used: pp. 2–3, 12–16)
- PROG04: Bixby, Fenelon, Gu, Rothberg, Wunderling, "Mixed-Integer Programming: A Progress Report", The Sharpest Cut, 2004, DOI 10.1137/1.9780898718805.ch18 (not read)
- RINS05: DOI 10.1007/s10107-004-0518-7 (abstract)
- PAT06: US 8,924,341 B2, filed 2006-03-17, granted 2014-12-30, https://patentimages.storage.googleapis.com/pdfs/US8924341.pdf (abstract, background)
- POL07: DOI 10.1287/ijoc.1060.0189 (abstract)
- BR07: Bixby, Rothberg, Ann. Oper. Res. 149(1):37–41, 2007, DOI 10.1007/s10479-006-0091-y (not read)
- ZR16-44 / PRE20: Achterberg, Bixby, Gu, Rothberg, Weninger, "Presolve Reductions in Mixed Integer Programming", ZIB-Report 16-44, https://opus4.kobv.de/opus4-zib/frontdoor/index/index/docId/6037 (in part); INFORMS J. Comput. 32(2):473–506, 2020, DOI 10.1287/ijoc.2018.0857
- CC25: "Concurrent Crossover for PDHG", arXiv:2510.24429
- BPC25: "Backing PDHG into a Corner", arXiv:2511.13894 (used: pp. 4–5)
- HYB26: "Hybridizing PDHG and Interior-Point Methods", arXiv:2603.03150
- EAR26: "Empirical Asymptotic Runtime Analysis of Linear Programming Algorithms", arXiv:2604.16192 (used: §§1–3, p. 18)
- MIPH26: "Using a MIP Solver as a PDHG-Based MIP Heuristic", arXiv:2607.14483 (v1 and v2)

**Stated methodology (primary)**
- INF13: "Gurobi Optimization", INFORMS industry profile, about 2013, https://www.informs.org/Impact/O.R.-Analytics-Success-Stories/Industry-Profiles/Gurobi-Optimization
- SIM13: "Parallelism in Linear and Mixed Integer Programming", Simons Institute, 2013-10-24, https://www.youtube.com/watch?v=PhEhQhGDCvs (human subtitles); slides https://simons.berkeley.edu/sites/default/files/docs/825/rothbergslides.pdf
- OPX19: fireside chat with Mike Watson, 2019, https://www.youtube.com/watch?v=GM-h4RfzLUQ (captions)
- CLIP19: "Why Should Data Scientists Use Mixed Integer Programming (MIP)", 2019, https://www.youtube.com/watch?v=RDOsP-gUWgQ (captions)
- PAR20: "How to Exploit Parallelism in Linear Programming and Mixed-Integer Programming", 2020, https://www.youtube.com/watch?v=FJz1UxaMWRQ (captions)
- ATE20: "Ask the Experts: Geek Out On MIP with Gurobi's R&D Leaders", 2020, https://www.youtube.com/watch?v=i9c-j-YwkrM (captions; two passages his)
- FOR21: "Boost Profitability and Efficiency with Mathematical Optimization", 2021, https://www.youtube.com/watch?v=tXO0Lc4he_w (captions)
- GLP25: "New Options for Solving Giant LPs", 2025, https://www.youtube.com/watch?v=B9rKByy2ym4 (captions)
- PR23: https://www.gurobi.com/company/newsroom/gurobi-appoints-duke-perrucci-as-chief-executive-officer · PR26: https://www.gurobi.com/company/newsroom/gurobi-s-research-leadership-recognized-across-leading-scientific-organizations (his quotes)

**Process evidence (primary)**
- MIPH26 v1 against v2: https://arxiv.org/abs/2607.14483v1 and https://arxiv.org/abs/2607.14483v2 (the unexplained reversal)
- Pre-reader acknowledgements in the five 2025–26 papers (04 E18)
- G14: Gurobi 14.0 release, 2026-11-17, https://www.gurobi.com/company/newsroom/gurobi-releases-version-14.0-with-major-performance-advances-to-expand-what%E2%80%99s-possible-with-optimization (company; shipped features only)

**Students, collaborators and peers (secondary)**
- OPT101: Bixby interview, Optima 101 (2016), pp. 3–4, https://mathopt.zib.de/Optima-Issues/optima101.pdf
- BIX12: Bixby, "A brief history of linear and mixed-integer programming computation", Documenta Math. Extra Vol. ISMP (2012) 107–121, DOI 10.4171/dms/6/16
- ACH23: "Subject to: Tobias Achterberg", 2023, https://www.youtube.com/watch?v=8bhIW27vCUQ (captions)
- LUS08: M. Trick's blog with I. Lustig's comment, 2008, https://mat.tepper.cmu.edu/blog/index.php/2008/04/13/bixby-gu-and-rothberg-leave-ilog/
- Siirola, PSE'09 slides with his speedup distribution, https://www.osti.gov/biblio/1141877
- Mittelmann, EURO 2019 slides (the 2018 retraction; the 2011 table), https://plato.asu.edu/talks/euro2019.pdf
- Critiques and peer papers: DOIs inline (Method 4, the anatomy, the Roundtable Card); SCIP 10 report arXiv:2511.18580; Lu and Yang arXiv:2506.02174

---

> Generated with [女娲 · Skill造人术](https://github.com/alchaincyf/nuwa-skill) research-craft mode

<a id="card-key"></a>

## Card key

The cards behind every citation in SKILL.md, this ledger and the technique catalog: work, version read and page offset, read level, and the SKILL.md source key where there is one. File pages are the `[[page N]]` markers of the file indexed for the id in [../sources/papers/INDEX.md](../sources/papers/INDEX.md). The batch column names the closed card file (not to be opened while the skill is used or tested). Bibliographic data from `../sources/publications/works.json`.

**Source keys and card pages (08 §3.3, copied)**

**3.3 Source keys of SKILL.md and the card pages**

| SKILL.md key | Card | File page against printed page | Read level |
|---|---|---|---|
| IJCAI89 | D001 | file = printed − 198; pp. 200, 203, 205 are [D001 pp. 2, 5, 7] | full |
| TOMS91 | D006; same study as the 1989 report D002 | D002 file = printed + 2 | abstract (D006); full (D002) |
| ORNL92 | D007 | no printed numbers; paper on file pp. 3–9 | full |
| THESIS92 | D009 | file = printed + 14 (front matter on file pp. 1–14) | full, chapter level |
| SISC94 | D021; report version D012 | D012 TR: file = printed + 4 | abstract (D021); full (D012 TR) |
| PAN96 | D027 (with D014) | — | abstract |
| ORL96 | D026 | — | abstract |
| HK96 | D025 | file = SODA page − 340 | full |
| BEND97 | D029 | file = printed; the skill's OSTI-scan pp. 8–9 are [D029 pp. 6–7] | full |
| SIMAX98 | D031 | — | abstract |
| SISC98 | D030 | preprint pages; journal pages not seen | full (preprint) |
| OOC99 | D033 | — | abstract |
| GAP00 | D035 | file = printed (ILOG preprint) | full |
| PROG04 · BR07 | D039 · D041 | — | abstract · metadata |
| RINS05 | D040; companion D037 | D037 has no printed numbers | abstract (D040); full (D037) |
| PAT06 | D058 | front page p. 1; from p. 7, file page N holds columns 2N−13 and 2N−12 | full |
| POL07 | D042 | — | abstract |
| ZR16-44 · PRE20 | D047 · D048 | D047 file = printed + 2 (the skill's p. 3 is [D047 p. 5]) | full · abstract |
| CC25 · BPC25 · HYB26 · EAR26 · MIPH26 | D051 · D052 · D053 · D054 · D055 | file = printed | full (MIPH26 read in v2) |
| SIM13 | T001 (talk); H001 (slides) | H001 file page = slide | full |
| OPX19 · PAR20 · ATE20 · FOR21 · GLP25 | T002 · T004 · T005 · T006 · T007 | recording times | full |
| no key | D046 (RAMP 2014: file = printed − 180); D045 (Sparse Days 2014 slides); D059 (US 8,131,576); D050, D057 (power-grid patent documents) | — | full or partial |

CLIP19 has no card (not on the work list); INF13, OPT101, BIX12, ACH23, LUS08, PR23, PR26 and G14 are not his works.

**All cards**

| Card | Year | Work (title; venue; identifier) | Version read and pages | Read level | Batch | SKILL.md key |
|---|---|---|---|---|---|---|
| D001 | 1989 | Experiences Implementing a Parallel ATMS on a Shared-Memory Multiprocessor; IJCAI 89, Proceedings of the International Joint Conference on Artificial Intelligence (Detroit, MI, 1989):… | file = printed − 198 (IJCAI pp. 199–205 = file pp. 1–7) | full | c01 | IJCAI89 |
| D002 | 1989 | Fast Sparse Matrix Factorization on Modern Workstations; Technical report, Department of Computer Science, Stanford University, October 1989 (DTIC ADA326885); DOI 10.21236/ada326885 | Stanford report STAN-CS-89-1286; file = printed + 2 | full | s01 | (report of TOMS91) |
| D003 | 1990 | Techniques for improving the performance of sparse matrix factorization on multiprocessor workstations; Proceedings Supercomputing '90 (New York, NY): 232-241; DOI 10.1109/superc.1990.130025 | Stanford report STAN-CS-90-1318, cited TR; file = printed + 2 | full | c01 | — |
| D004 | 1991 | The Cache Performance and Optimizations of Blocked Algorithms; ASPLOS-IV: Proceedings of the Fourth International Conference on Architectural Support for Programming Lang…; DOI 10.1145/106972.106981 | file = printed − 62 (ASPLOS pp. 63–74) | full | c01 | — |
| D005 | 1991 | An Evaluation of Left-Looking, Right-Looking and Multifrontal Approaches to Sparse Cholesky Factorization on Hierarchical-Memory Machines; Technical report, Department of Computer Science, Stanford University, August 1991 (DTIC ADA326874); DOI 10.21236/ada326874 | Stanford report STAN-CS-91-1377; file = printed + 2 | full | c01 | — |
| D006 | 1991 | Efficient sparse matrix factorization on high performance workstations—exploiting the memory hierarchy; ACM Transactions on Mathematical Software 17(3): 313-334; DOI 10.1145/114697.116809 | abstract or metadata only; cited by id | abstract | a2-01 | TOMS91 |
| D007 | 1992 | Parallel sparse Cholesky factorization algorithms for shared-memory multiprocessor systems; 7th IMACS International Conference on Computer Methods for Partial Differential Equations (New Brunswick, N… | OSTI scan; paper on file pp. 3–9, no printed numbers | full | c01 | ORNL92 |
| D008 | 1992 | Parallel ICCG on a hierarchical memory multiprocessor — Addressing the triangular solve bottleneck; Parallel Computing 18(7): 719-741; DOI 10.1016/0167-8191(92)90041-5 | Stanford report STAN-CS-90-1330, cited TR; file = printed + 1 | full | c02 | — |
| D009 | 1992 | Exploiting the memory hierarchy in sequential and parallel sparse Cholesky factorization; PhD thesis, Stanford University; also Stanford Computer Science report STAN-CS-92-1459 (November 1992, AD-A… | thesis report STAN-CS-92-1459; file = printed + 14 (front matter pp. 1–14); chapter level | full | b01 | THESIS92 |
| D010 | 1992 | The performance impact of data reuse in parallel dense Cholesky factorization | abstract or metadata only; cited by id | metadata | a2-01 | — |
| D011 | 1993 | Working Sets, Cache Sizes, and Node Granularity Issues for Large-Scale Multiprocessors; ISCA '93: Proceedings of the 20th Annual International Symposium on Computer Architecture (San Diego, CA):…; DOI 10.1145/165123.165126 | abstract or metadata only; cited by id | abstract | a2-01 | — |
| D012 | 1993 | An efficient block-oriented approach to parallel sparse Cholesky factorization; Supercomputing '93: Proceedings of the 1993 ACM/IEEE Conference on Supercomputing (Portland, OR): 503-512; DOI 10.1145/169627.169791 | Stanford report STAN-CS-92-1438, cited TR; file = printed + 4 | full | c02 | (report of SISC94) |
| D013 | 1993 | An Evaluation of Left-Looking, Right-Looking and Multifrontal Approaches to Sparse Cholesky Factorization on Hierarchical-Memory Machines; International Journal of High Speed Computing 5(4): 537-593; DOI 10.1142/s0129053393000232 | abstract or metadata only; cited by id | abstract | a2-01 | — |
| D014 | 1994 | Performance of panel and block approaches to sparse Cholesky factorization on the iPSC/860 and Paragon multicomputers; Proceedings of the IEEE Scalable High Performance Computing Conference (SHPCC-94, Knoxville, TN): 324-333; DOI 10.1109/shpcc.1994.296661 | abstract or metadata only; cited by id | abstract | a2-01 | (conference version of PAN96) |
| D015 | 1994 | DME: a distributed matrix environment; Proceedings of the IEEE Scalable High Performance Computing Conference (SHPCC-94, Knoxville, TN): 629-636; DOI 10.1109/shpcc.1994.296700 | abstract or metadata only; cited by id | abstract | a2-01 | — |
| D016 | 1994 | Modeling Communication in Parallel Algorithms: A Fruitful Interaction Between Theory and Systems?; SPAA '94: Proceedings of the Sixth Annual ACM Symposium on Parallel Algorithms and Architectures (Cape May,…; DOI 10.1145/181014.181329 | abstract or metadata only; cited by id | abstract | a2-01 | — |
| D017 | 1994 | Parallel sparse Cholesky factorization with spectral nested dissection ordering; Applied Linear Algebra: Proceedings of the 5th SIAM Conference (Snowbird, UT, June 15-18, 1994), J. G. Lewi… | abstract or metadata only; cited by id | abstract | a2-01 | — |
| D018 | 1994 | Improved load distribution in parallel sparse Cholesky factorization; RIACS Technical Report 94-13, Research Institute for Advanced Computer Science, NASA Ames Research Center (… | RIACS report; no printed numbers | full | s01 | — |
| D020 | 1994 | Improved load distribution in parallel sparse Cholesky factorization; Proceedings of Supercomputing '94 (Washington, DC): 783-792; DOI 10.1109/superc.1994.344344 | abstract or metadata only; cited by id | abstract | a2-01 | — |
| D021 | 1994 | An Efficient Block-Oriented Approach to Parallel Sparse Cholesky Factorization; SIAM Journal on Scientific Computing 15(6): 1413-1439; DOI 10.1137/0915085 | abstract or metadata only; cited by id | abstract | a2-01 | SISC94 |
| D022 | 1995 | The Effects of Latency, Occupancy, and Bandwidth in Distributed Shared Memory Multiprocessors; Stanford University Technical Report CSL-TR-95-660, January 1995 | CSL-TR-95-660 in a revision of 1996 or later; file = printed | full | s01 | — |
| D023 | 1995 | Efficient Parallel Sparse Cholesky Factorization; Proceedings of the Seventh SIAM Conference on Parallel Processing for Scientific Computing (San Francisco,… | abstract or metadata only; cited by id | abstract | a2-01 | — |
| D024 | 1995 | Alternatives for Solving Sparse Triangular Systems on Distributed-Memory Multiprocessors; Parallel Computing 21(7): 1121-1136; DOI 10.1016/0167-8191(95)00003-7 | abstract or metadata only; cited by id | metadata | a2-01 | — |
| D025 | 1996 | Asymptotic Experimental Analysis for the Held-Karp Traveling Salesman Bound; SODA '96: Proceedings of the Seventh Annual ACM-SIAM Symposium on Discrete Algorithms (Atlanta, GA, January… | SODA preprint; file = SODA page − 340 | full | s01 | HK96 |
| D026 | 1996 | Gigaflops in linear programming; Operations Research Letters 18(4): 157-165; DOI 10.1016/0167-6377(96)83270-6 | abstract or metadata only; cited by id | abstract | a2-01 | ORL96 |
| D027 | 1996 | Performance of Panel and Block Approaches to Sparse Cholesky Factorization on the iPSC/860 and Paragon Multicomputers; SIAM Journal on Scientific Computing 17(3): 699-713; DOI 10.1137/s106482759426715x | abstract or metadata only; cited by id | abstract | a2-01 | PAN96 |
| D028 | 1996 | Solving Multistage Stochastic Programs with Tree Dissection; Manuscript; Robert Vanderbei's publications page lists it as 'Solving Multistage Stochastic Programs Using… | undated draft, read in part; file = printed | partial | s01 | — |
| D029 | 1997 | Effective Sparse Matrix Ordering: Just Around the BEND; Proceedings of the Eighth SIAM Conference on Parallel Processing for Scientific Computing (Minneapolis, MN,… | proceedings text; file = printed; BEND97's OSTI-scan pp. 8–9 = file pp. 6–7 | full | c02 | BEND97 |
| D030 | 1998 | Improving the Run Time and Quality of Nested Dissection Ordering; SIAM Journal on Scientific Computing 20(2): 468-489; DOI 10.1137/s1064827596300656 | authors' revised preprint (1997), cited preprint; journal pages not seen | full | c02 | SISC98 |
| D031 | 1998 | Node Selection Strategies for Bottom-Up Sparse Matrix Ordering; SIAM Journal on Matrix Analysis and Applications 19(3): 682-695; DOI 10.1137/s0895479896302692 | abstract or metadata only; cited by id | abstract | a2-01 | SIMAX98 |
| D032 | 1998 | Sparse Matrix Ordering Methods for Interior Point Linear Programming; INFORMS Journal on Computing 10(1): 107-113; DOI 10.1287/ijoc.10.1.107 | authors' revised preprint (1996), cited preprint; journal pages not seen | full | c02 | — |
| D033 | 1999 | Efficient Methods for Out-of-Core Sparse Cholesky Factorization; SIAM Journal on Scientific Computing 21(1): 129-144; DOI 10.1137/s1064827597322975 | abstract or metadata only; cited by id | abstract | a2-01 | OOC99 |
| D034 | 1999 | Performance-Related Characteristics of Scientific and Engineering Applications; Silicon Graphics, Inc., Mountain View, CA; DOI 10.13140/rg.2.1.2442.9925 | abstract or metadata only; cited by id | metadata | a2-01 | — |
| D035 | 2000 | MIP: Theory and Practice — Closing the Gap; System Modelling and Optimization: Methods, Theory and Applications (19th IFIP TC7 Conference, Cambridge, U…; DOI 10.1007/978-0-387-35514-6_2 | ILOG preprint of 30 March 2000; file = printed (pp. 1–31) | full | c03 | GAP00 |
| D037 | 2003 | Integrating mixed integer programming and local search: A case study on job-shop scheduling problems; CPAIOR '03: Fifth International Workshop on Integration of AI and OR Techniques in … (as truncated on Googl… | CPAIOR '03 text; no printed numbers (file pp. 1–15) | full | s01 | (companion of RINS05) |
| D038 | 2003 | Latency, Occupancy, and Bandwidth in DSM Multiprocessors: A Performance Evaluation; IEEE Transactions on Computers 52(7): 862-880; DOI 10.1109/tc.2003.1214336 | preprint in IEEE layout; file = printed (pp. 1–19) | full | c03 | — |
| D039 | 2004 | Mixed-Integer Programming: A Progress Report; The Sharpest Cut: The Impact of Manfred Padberg and His Work (M. Grötschel, ed.), MPS/SIAM Series on Optimi…; DOI 10.1137/1.9780898718805.ch18 | abstract or metadata only; cited by id | abstract | a2-01 | PROG04 |
| D040 | 2005 | Exploring relaxation induced neighborhoods to improve MIP solutions; Mathematical Programming 102(1): 71-90; DOI 10.1007/s10107-004-0518-7 | abstract or metadata only; cited by id | abstract | a2-01 | RINS05 |
| D041 | 2007 | Progress in computational mixed integer programming—A look back from the other side of the tipping point; Annals of Operations Research 149(1): 37-41; DOI 10.1007/s10479-006-0091-y | abstract or metadata only; cited by id | metadata | a2-01 | BR07 |
| D042 | 2007 | An Evolutionary Algorithm for Polishing Mixed Integer Programming Solutions; INFORMS Journal on Computing 19(4): 534-541; DOI 10.1287/ijoc.1060.0189 | abstract or metadata only; cited by id | abstract | a2-01 | POL07 |
| D044 | 2012 | Gurobi optimizer reference manual, version 5.0; Gurobi Optimization Inc., Houston, USA (as listed on Google Scholar) | abstract or metadata only; cited by id | metadata | a2-01 | — |
| D059 | 2012 | Method and system for identifying conflicting constraints in mixed integer programs; US Patent 8,131,576 B2 (filed 2007-06-01, priority 2006-06-02; granted 2012-03-06); assignee International… | US 8,131,576; from p. 6 file page N holds columns 2N−11 and 2N−10 | full | c03 | — |
| H001 | 2013 | Parallelism in Linear and Mixed Integer Programming (slides); Simons Institute workshop 'Parallel and Distributed Algorithms for Inference and Optimization', Berkeley, 2… | slides; file page = slide number | full | c03 | SIM13 (slides) |
| T001 | 2013 | Parallelism in Linear and Mixed Integer Programming; Simons Institute for the Theory of Computing, workshop 'Parallel and Distributed Algorithms for Inference a… | caption transcript (uploaded human subtitles); recording time | full | t01 | SIM13 |
| D045 | 2014 | Initial Basis Selection for LP Crossover; Talk slides, Sparse Days, CERFACS, Toulouse, France, June 6, 2014 (Gurobi Optimization) | talk slides (presented by C. Maes); 34 file pages for 24 numbered slides | full | s01 | — |
| D046 | 2014 | Multi-Row Presolve Reductions in Mixed Integer Programming; Proceedings of the Twenty-Sixth RAMP Symposium (Hosei University, Tokyo, October 16-17, 2014): 181-196 | file = printed − 180 (RAMP pp. 181–196) | full | c04 | — |
| D058 | 2014 | Method and system for optimizing mixed integer programming solutions; US Patent 8,924,341 B2 (application US 11/378,575, filed 2006-03-17; granted 2014-12-30); pre-grant publica… | US 8,924,341 B2; from p. 7 file page N holds columns 2N−13 and 2N−12 | full | c04 | PAT06 |
| D047 | 2016 | Presolve Reductions in Mixed Integer Programming; ZIB-Report 16-44, Zuse Institute Berlin | ZIB-Report 16-44; file = printed + 2 | full | c04 | ZR16-44 |
| D057 | 2019 | Integrated solution techniques for security constrained unit commitment problem; US Patent Application Publication 2019/0286993 A1 (application US 16/355,574, filed 2019-03-15; priority da… | US 2019/0286993 A1, read in part; description file = printed + 20 | partial | s01 | — |
| T002 | 2019 | Fireside Chat with Dr. Ed Rothberg (Gurobi Optimization CEO) and Mike Watson of Opex Analytics; Opex Analytics Academy session, posted by Gurobi (video interview) | caption transcript (automatic captions); recording time | full | t01 | OPX19 |
| T003 | 2019 | Data Science Based Decisions: Mixed-Integer Programming; Data Science Central podcast, posted by Gurobi | caption transcript (automatic captions); recording time | full | t01 | — |
| D048 | 2020 | Presolve Reductions in Mixed Integer Programming; INFORMS Journal on Computing 32(2): 473-506; DOI 10.1287/ijoc.2018.0857 | abstract or metadata only; cited by id | abstract | a2-01 | PRE20 |
| T004 | 2020 | How to Exploit Parallelism in Linear Programming and Mixed-Integer Programming; Gurobi webinar | caption transcript (automatic captions); recording time | full | t02 | PAR20 |
| T005 | 2020 | Ask the Experts: Geek Out On MIP with Gurobi's R&D Leaders; Gurobi webinar (panel of Gurobi R&D leaders answering user questions) | caption transcript (automatic captions); recording time | full | t02 | ATE20 |
| D049 | 2021 | A High Performance Computing Based Market Economics Driven Neighborhood Search and Polishing Algorithm for Security Constrained Unit Commitment; IEEE Transactions on Power Systems 36(1): 292-302; DOI 10.1109/tpwrs.2020.3005407 | abstract or metadata only; cited by id | abstract | a2-01 | — |
| T006 | 2021 | Boost Profitability and Efficiency with Mathematical Optimization; Gurobi webinar on the Forrester Mathematical Optimization Financial Services Study | caption transcript (automatic captions); recording time | full | t02 | FOR21 |
| D050 | 2022 | Fast simultaneous feasibility testing and applications for electrical power grids; US Patent 11,418,030 (application 16/863,756; assignee Battelle Memorial Institute, Richland, WA) | US 11,418,030 B2; from p. 13 file page N holds columns 2N−25 and 2N−24 | full | s02 | — |
| D051 | 2025 | Concurrent Crossover for PDHG; arXiv:2510.24429 [math.OC] | arXiv v1; file = printed | full | c05 | CC25 |
| D052 | 2025 | Backing PDHG into a Corner; arXiv:2511.13894 [math.OC] | arXiv v1; file = printed | full | c05 | BPC25 |
| T007 | 2025 | New Options for Solving Giant LPs; Gurobi webinar | caption transcript (automatic captions); recording time | full | t03 | GLP25 |
| X001 | 2025 | Rothberg’s reflections on solution polishing within A. E. Smith’s editorial, IJOC 37(6), iii–iv. DOI 10.1287/ijoc.2025.ed.v37.n6 | Publisher PDF, file pp. 2–3 = iii–iv. Smith introduces the retrospective on p. 2 | full | c3-01 | REF25 |
| D053 | 2026 | Hybridizing PDHG and Interior-Point Methods; arXiv:2603.03150 [math.OC] | arXiv; file = printed | full | c05 | HYB26 |
| D054 | 2026 | Empirical Asymptotic Runtime Analysis of Linear Programming Algorithms; arXiv:2604.16192 [math.OC] | arXiv v1; file = printed | full | c05 | EAR26 |
| D055 | 2026 | Using a MIP Solver as a PDHG-Based MIP Heuristic; arXiv:2607.14483 [math.OC] | arXiv v2; file = printed | full | c05 | MIPH26 |
