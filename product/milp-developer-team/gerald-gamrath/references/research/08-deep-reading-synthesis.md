# Gerald Gamrath · Deep-reading synthesis (08)

## 2026-12-12 · Extension to the doctoral thesis reading

Read §§1.4–1.5 and checked Table B.1 in [H012 pp. 42–51, 265–269]. The single thesis card in b02 remains partial. Counts below are unchanged. The prior unread list now excludes those sections and that table.

Method 1 gains a per-instance check. The thesis’s 153-instance experiment uses separate shifted means [H012 pp. 65–67]. Two appendix rows reverse the apparent advantage after charging the strong-branching reductions and cutoffs [H012 pp. 267–268]. The correction must precede the mean. The appendix cannot supply exact arithmetic for all rows because some values are shortened [H012 p. 265].

The thesis describes creation-time estimates and interleaved post-plunge node choice, separately from the rule that chooses between children [H012 pp. 44–46]. Its survey also identifies ways to lose completeness through learned pruning or incomplete reversal of extra fixings [H012 pp. 47, 51]. EP14–16 turn these into tests. No authorship of the surveyed rules or new personal method is inferred.

## Original synthesis


> Synthesis of all 32 card entries on 26 works in `cards/` (index: `07-paper-cards.md`), written 2026-12-05 for the team-synthesize stage (T3.6). This is the first round of this note. It proposes a conservative update of `SKILL.md` under the house rules (paper-reading-card.md §3; research-extraction-framework.md §3 and §11): only add; mark contradictions instead of deleting; existing methods get evidence, not duplicates; a new core method needs at least three distinct works read in full or in part plus the four-way validation; updates that add no explanatory power are rejected. `SKILL.md` itself is not edited here.
>
> **Citation form.** `[D004 p. 5]` is the `[[page N]]` page of the file listed for that ID in `../sources/papers/INDEX.md`. The round-3 cards read ZIB-Report versions and cite them with the version word: `[D003 TR p. 5]`, `[D006 TR p. 16]`, `[D009 TR p. 6]`, `[H004 TR p. 13]`; the round-1 card for D007 also cites its report as `[D007 TR p. 11]`; the round-1 cards for D010, H009 and H010 cite bare pages of their report files. Both forms are kept as the cards give them. The six abstract cards of batch a2-01 are superseded by the full-text cards in c3-01 and c3-02; an abstract is cited by ID only, e.g. `[D006] (abstract)`. File pages differ from the printed pages that SKILL.md's source keys use: §1 gives each file's offset and §3.3 maps the keys. Quotation marks enclose only text that a card copied verbatim from a work (its Quotes list, checked by `verify_card_quotes.py`); wording of SKILL.md and text proposed here are set in italics.
>
> **Voices and credit.** Sole author: the diploma thesis [H001 p. 1], strong branching with propagation in its report and journal versions [D003 TR p. 3; D004 p. 1], and the doctoral thesis, which credits its joint chapters: Christoph Schubert (chapters 2 and 4), Timo Berthold and Domenico Salvagnin (chapter 5), Berthold, Ambros Gleixner, Anna Melchiori and Salvagnin (chapter 6), Berthold, Stefan Heinz and Michael Winkler (chapter 7) [H012 pp. 53, 85, 129–130, 177, 195]. Two-author works: with Marco Lübbecke [D001 p. 1] and with Schubert [D009 TR p. 3]. Everything else is co-signed without a stated division of labour [D005 p. 1; D006 TR p. 3; D007 TR p. 3; D010 p. 3; H004 TR p. 3; H009 p. 3; H010 p. 3; D011 p. 1], except where a release report's code-credit section assigns his share (§9). Credit follows those sections: the reoptimization research "was mainly carried out by JW." [H005 p. 26]; SCIP-Jack is led by Daniel Rehfeldt, with Gamrath among the contributors [H005 p. 26]; the degeneracy-aware hybrid rule is the method of Berthold, Gamrath and Salvagnin, implemented in SCIP 7.0 by Gamrath [H011 pp. 18, 40]; "The lookahead branching rule (Section 2.4) was added by CS and GG." [H008 p. 37]; MIPLIB 2010 and 2017 are committee work [D002 pp. 3, 6–7; D012 pp. 2, 42–44]. The five names of the presolve paper stand in alphabetical order [H009 pp. 10, 22], so its first position assigns no lead.
>
> **Counting.** Versions of one study count once: D003, D004 and thesis chapter 3; D009 and thesis chapter 2; H004, D010 and thesis chapter 7; D005 and thesis chapter 6; H010, D011 and thesis chapter 5; the lookahead material of H008, H011 and thesis chapter 4; D001 and H001 (GCG, 2010); H003 and D008 (SCIP-Jack); H013 and D013 (SCIP 8.0). *Cards* counts works; *studies* merges these groups.
>
> **Sealed material and closed files.** Nothing sealed in `holdout.md` is used: no point, quote or decision of a sealed item appears here. Two digest links that rest on sealed content are left out of the counts, eleven others are cited only for their unsealed part, and one new-pattern candidate that stands only on sealed material is withheld; they are named in the operator's report of this stage, not here. The card batch files hold sealed material, and `07-paper-cards.md` is generated from the digests: some of its one-line contribution cells restate sealed points. Both stay closed in the way SKILL.md's sealed notes are: SKILL.md should not direct its user to them until the items are unsealed or those digest lines are rewritten.
>
> **Not carried.** The cards' reading notes on inconsistencies inside a work (a table that disagrees with its text, counts that differ between versions of one study) are not findings about him or his coauthors and do not enter this note as such. Where a number used here is given differently by two texts, both values are given with their sources (§3.2); §7.4 keeps one neutral lesson.
>
> **Review fix (2026-12-05).** After three read-only reviews of the T3.6 synthesis, these places were corrected: §3.2 item 7 (the 32.8 % figure stands, with its setting); the wording on replications in §2, §2.7, §3.2 item 8, §8 and §11 (the 2012, 2013 and 2015 reports state no replications, and the last two are co-signed); the MIPLIB 2017 count in §2.7 and §3.2 item 13 (instances from his submissions after cleanup); and the topic boundary of §8. The copies in `09-evidence-ledger.md` follow word for word.
>
> **Cross-review (2026-12-05).** A Codex gpt-6.2-sol agent (another model family) then checked SKILL.md, this file, 09 and the catalog against the cards and the local texts. Opus adjudicators upheld all 21 of its findings and added 6 of its 12 missing items (4 held back as sealed, 1 already carried, 1 declined); the corrected places are recorded as *Cross-review* in 09.
>
> **Claim audit (2026-12-06).** Zero-context auditors judged every page-cited claim of SKILL.md against the cards it cites, and the accepted fixes were applied there. Where this note states the same claim it was corrected too: §2 Method 1 (the 2014 method also cites [H012 p. 69]; a note on the proposed step 3), Method 3 (the sampling comparison is at the medium level of detail, the ceiling framing from [H010 p. 27]), Method 4 (variant (a) separates the 5.0 case [H007 p. 22] from the measures of [D010 pp. 26–27]; a note on the proposed step 2), §2.7 (credit sections in every release report from 3.2 to 8.0), §8 (the dates of seeds and fair nodes [H006 p. 14; D009 TR p. 1; D004 p. 1]) and §9 (the full MIPLIB 2017 author list [D012 p. 47]). The copies in `09-evidence-ledger.md` follow word for word; 09 records the fixes as *Claim audit*.

---

## 1. Coverage

| Item | Count | Source |
|---|---|---|
| Card entries | 32 in 13 batch files: round 1 b01 and b02 (1 each), c01–c07 (17), s01 (1); round 2 a2-01 (6); round 3 c3-01 (4), c3-02 (2) | digests; 07 |
| Read level | full 19 · partial 7 (the two theses at chapter level, H001 and H012; D003, D006, D009 and H003 with appendix rows skimmed; the 8.0 report H013 by sections) · abstract 6 (a2-01, each superseded by a round-3 full-text card) | digests |
| Works with a card | 26 of the 45 INDEX rows, all with a full or partial card; the 19 rows without a card are talks and one talk abstract, all Role = skip | INDEX.md after `mark_read_from_cards.py` (carded 19, skimmed 7, unread 19) |
| Coverage row (`team_status.py`) | 0 Scholar rows · 45 distinct works indexed · 26 open full texts · 19 read in full · 7 in part · 0 abstract only · 0 metadata only · 19 skipped · 0 book material · 62 quotes verified | 07 |
| Quote gate (2026-12-05) | 62 quotes: 62 exact, 0 not found; no talk quotes | `verify_card_quotes.py` |
| Open texts | all 26 files with text have a full or partial card | INDEX.md |
| Method links | 61 link entries on 25 cards (60 on full or partial cards, one on the abstract card for D006); all point to Methods 1–6; no contradiction link | digests |
| Pool material | 11 new-pattern-candidate entries on 11 cards; 125 proof-device entries (117 on full or partial cards); 115 transferable-technique entries (109 on full or partial cards) | digests |
| Works by period (digest year; all full or partial) | 2010–14: 7 · 2015–19: 13 · 2020–24: 6. Report versions older than the digest year: D006 (2013; published 2015), H009 (2016; 2019), D009 (2017; 2018); D010 is a 2017 report read in its 2019 revision | digests; batch headers |

**Versions read and their pages** (for the card key of `09-evidence-ledger.md`; a reader looking up a journal version must convert):

| ID | Version read | File page against printed page | Published version |
|---|---|---|---|
| D001 | preprint, unnumbered pages [D001 p. 1] | file order only | LNCS 6049, 239–252: not read |
| H001 | diploma thesis, March 2010 | printed = file − 6 in body and appendices; file pp. 3–6 carry Roman numerals [H001 p. 5] | — |
| D002 | ZIB-Report 10-31 | report body p. 1 = file p. 3 [D002 p. 3] | MPC 3(2), 103–163: not read |
| H002 | ZIB-Report 12-27, July 2012 | printed = file − 2 | the report is the publication |
| D003 | ZIB-Report 12-46, December 2012 (TR) | printed = file − 2 | LNCS 7874, 347–354: not read |
| D004 | journal article | file p. 1 = printed p. 99, so printed = file + 98 | the read version |
| H003 | ZIB-Report 14-35, September 2014 | printed = file − 2 | — |
| D005 | author manuscript | file = manuscript page (p. 1 the unnumbered title page) | LNCS 9075, 141–156, and the separate instance appendix: not read |
| D006 | ZIB-Report 13-48, August 2013 (TR) | printed = file − 2 | MPC 7(4), 367–398: not read |
| D007 | ZIB-Report 15-24 (TR) | printed = file − 2 | LNCS 9125, 181–192: not read |
| H004 | ZIB-Report 15-26, April 2015 (TR) | printed = file − 2 | book chapter, 37–53: not read |
| H005 | ZIB-Report 15-60, dated 29 February 2016 | file = printed | — |
| D008 | author manuscript | file = manuscript page (p. 1 the title page) | MPC 9(2), 231–296: not read |
| H006 | ZIB-Report 17-12, revision of 4 September 2017 (release 4.0.1) | printed = file − 2 | — |
| H007 | ZIB-Report 17-61, December 2017 | printed = file − 2 from file p. 3 | — |
| D009 | ZIB-Report 17-34, July 2017 copy, 29 pages with its appendix (TR) | printed = file − 1 on numbered pages | the 6-page proceedings paper (OR 2017, 165–170) and the revised report listed on OPUS: not read |
| H008 | ZIB-Report 18-26, 2 July 2018 | file = printed | — |
| D010 | ZIB-Report 17-56, March 2019 revision | printed = file − 2 | MPC 11(4), 675–702: not read |
| H009 | ZIB-Report 16-45, November 2016 | printed = file − 2 | J. Comput. Math. 37(6), 866–888: not read |
| H010 | ZIB-Report 19-17, April 2019 | printed = file − 2 | — |
| D011 | journal article; the file carries no journal folios [D011 p. 1] | journal page = file + 240, inferred from the 21 file pages in order and the issue range pp. 241–261 in INDEX.md | the read version |
| H011 | ZIB-Report 20-10, 30 March 2020 | file = printed | — |
| H012 | doctoral thesis (DepositOnce) | printed = file − 8 from the introduction (file p. 9 = p. 1); file pp. 3–8 = pp. i–vi | — |
| D012 | journal article extract | journal page = file + 442 | the read version |
| H013 | arXiv:2112.08872v1 | file = printed | — |
| D013 | arXiv:2303.07101v1 | file = arXiv page | TOMS 49(2), 22:1–22:21: not read |

Sources of the offsets: the page-mapping lines of the batch files c01–c07, c3-01, c3-02, b01, b02 and s01.

**What the reading changes in scope.** SKILL.md's keys already pointed into the doctoral thesis, the diploma thesis and several reports. The cards now read every open text in full or in part, including the works SKILL.md cites only by key or not at all: both MIPLIB papers, the 2012 SCIP tutorial report, the SCIP 4.0, 5.0, 6.0 and 8.0 reports, the reoptimization paper, both SCIP-Jack texts, the 2015 structure-based heuristics chapter and the 2019 degeneracy report. Nothing on the cards covers the COPT years (§11).

---

## 2. Evidence per existing method

Counts are distinct works whose digest links the method (E = evidence, V = variant, C = contradiction), first as in the digests, then as used here after leaving out the links that rest on sealed content. *Studies* merges the version groups of the header. *E by period*: 2010–14 / 2015–19 / 2020–24.

| Method | Digest links (E / V / C) | Used here (E / V) | Studies | E by period | Say–do after the full texts |
|---|---|---|---|---|---|
| M1 Fair accounting before belief | 4 / 4 / 0 | 4 / 4 | 7: fair nodes; strong branching with propagation; lookahead; cloud branching; multi-aggregated branching; start heuristics; the 7.0 release tables | 0 / 3 / 1 | ✅ stated and practised 2017–2020; raw nodes only in 2012–14; re-applied to his own 2014 method in 2020 |
| M2 A partner's models pick the problem; the remedy stays generic | 3 / 1 / 0 | 2 / 1 | 2 (presolve; the SAP account), one partner line; variant MIPLIB 2017 | 0 / 2 / 0 | ✅ 2010–2016; the partner-set gains are measured as a bundle |
| M3 Show the ceiling with the full-cost version, then cut it | 4 / 3 / 0 | 4 / 2 | 2 lines: lookahead (with Schubert), clouds and degeneracy (with Berthold and Salvagnin); variants: presolving levels, GCG's strong-branching hierarchy | 0 / 2 / 2 | ✅ 2017–2020; both lines joint |
| M4 Default by evidence, option by niche | 7 / 5 / 0 | 7 / 5 | 8: strong branching with propagation; multi-aggregated branching; start heuristics; cycle detection and Locks; degeneracy-aware hybrid; lookahead; GCG 2010; PaPILO in SoPlex (team) | 1 / 4 / 2 | ✅ 2010–2020 |
| M5 Isolate first, then integrate | 8 / 5 / 0 | 8 / 5 | 10: GCG pricing; strong branching with propagation; multi-aggregated branching; presolve; start heuristics; cloud branching; and the variants MIPLIB 2010, reoptimization, SCIP-Jack, SCIP 8.0 (team) | 2 / 5 / 1 | ✅ 2010–2020 |
| M6 Wire in what the solver already knows | 13 / 3 / 0 | 13 / 3 | 10: GCG; strong branching with propagation; multi-aggregated branching; presolve dominance; start heuristics; cycle detection and Locks; clique-table presolve; degeneracy; and the variants reoptimization, SCIP-Jack | 2 / 8 / 3 | ✅ 2010–2020 |

### Method 1 · Fair accounting before belief

- **Strongest practice.**
  - The measure. An oracle "given the current LP solution, does nothing else than returning a variable to branch on." [D009 TR p. 5]; the hidden branches are recreated, two nodes per strong-branching cutoff and one or two per domain reduction by the solver's convention [D009 TR p. 5], formalised as Lemma 2.1: η + 2ν + 2ξ when the surviving bound is applied at the current node (SCIP) and η + 2ν + ξ when the surviving child is created [H012 pp. 62–63]; a recount of all 936 rule–instance rows of the report's appendix reproduces its fair counts [D009 TR pp. 8–29]; the thesis extends the count to lookahead [H012 pp. 96–97].
  - Rules compared on 156 instances: against pseudocost branching, full strong branching's decisions cut fair nodes by 59 % and its side-effects a further 84 % [D009 TR p. 6; H012 p. 66 (153 instances)]; reliability branching reports almost five times the nodes of full strong branching but only about 34 % more fair nodes, and hybrid branching, fastest at 34.20 s, about 23 % more fair nodes than strong branching with propagation [D009 TR pp. 6–7]; the thesis gives hybrid 33.1 s against 78.7 s for full strong branching at 1,507 against 1,251 fair nodes [H012 p. 67]. One instance reverses the ranking: on 30n20b8 full strong branching reports 3 nodes against pseudocost branching's 5, but 1,107 fair nodes after 552 domain reductions [D009 TR p. 8; H012 p. 266].
  - Turned on his own method. In 2017 strong branching with propagation reduced raw nodes by 5 % in the report's prose and fair nodes by about 1 %; the displayed means (203.44 → 190.97 raw, 1,301.82 → 1,287.02 fair) give 6.13 % and 1.14 % [D009 TR p. 6]. The thesis re-analysis of the sandbox runs gives 25.2 % fewer raw and 14.4 % fewer fair nodes on 401 jointly solved runs [H012 p. 78], so about 43 % of the raw reduction came from side-effects (derived).
  - In joint studies. Cloud filtering in full strong branching adds 13.0 % raw nodes while fair nodes fall 3.3 % [H010 p. 16]: the skipped LPs removed side-effects, not good decisions [H010 pp. 16–17]; the full cloud rule saves 34 % of strong-branching LPs at 6.3 % more raw nodes, with raw nodes, fair nodes, strong LPs and LP iterations in one table [H010 pp. 23–24]; the 6.0 report's preliminary lookahead experiment gives nearly 40 % fewer raw and 35 % fewer fair nodes [H008 p. 17]; full lookahead in the thesis sandbox (SCIP 6.0), with the extended product score, on the 65 MMMC instances with branching that every compared rule solved within 2 h, 52.6 % fewer raw and 40.2 % fewer fair nodes than full strong branching at 348.0 s against 59.0 s [H012 pp. 103–105]; the 7.0 report compares lookahead scores on time, tree size and fair nodes together [H011 p. 21].
  - Corrections printed: the student's preliminary rule used a weaker full-strong scoring baseline, corrected before the updated results [H012 p. 85]; a bug fix in the earlier cloud strong-branching implementation that had biased its results [H012 pp. 129–130].
- **Stated.** "Therefore, looking at the tree size alone, as the solver reports it, may lead to wrong conclusions." [H012 p. 60]; "When comparing node numbers between different branching rules, we must only take into account instances solved to optimality within the time limit by all of the rules." [D009 TR p. 4]; "We propose a new measure for the quality of a branching rule that distinguishes tree size reductions obtained by better branching decisions from those obtained by such side-effects." [D009] (abstract); the thought experiment of a rule that solves both child sub-problems itself and records a one-node tree [D009 TR pp. 3–4; H012 p. 60].
- **Say–do update.** ✅ unchanged, now dated: the 2012 report and the 2014 article count raw nodes and say the counts include pruning and tightening effects [D003 TR pp. 6–7; D004 pp. 5–8, 9–13]; the measure appears in 2017 [D009 TR pp. 3–7]; the joint 2019 study uses it, credited to Gamrath and Schubert [H010 pp. 17, 40]; the 2020 thesis applies it to his own 2014 method [H012 pp. 69, 78].
- **Variants.** (a) A decision-level measure without fair nodes: how often the new candidates win the selection (39 % of branching choices on the scheduling instances, the first at the root in 85 % of them) and how large the best ordinary variable's gain is (22 % of the chosen disjunction's gain) [D005 p. 11]. (b) A start heuristic's side channel: on hard pairs where the heuristics find no solution, solve time still falls 3.1 %, and a rerun with the heuristics' conflict generation switched off loses about one third of the solve-time gain [D010 p. 27; H012 pp. 227–228]; side-effects are priced by a rerun, not counted. (c) The 7.0 release table also shows node means on subsets that include time-outs, beside a both-solved row [H011 pp. 5–6]; the both-solved row is the one his rule licenses.
- **Proposed text.**
  - Practice: add the rule comparison (59 % and 84 %; reliability almost five times the raw nodes but about 34 % more fair nodes) [D009 TR pp. 6–7] and the 30n20b8 reversal [D009 TR p. 8]; give the 2017 figure for his own method with both values (*5 % fewer nodes in the text, 6.13 % from the table means; about 1 % and 1.14 % fewer fair nodes*) [D009 TR p. 6]; add the joint cloud result [H010 p. 16].
  - Step 3: *Report fair nodes beside nodes, time and solved counts, and list the instances on which raw and fair counts rank the rules differently* [D009 TR pp. 8–29]. Claim audit (2026-12-06): the side-effect share is on [D009 TR p. 6], solved counts are the thesis protocol's [H012 pp. 56–58] (the report keeps only jointly solved instances), and listing the rank reversals is this skill's addition to the report's per-instance appendix.
  - Limitations: replace *strong-branching-type side-effects only* with *counting covers strong branching and lookahead* [H012 pp. 62–63, 96–97] and *for a start heuristic, the side channel (conflicts from failed calls) is priced by a rerun with it switched off* [D010 p. 27].
  - Keys: the ZR 17-34 page (§3.3).

### Method 2 · A partner's models pick the problem; the remedy stays generic

- **Strongest practice.**
  - The partner's set and measure: "SAP provided a benchmark set of small, medium, and large MIP instances derived from various SNP real-world scenarios." [H009 p. 4]; models up to 30 million variables and constraints [H009 p. 6]; customers expect about four hours in batch mode and a few minutes interactively [H009 p. 8]; the primary measure is the best primal bound at the customer's limit, read in quality classes (proven optimal, gap below 1 %, below 10 %, other feasible, none) and as primal-gap trajectories on time normalised by each instance's limit [H009 pp. 19, 21, 29]; per-instance limits from 30 to 7,200 s [H009 p. 29].
  - A generic remedy through a proxy: binaries with no constraint-derived upper restriction stand for production start-ups in an extension of Berthold and Hendel's shift-and-propagate, enabled by default in SCIP [H009 p. 13]; structure the planners' splitting does not see becomes visible to the MIP engine only after presolve [H009 pp. 8, 21].
  - Presolve first on the partner set, then on public sets: the reductions were developed with supply-chain models as the first target, and the paper asks how much traction they keep in a mature general presolver [D006 TR pp. 3–4, 16, 18–19]. On 41 supply-chain models shifted time fell from 1,000.8 to 527.0 s and solves rose from 15 to 17 [D006 TR pp. 18, 24]; on the 168 MMM models 334.9 → 317.1 s, with the 129 models whose reductions did not change at 346.4 against 346.6 s and the 39 with additional reductions at 299.4 → 235.9 s (21 %) [D006 TR p. 18]; "Restarts were disabled to prevent further calls of presolvers during the solving process, thereby ensuring an unbiased comparison of the methods." [D006 TR p. 16]; "For the MIPLIB instances we obtain a speedup of 20 % on affected instances while not degrading the performance on the remaining problems." [D006] (abstract).
  - Release over release on the partner set: five SCIP releases from 1.2.0 to 3.1.0 compared by the partner's measure; from 2.1.0 customized settings reduce costly probing with few reductions; one LP of more than five million variables and constraints still missed its limit in the last release [H009 pp. 19–20].
  - Low-payoff work printed: Devex beat steepest edge through cheaper iterations on the partner workload, and long-step ratio testing gave little aggregate benefit [H009 p. 16].
- **Stated.** Real scenarios expose bottlenecks that public sets miss [H009 p. 4] (paraphrase); the abstract's 20 % on affected MIPLIB instances without degrading the rest [D006] (abstract).
- **Say–do update.** ✅ unchanged for 2010–2016. The full texts settle SKILL.md's *inferred* limitation: the presolve paper switches its three techniques on as a group and reports their reductions separately, so its time figures are a combined effect [D006 TR pp. 16–18, 23–24], and the SAP release comparison bundles code and settings changes [H009 pp. 19–21].
- **Variants.** The MIPLIB 2017 committee starts from a public library and separates the general-purpose benchmark from the application-specific classes and criteria needed for solver choice [D012 pp. 2–3] (committee work; the public set's role in Method 2 step 4). The do-no-harm guard also appears outside the partner context: the two 2015 start heuristics cost 0.04 s, 0.30 % of presolve-plus-root time, on the 186 models they did not affect [H004 TR pp. 13–14].
- **Proposed text.**
  - Limitations: replace *gains attributed without per-technique ablation (03 E3, inferred)* with *the partner-set gains are measured as a bundle: the three presolve techniques switched together, the releases compared with code and settings changed together* [D006 TR pp. 16–18, 23–24; H009 pp. 19–21].
  - Step 1: add *the deadline-quality classes and the primal gap over normalised time* [H009 pp. 19, 21, 29].
  - Step 4: add *report the driver models, the affected public instances and the untouched public instances together, and the cost on instances the component does not affect* [D006 TR pp. 16–18; H004 TR pp. 13–14].

### Method 3 · Show the ceiling with the full-cost version, then cut it to the affordable part

- **Strongest practice.**
  - Lookahead (with Schubert). The full rule's potential in the sandbox (SCIP 6.0), with the extended product score, on the 65 MMMC instances with branching that every compared rule solved within 2 h (52.6 % fewer raw and 40.2 % fewer fair nodes than full strong branching) at 348.0 against 59.0 s [H012 pp. 103–105]; the cost cut by ranking candidates with strong-branching scores and looking deeper only for the best few, reusing scores [H008 p. 17; H012 p. 107]; evaluations reused within a call when both branch orders impose the same bounds, saving 5.5 % of time [H012 pp. 108–109, 113]; a candidate filter that raised fair nodes by 13.4 % [H012 p. 114]; in 7.0, cached grandchild results, screening after the child evaluations and reliable pseudocosts [H011 p. 21]; abbreviated lookahead on MMMC with more than 20 % smaller trees at almost 20 % more time, the comparator left implicit [H011 p. 21]; full lookahead called computationally prohibitive, routine use inside hybrid branching viewed sceptically, selective triggering and learned imitation proposed [H012 pp. 126–127, 232].
  - Clouds and degeneracy (with Berthold and Salvagnin). OBBT-style intervals at the medium level of detail as the ceiling, a level that gives all the information needed to assess cloud branching's full potential [H010 p. 27], then cheaper samplers: at the same level random sampling uses 3.9 LPs per call for a 24.2 % candidate reduction, OBBT 125 LPs for 26.2 % [H010 p. 30] (the highest level, exact intervals for all integer variables, is not in that table); the fuller activity-based tightening dropped: "a reduced domain alone provides no benefit to the cloud sampling procedure." [H010 p. 29; H012 p. 163]; full strong cloud branching solves 35 more pairs and saves 19 % time and 38.5 % of strong LPs on hard pairs [H010 p. 33] (thesis: 12.4 % oneopt and 18.4 % hard time [H012 p. 168]); for hybrid branching the sampling costs more than it saves, so only cheap basis statistics enter the default rule: they reweight the scores and skip strong branching at highly degenerate nodes [H010 pp. 34–36; H012 pp. 170–171, 174]; shipped below the root in 7.0 [H011 p. 18].
- **Stated.** The quote of [H010 p. 29] above; full lookahead prohibitive [H012 p. 126] (paraphrase).
- **Say–do update.** ✅ unchanged; both lines are joint work [H008 p. 37; H011 p. 40; H012 pp. 85, 129–130].
- **Variants.** The presolving levels escalate from cheap to expensive work only when the yield falls short [H005 p. 6], credited to him [H005 p. 26]: effort tiering without a full-cost ceiling, which belongs to Hh2 (§2.7). GCG's strong-branching hierarchy (a cheap score, then child LPs without pricing, then priced child LPs for the finalists) is Oliver Gaul's code [H013 pp. 72, 83]: a team analogue, not his evidence.
- **Proposed text.**
  - Practice: add the sampling figures and the dropped tightening [H010 pp. 29–30].
  - Limitations: *the memory-limited and massively parallel niche is proposed in 2014, 2018 and 2020 without an experiment* [D004 pp. 13–14; H008 pp. 16–17; H012 pp. 83, 126].

### Method 4 · Default by evidence, option by niche

- **Strongest practice.**
  - Strong branching with propagation: "Therefore, the new method is used by default in SCIP 3.1." [D004 p. 14], after a smaller gain under the default hybrid rule, 326.1 → 313.1 s (4 %) over all 168 MMM instances, and about 3 % less time and 7 % fewer nodes on the 118 common solves [D004 pp. 12–13]; in the thesis 5.8 % less oneopt time and 9.8 % less hard time in chapter 3, given as 11 % in chapter 8 [H012 pp. 82, 230].
  - Multi-aggregated branching, against the full strong branching it extends (no run against the default hybrid rule) [D005 pp. 8–9]: the scheduling win in the default environment (126 → 135 of 263 solved; 17 % less time and 37 % fewer nodes on 122 common solves) [D005 p. 11] against the general-set loss (26 % more time and 6 % more nodes on 49 common solves) [D005 p. 12]: "We see our results for general MIPs as an important negative result" [D005 p. 13]; in SCIP since 3.2 for the classes where it pays [H005 p. 10; H012 p. 194], with the preconditions for broader use named: cheap detection of useful substitutions, propagation and conflict support for general disjunctions, cheaper LP row updates [H012 p. 194].
  - Components he wrote for 4.0 [H006 p. 74]: cycle detection in the variable-bound graph ships off because on standard MIP benchmarks it found only redundant bounds, and adding clique-derived arcs would make the search too costly [H006 p. 9]; Locks ships on, solving 72 against 70 of the 87 MIPLIB 2010 benchmark instances and running 3.7 % faster [H006 pp. 25–26].
  - 5.0 [H007 p. 37]: "The clique table analysis is enabled by default in SCIP 5.0." [H007 p. 10], after 1.8 % overall and 5.7 % on [100,7200] in the team's integration test [H007 p. 10]; "The updated clique and variable bounds heuristic are both enabled by default in SCIP 5.0." [H007 p. 22] with mean time unchanged but four more solves, 3 % lower primal integral and 11 % less time to the first solution (COR@L subset: 4 % less time, 10 % lower primal integral) [H007 p. 22]; the conservative, objective-free variable-bound variant ranked last on every criterion but solution count and was left out of the default [D010 p. 20]; on hard pairs the three heuristics cut first-solution time by 21.2 %, primal integral by 13.8 % and solve time by 8.3 % [D010 pp. 26–27].
  - Degeneracy-aware hybrid branching: on by default below the root, while standard hybrid branching keeps the root for its bound changes that can trigger a restart; 18.6 % faster on the roughly 30 % of internal observations it affected at integration [H011 p. 18]; "Degeneracy-aware hybrid branching is enabled by default in SCIP 7.0." [H011 p. 18].
  - The thesis's three defaults in 7.0 with their releases of inclusion (3.1, 5.0, 7.0) [H012 pp. 83–84, 174, 228, 231].
  - Already in 2010: a whole-tree Farkas-pricing gain motivates a default change for the next GCG release, while class-dependent reduced-cost results keep the general cap and get separate root and non-root controls [H001 pp. 116, 120–123]; whether decomposition can be detected and selected profitably for enough general MIPs is left open [H001 p. 134].
  - Scope stated with the result: "Hence, this improvement only impacts performance when using SoPlex as a standalone LP solver." [H008 p. 21], for the aggregation presolver credited to Miltenberger and him [H008 p. 37].
- **Stated.** The quotes of [D004 p. 14] and [D005 p. 13] above.
- **Say–do update.** ✅; the record now reaches back to 2010 [H001 pp. 116, 120–123] and includes components of his that ship switched off [H006 p. 9].
- **Variants.** (a) A start heuristic made default on its own measures (primal integral, time to the first solution, solved count) while mean time is flat, with 4 % less time on the test set's COR@L-derived instances [H007 p. 22]; the joint paper reads the same measures, with solve time 2.4 % lower overall [D010 pp. 26–27]. (b) GCG 2010: branch-and-cut remains the path without a block description, gains are reported on structured classes and broad activation is left for later [D001 pp. 5, 9–11]. (c) The multi-aggregation paper announces availability in the next release on the strength of the class win; its later default status is not in the paper [D005 pp. 12–13]. (d) Team: PaPILO ships as an option in SoPlex 6.0 while the previous presolver stays default [D013 p. 13]; the 8.0 tables report hard and affected subsets and differential time-outs [D013 pp. 4–5].
- **Numbers with two values.** The degeneracy-aware rule on the same 521 affected of 1,693 both-solved pairs: 19.4 % less time (113.0 → 91.1 s), which the report's conclusion states as a 24.1 % speedup, in the 2019 report [H010 pp. 36–37]; 15.3 % in the thesis [H012 p. 173]. The 7.0 report's 18.6 % is a separately reported speedup from integration-time runs on the roughly 30 % of its MIP test set affected; it gives no times, so its overlap with these pairs and its reduction equivalent are unconfirmed [H011 p. 18]. The hard-time gain of strong branching with propagation: 9.8 % [H012 p. 82] and 11 % [H012 p. 230].
- **Proposed text.**
  - Practice: add cycle detection (off) and Locks (on) [H006 pp. 9, 25–26, 74], the 5.0 defaults [H007 pp. 10, 22] and the 2010 GCG default change [H001 p. 116].
  - Step 2: *for a primal heuristic read the primal integral, the time to the first solution and the solved count; a default can rest on them when mean time is flat* [H007 p. 22; D010 pp. 26–27]. Claim audit (2026-12-06): the measures rest on both cards; the flat-time default is one case, the 5.0 release [H007 p. 22], so SKILL.md labels it as this skill's reading.
  - Step 3: support *scoped by what the old rule still contributes (below the root only, when root side-effects matter)* with [H011 p. 18], and add the earlier forms: separate root and non-root pricing controls [H001 pp. 119–121] and lookahead confined to the upper tree in the 6.0 experiment [H008 p. 17].
  - Say–do: the release question (§3.2 item 6).

### Method 5 · Isolate first, then integrate

- **Strongest practice.**
  - 2010: root-only Farkas and reduced-cost pricing timed apart from unrelated work under their own time limits, then selected variants retested on the full tree, where some change rank [H001 pp. 66, 71, 115–123]; root and non-root pricing profiled separately [H001 pp. 119–120].
  - 2012–14: shadow calls. After each standard strong-branching call the propagated variant runs on the same variable and its results are recorded, not fed back; instances with fewer than ten calls are dropped [D003 TR p. 5; D004 p. 5]; calls are classified by cutoff, better bound or same bound [D003 TR pp. 5–6]; then sandbox, default full strong branching and default hybrid branching [D004 pp. 9–13]; the thesis adds the restored basis between the two calls [H012 p. 73].
  - 2015: multi-aggregated branching in a pure environment (known optimum; cuts, heuristics, propagation, restarts and conflict analysis off) and in the default one; on general MIPs nodes fall 13 % in the first and rise 6 % in the second [D005 pp. 9, 12]; presolve compared with restarts off and its reductions reported apart from total time [D006 TR pp. 16, 18, 23].
  - 2015–19: start heuristics isolated before default runs: "Note that the classification is done individually for all three variants and the sets of affected instances differ significantly so that the times should not be compared directly." [H004 TR p. 13]; "all variants were run one after the other, without applying primal solutions found by one of the variants during the process." [D010 p. 18]; root-only runs before the six-seed default runs [D010 pp. 11, 24–27].
  - 2019: a sandbox with the optimum as cutoff and the heuristics off, the expensive intervals computed in both arms because restoring the LP solution can still change the solver's state [H010 p. 16; H012 p. 145]; then timed default runs without a known cutoff over five seeds [H010 p. 32].
- **Stated.** "First, we measured the success in its immediate task." [H012 p. 230]; the restarts sentence of [D006 TR p. 16] (Method 2).
- **Say–do update.** ✅ unchanged; now from 2010 [H001 pp. 64–76, 115–123].
- **Variants.** Team: phase-specific diagnostic subsets of MIPLIB 2010 [D002 pp. 6–8]; a recorded pricing sequence replayed so that solver outputs cannot change the inputs [D007 TR p. 11]; the LP backend swapped on the sets with work left after presolve [D008 p. 25]; same-base-build comparisons and a proposed common presolved input [D013 pp. 9, 13]. His own 2012 report states no replications for its end-to-end sandbox [D003 TR pp. 5, 7, 11].
- **Proposed text.**
  - Step 3 widened (§5 B): *List the channels through which the component changes the search besides its output (incumbents and cutoffs, conflicts, propagation state, the LP solver's state, presolve re-entry through restarts). In the isolated stage close each channel or give both arms the same side work; in the integrated stage rerun with the main side channel off to price it.*
  - Practice: add the 2010 root-then-tree pricing study [H001 pp. 66, 71, 115–123].

### Method 6 · Wire in what the solver already knows

- **Strongest practice.**
  - The mismatch first: on aflow30a, almost half of 87 processed nodes beat the predicted bound although every strong-branching LP was solved to optimality, and the node LP closed 10 % of the predicted-to-primal gap [D004 p. 3; H012 p. 70]; the node's propagation brought into the trial: "The only difference to “standard” strong branching is that domain propagation is performed before solving the LP." [D003 TR p. 4]; prediction errors on aflow30a fall from 47 % to 17 % [D004 p. 6]; propagation takes under 5 % of trial time [D004 p. 6; D003 TR p. 6].
  - By-products: "With this improvement, probing preprocessing is performed as a side product of SBDP." [D003 TR p. 7]; tighter parent bounds on 94 of 147 instances, 3.15 per call when both children survive [D004 p. 8]; trial LP solutions rounded: incumbents improved on 19 instances, 53 solutions and 8 first solutions [D004 pp. 12–13]; the up child evaluated first because about 69 % of infeasible trial children were up children [D004 p. 8].
  - Presolve records: the stored multi-aggregations of eliminated integer variables as branching candidates [D005 pp. 5–8; H012 pp. 180–184]; conflicts from preceding presolve rounds used for binary dominance fixings [D006 TR p. 13].
  - Stored structures: "Thereby, fixings are determined based on the predicted impact they have on the subsequent domain propagation." [H004] (abstract); the clique table, the variable-bound graph and the locks choose order and direction [D010 pp. 5–6, 16–17, 21; H004 TR pp. 6, 9]; the clique table's implication graph gives aggregations and fixings in presolve [H007 p. 10]; the variable-bound graph gives cycle detection [H006 pp. 7–9]; directional locks drive Locks [H006 p. 25]; the partner's start-up proxy is routed into an existing heuristic [H009 p. 13].
  - Basis data (joint): the premise tested before the rule: 385 of 440 final root LPs were dual degenerate [H010 p. 7], with a mean degeneracy rate of 45.8 % at the root and 45.7 % at depth 100 [H010 p. 10]: "While the average degeneracy rate is almost constant during the tree search across the testbed, it can evolve significantly on individual instances, in both directions." [D011 p. 8]; basis statistics then reweight the existing hybrid score [H010 pp. 35–36; H011 pp. 17–18].
  - GCG 2010: SCIP's original-space propagation enforces proper variables, and a callback feeds master bounds into SCIP's pseudocosts [H001 pp. 92–95].
- **Stated.** The quotes of [D003 TR p. 4] and [H004] (abstract) above.
- **Say–do update.** ✅; the record now reaches back to GCG [H001 pp. 92–95] and includes his 4.0 and 5.0 presolve and heuristic code [H006 pp. 7–9, 25; H007 pp. 10, 22].
- **Variants.** GCG reuses SCIP's machinery without a measured prediction mismatch, and the user supplies the structure [D001 pp. 2, 4–7]; reoptimization reuses a tree across model edits with a repair recipe (Witzig's line) [D007 TR pp. 6–8, 16]; SCIP-Jack reuses LP arc values and dual-ascent output (Rehfeldt's line) [D008 pp. 5–6].
- **Proposed text.**
  - Practice: add the by-product figures [D004 pp. 8, 12–13], the 4.0 and 5.0 code [H006 pp. 7–9, 25; H007 p. 10] and the premise test with its counts [H010 pp. 7, 10].
  - Limitations: *modest inside the default hybrid rule*: 4 % in 2014 [D004 pp. 12–13]; 5.8 % oneopt and 9.8 % hard in thesis chapter 3, 11 % in chapter 8 [H012 pp. 82, 230].

### 2.7 Heuristics, taste marks, misreadings and other sections

| Heuristic | Cards | Strongest additions from the full texts | Variant or precision |
|---|---|---|---|
| Hh1 variability, biases | H006, H007, H008, H010, H011, D002, D004, D010, H004, H012 | five seeds per model, a solve counted only if every seed finishes, time averaged over seeds; the propagation changes credited to him and Benjamin Müller also shrink the fastest-to-slowest seed spread from 7.6 % to 5.5 % [H006 pp. 14, 74]; the original encoding and the permuted ones reported apart, seeds proposed for future comparisons to keep model order [H006 pp. 70–71]; "In order to reduce the impact of performance variability [51], each instance is solved five times with different random seed initializations, including seed zero, with which SCIP is released." [H011 p. 4]; MIPLIB 2010 (team): 100 permutations of 67 models, maximum-to-minimum time ratios from 1.29 to 915 [D002 p. 14]; the [H004 TR p. 13] sentence (Method 5) | his 2012 report and the co-signed 2013 and 2015 reports state no replications [D003 TR pp. 5, 7, 11; D006 TR pp. 16, 23; H004 TR pp. 11–14]; the 2014 article adds three permutations [D004 p. 9]; six seeds in 2017–19 [D010 p. 25]; five in 2019 and in the thesis [H010 pp. 16, 32; H012 pp. 55, 167]; widened in §5 E |
| Hh2 effort in tiers | H005, H006, D006, D004, H012, D010, H011 | "Each presolving round starts with running the fast algorithms and only calls medium and exhaustive ones, if the reductions obtained by presolving so far are not enough to trigger another presolve round." [H005 p. 6], credited to him [H005 p. 26]; "Consequently, the FINAL presolving level is always the last one and never triggers another round of presolving." [H006 p. 20], presolve levels credited to him [H006 p. 74]; extra presolve work scheduled conservatively on shared data structures [D006 TR p. 16]; the up child first and a stop at the first infeasible child [D004 pp. 7–8]; children before grandchildren [H012 pp. 91–92]; the cheaper start heuristics first so that their incumbent gives the costlier one a cutoff [D010 p. 25; H012 pp. 207, 224]; strong branching skipped at highly degenerate nodes [H011 p. 18] | widened in §5 F |
| Hh3 instrument, assert | H002, H001, H006 | team guidance: a debug build with assertions and a known optimum to catch code that cuts it off, plus settings-based regression tests [H002 pp. 18–19, 22]; GCG revalidates the columns created since a node's last deactivation and fixes violators locally [H001 pp. 92, 97]; propagation marks buffered and restored around probing: "To this end, all marked constraints are buffered when probing is started and this information is restored when probing ends." [H006 p. 13] (with Müller [H006 p. 74]) | *practice only* becomes card-supported; widened in §5 G |
| Hh4 generic in a maintained framework | D001, H001, H002, H003, D008, D013 | "We maintain two SCIP instances, one for the original, one for the extended" [D001 p. 4]; "The concept of pricing solvers was added to the project by the author of this thesis." [H001 p. 54]; SCIP's existing separators reached through an adapter [H001 pp. 109–110]; a specialised knapsack pricer through the same interface: 220.1 → 84.3 s and time-outs 9 → 1 on the small p-median sets [H001 p. 124; D001 p. 9]; SCIP-Jack (team): the legacy model and routines kept as plugins while the maintained solver supplies cut storage, aging and the tree [H003 pp. 4–5]; "This glue code consists of an additional class with a function that issues calls to include all SCIP plugins required for the sequential version of the code." [D008 p. 26] | specialised codes expected to win [D001 pp. 8, 11] |
| Hh5 clean comparisons | H001, D010, D006, H010 | small sets for tuning and complete sets for the comparison with SCIP, because the small sets were partly selected on GCG's performance [H001 p. 41]; equal set weights in the overall means [H001 p. 43]; isolated variants without shared incumbents [D010 p. 18]; restarts off [D006 TR p. 16]; the same side work in both arms [H010 p. 16] | — |
| Hh6 partner numerics | H009, D002 | infinity raised from 10^20 to 10^30, a safety threshold of 10^15 for special handling, reliability checks with recomputation for incremental activities, row feasibility relative to the largest contribution [H009 p. 18]; coefficients from 10^-3 to 10^7 [H009 p. 7] | project-team work; MIPLIB's instability indicators (team) [D002 p. 8] |
| Hh7 numbered questions | D004, H010, H012, D005 | "How does the strong branching effort change?" [D004 p. 4]; three numbered research questions, each matched to an experiment [H010 pp. 4–5]; numbered questions in chapters 3–5 [H012 pp. 72, 86, 131]; two research questions and chapter claims with publication credits in the introduction [H012 pp. 10–13]; a separate section for the general-case loss [D005 pp. 12–13] | — |
| Hh8 release engineering, attribution | H005, H006, H007, H008, H011, H013, D012 | per-feature credit sections in every release report from 3.2 to 8.0 (§9); "In the following we try to make the corresponding contributions of the authors and possible contact points more transparent." [H013 p. 82]; the 5.0 protocol: 666 public models screened to 417 by solvability across versions and five seeds, instance–seed pairs as observations, shifts of 1 s and 100 nodes, brackets by the slower time [H007 pp. 6–8]; affected = different dual simplex iteration counts [H008 p. 12; H011 p. 5]; testing on solvable subsets can underestimate gains on newly solvable instances [H011 p. 4]; the release comparison measures the combined release [H011 pp. 5–6]; MIPLIB 2017 committee member, 76 instances from his submissions after cleanup [D012 pp. 2, 8] | MIPLIB 2010 was his first PhD project at ZIB [H012 p. 3]; widened in §5 H |
| Hh9 student prototypes | H008, H012, D005 | the 6.0 credit sentence for lookahead [H008 p. 37]; the thesis credits Schubert's preliminary rule and corrects its weaker baseline [H012 p. 85]; Melchiori's preliminary version credited [H012 p. 177], and she is a coauthor of the paper [D005 p. 1] | — |

- **Taste marks.** 1 (faster where improvement is needed): the three defaults [H012 p. 231]; hard subsets defined and reported beside the full set [H012 p. 58; H010 p. 32]. 2 (a gain credited to its cause): [D009 TR pp. 6–8; H010 p. 16; D010 p. 27]. 3 (real models pose the problems; public sets guard): [H009 p. 4; D006 TR pp. 16–18]. 4 (generic; structure-specific only with detection or as an option): [H012 p. 194; H001 p. 134; H006 p. 9]. 5 (candour about size and limits): "We see our results for general MIPs as an important negative result" [D005 p. 13]; "The average gap is higher when grouping 64 constraints, however, this is caused by one single instance for which the master problem at the root node could not be solved within the time limit of one hour so that just a trivial dual bound is obtained, leading to a gap of more than 70 percent." [D001 p. 11]; the standalone-only scope [H008 p. 21]; raising the strong-branching iteration limit did not help the hybrid rule [D004 p. 12]; low-payoff changes and a missed deadline printed [H009 pp. 16, 19]. 6 (the measure follows the user's goal): [H009 p. 19; H007 p. 22; D010 pp. 25–27]. 7 (repeatable): build hashes in the thesis protocols [H012 pp. 65, 77] and in the 2014 article [D004 p. 8].
- **Common Misreadings.** 1: SAP funded his ZIB position [H012 p. 3] and the cooperation began in 2010 [H009 p. 4]. 3: GCG needs a user-supplied structure [H001 pp. 34, 40; D001 p. 4]. 4: tree-size estimation and clairvoyant restarts are credited to Anderson, Le Bodic, Hendel and Pfetsch [H011 p. 40].
- **Inner Tensions.** 1 (generic against tailored): specialised codes expected to win [D001 pp. 8, 11] and a specialised pricer plugged into the generic interface [H001 p. 124]. 3 (protocol against reports): §3.2 item 8.
- **Mentor Voice.** Plain statements of his own share [H001 p. 54]; acknowledgments that thank SAP for funding and record that I²DAMO hired him to manage the 7.0 release [H012 p. 3].
- **Academic Lineage.** Lübbecke and Marc Pfetsch steered the diploma topic, Lübbecke supervised, Tobias Achterberg gave implementation hints [H001 p. 5].
- **Research Trajectory.** §8 and §3.2 item 13.

---

## 3. Variants and contradictions

### 3.1 Contradiction links

None: no digest link of the 61 is a contradiction, and no card contradicts a method of SKILL.md. The variants are listed under each method in §2.

### 3.2 Claims of SKILL.md that the full texts change or sharpen (full texts win over web snippets and abstracts)

1. **Method 1, practice (ZR 17-34).** *5 % fewer nodes became about 1 % fewer fair nodes (ZR 17-34 p. 4)*: the figures are on [D009 TR p. 6] (printed p. 5 of the July 2017 copy; the revised report on OPUS was not read), and the displayed means give 6.13 % and 1.14 % [D009 TR p. 6]. Change: give both values and the card page.
2. **Method 1, limitation.** *Strong-branching-type side-effects only*: the count is extended to lookahead [H012 pp. 96–97], and for start heuristics the conflict side channel is priced by a rerun [D010 p. 27; H012 p. 228].
3. **Method 2, limitation.** *Gains attributed without per-technique ablation (03 E3, inferred)*: supported by the full texts [D006 TR pp. 16–18, 23–24; H009 pp. 19–21]; drop *inferred* and cite the cards.
4. **Method 3, limitation.** *The parallel niche is argued, not measured (p. 118)*: confirmed in three texts [D004 pp. 13–14; H008 pp. 16–17; H012 pp. 83, 126]; add the memory niche beside it.
5. **Method 4, practice (degeneracy-aware rule).** Add the 2019 report's value for the same affected subset (19.4 %, stated in its conclusion as a 24.1 % speedup) beside the thesis's 15.3 % [H010 pp. 36–37; H012 p. 173]; the 18.6 % is the 7.0 report's separately reported integration-time speedup on the roughly 30 % of its MIP test set affected, without times, so its overlap with these pairs is unconfirmed [H011 p. 18].
6. **Method 4, say–do (release of the reworked start heuristics).** Three texts give SCIP 5.0 for the reworked versions [D010 p. 27; H007 p. 22; H012 p. 228]; the repository's 4.0 date (note 03) is outside the cards; earlier versions of the bound, clique and variable-bound heuristics are already credited to him in the 3.2 report [H005 p. 26]. Change: *the reworked versions are default from SCIP 5.0 in the papers, the report and the thesis; the repository dates an earlier switch (not checked by the cards)*.
7. **Signature Work Anatomy, strong branching with propagation.** *Abandoned paths: a higher per-LP iteration limit inside hybrid branching (03 E5)*: in the full texts the cap was hit for 9.8 % of children with propagation against 4.9 % without, and raising it did not improve the hybrid rule [D004 p. 12; H012 pp. 81–82]; cite the cards. *Minimum evidence*: the shadow-call statistics are [D003 TR pp. 5–6; D004 p. 6], and the 47 % → 17 % prediction errors on aflow30a come from a rerun of that example with propagation, 87 → 81 nodes [D004 p. 6]; *32.8 % less time on hard instances in 2020 (p. 70)* stands: it is the sandbox comparison of full strong branching with and without propagation on that page (hard subset, 1,077.7 → 724.6 s, checked in the local text; the card does not record the time figures), whose card entry gives 25.2 % fewer raw and 14.4 % fewer fair nodes [H012 p. 78]; keep it with its setting, since the default hybrid rule gains less (below). *Reception: modest inside hybrid branching (p. 75)*: 4 % in 2014 [D004 pp. 12–13]; 5.8 % oneopt and 9.8 % hard in the thesis, 11 % in its conclusion [H012 pp. 82, 230].
8. **Inner Tension 3.** *An 87-instance set called too small (PHD20 p. 46) against the SCIP 3.2 report's progress on those 87*: the 3.2 report itself calls its 87-instance chart a rough performance picture [H005 p. 24], the 4.0 report a rough indication from limited benchmarks [H006 p. 70], and from 5.0 on the release reports use larger base sets with five seeds: 417 and 425 screened models for 5.0 and 6.0, 514 selected by the MIPLIB 2017 method for 7.0 [H007 pp. 6–7; H008 pp. 11–12; H011 p. 4]. *Seeds as a rule against single runs in 2013, permutations added after review (03 E5)*: no replications stated in his 2012 report and the co-signed 2013 and 2015 reports [D003 TR pp. 5, 7, 11; D006 TR pp. 16, 23; H004 TR pp. 11–14] and three permutations in the 2014 article [D004 p. 9]; *after review* is not on the cards. Change: the tension narrows to the 2012–15 reports he wrote or co-signed.
9. **Research Heuristic 3.** *(new; practice only)*: card evidence now exists, as team guidance and in code he co-wrote [H002 pp. 18–19, 22; H001 pp. 92, 97; H006 pp. 12–13, 74].
10. **Signature Work Anatomy, presolving.** *First-authored team papers*: the presolve paper's five names stand in alphabetical order [H009 pp. 10, 22] and its text describes a joint implementation without a division of labour [D006 TR pp. 3–16]; write *team paper (alphabetical byline)*.
11. **Honest Boundary, attribution.** Confirmed by the ledgers [H005 p. 26]; add the per-release credits of §9 so that his share is named by component.
12. **Common Misreading 4.** Confirmed [H011 p. 40].
13. **Research Trajectory.** Add: MIPLIB 2010 as his first PhD project at ZIB [H012 p. 3]; I²DAMO hired him to manage the 7.0 release, which also gave him months to finish the thesis [H012 p. 3]; first-listed author of the 7.0 report [H011 p. 1]; MIPLIB 2017 committee member, 76 instances from his submissions after cleanup [D012 pp. 2, 8]; no code credit in the 8.0 report [H013 pp. 82–83].
14. **Research Heuristic 4, the knapsack pricer.** *Cut p-median time by over 60 % (DIP10 p. 127)*: 220.1 → 84.3 s with time-outs 9 → 1 [H001 p. 124; D001 p. 9]; the card gives the experiment's page (printed p. 118); the key's p. 127 (file p. 133) lies in the summary chapter [H001 pp. 131–134].
15. **Activation Rules (restart facts).** *Restarts off while presolvers are compared* [D006 TR p. 16] and *root strong branching kept for its restart-triggering bound changes* [H011 p. 18]: both confirmed.

### 3.3 Source keys of SKILL.md and the card pages

| SKILL.md key | Card | File page against printed page | Read level |
|---|---|---|---|
| PHD20 | H012 | printed = file − 8 from the introduction: the key's p. 52 is [H012 p. 60], p. 222 is [H012 p. 230], p. i is [H012 p. 3] | partial (chapter level) |
| DIP10 | H001 | printed = file − 6: p. 35 is [H001 p. 41], p. 28 is [H001 p. 34]; p. iii is [H001 p. 5] | partial (chapter level) |
| SEA10 | D001 | preprint pages; the LNCS pages were not seen | full |
| ZR 12-46 (CPAIOR 2013) | D003 | TR: printed = file − 2; the key's p. 3 is [D003 TR p. 5] | partial |
| EJCO14 | D004 | printed = file + 98; p. 108 is [D004 p. 10] | full |
| ZR 13-48 (MPC 2015) | D006 | TR: printed = file − 2; p. 16 is [D006 TR p. 18], p. 2 is [D006 TR p. 4] | partial |
| CPAIOR 2015 (ZR 15-10) | D005 | the supplied author manuscript only: p. 1 the unnumbered title page, file pp. 2–15 = manuscript folios 2–15; ZR 15-10's pages not checked | full |
| SBPH15 | H004 | TR 15-26: printed = file − 2 | full |
| ZR 17-34 (OR 2017) | D009 | TR (July 2017 copy): printed = file − 1; the card has the figures on [D009 TR p. 6], printed p. 5; the key's p. 4 may follow the revised report, which was not read | partial |
| MPC 2019 | D010 | ZR 17-56, March 2019: printed = file − 2 | full |
| SC16 (ZR 16-45) | H009 | printed = file − 2: p. 11 is [H009 p. 13], p. 16 is [H009 p. 18], pp. 16–17 are [H009 pp. 18–19] | full |
| EJCO20 | D011 | journal page = file + 240 (inferred: the file carries no journal folios): p. 244 is [D011 p. 4] | full |
| SCIP32 (ZR 15-60) | H005 | file = printed | full |
| SCIP 6.0 contributions | H008 (ZR 18-26) | file = printed | full |
| SCIP70 (ZR 20-10) | H011 | file = printed | full |
| MIPLIB 2010 · MIPLIB 2017 | D002 · D012 | D002: report body p. 1 = file p. 3; D012: journal page = file + 442 | full |
| reoptimization (cited by DOI) | D007 | TR 15-24: printed = file − 2 | full |
| SCIP-Jack (cited by DOI) | D008; report H003 | manuscript pages; H003 printed = file − 2 | full; partial |
| no key | H002, H006, H007, H010, H013, D013 | §1 | full or partial |

SCIP 9.0, SCIP 10.0, SCIPML14, the COPT-era keys (MIP24, ICIAM23, OR21, EURO22), HP and the commit hashes have no card.

---

## 4. Promotions

**None.** The skill keeps its six core methods. Nine clusters reach three or more distinct works read in full or in part; none passes all four checks as a method distinct from the six.

| Cluster (merged by meaning) | Works read in full or part | 1 Recurrence | 2 Say–do | 3 Executable, non-standard | 4 Exclusivity | Result |
|---|---|---|---|---|---|---|
| 1. Close, equalise or price a component's side channels (incumbents and cutoffs, conflicts, propagation state, LP state, presolve re-entry) | D004, D005, D006, D009, D010, H006, H010 (7; also H012) | ✅ 2012–2019 | ✅ stated [D006 TR p. 16; D010 p. 18] and practised [D010 p. 27; H010 p. 16; H006 p. 13] | ✅ | ⚠ it is Method 1's side-effect idea and Method 5's isolation step carried to more channels | Method 5 step 3 widened; Method 1 variant (§5 B) |
| 2. Know what each deduction certifies (prediction or valid bound; all feasible points, one optimum or improving solutions; local or global; declared coverage) | D004, H001, D005, D006, H006, H009 (6; team analogues D002, D012) | ✅ 2010–2017 | ✅ stated in his sole-authored texts [H001 p. 64; D004 pp. 2, 4, 12] and practised | ✅ | ✗ correctness discipline that every solver developer needs | new heuristic (§5 A) |
| 3. Order and tier the work so that cheap steps screen or avert expensive ones | H005, H006, D004, D006, D010, H011, H012 (7; analogue H013) | ✅ 2012–2020 | ✅ [H005 p. 6], credited to him [H005 p. 26]; [H012 pp. 91–92] | ✅ | ⚠ tiering is common solver engineering; overlaps Method 3 step 3 | Hh2 widened (§5 F) |
| 4. Generic components inside a maintained framework | D001, H001, H002, H003, D008, D013 (6) | ✅ 2010–2023 | ✅ [D001 pp. 1–2, 4; H001 p. 54] | ✅ | ✗ the shared ethos of framework-based solver groups, team-wide at ZIB | Hh4 evidence (§2.7) |
| 5. Keep reused solver state valid (node re-entry, probing, objective changes, parallel commits) | H001, H006, D007, D013 (4) | ✅ 2010–2017, his share in two | ✗ practised, not stated as a rule | ✅ | ✗ standard engineering hygiene | Hh3 widened (§5 G) |
| 6. Release and benchmark protocol (screened sets, seeds as observations, affected and both-solved rows, credit sections) | D002, H005, H006, H007, H008, H011, H013, D012, D013 (9) | ✅ 2011–2023 | ✅ [H011 p. 4] | ✅ | ✗ team protocol, shared with the MIPLIB committees | Hh1 and Hh8 widened (§5 E, H) |
| 7. Give the root its own regime | H001, H008, H011 (3) | ✅ 2010, 2018, 2020 | ✅ reason stated [H011 p. 18]; [H001 pp. 119–121] | ✅ | ⚠ root-specific settings are common | Method 4 step 3 (§2) |
| 8. Default a component on its own task measures | H007, D010, H009 (3) | ✅ 2016–2019 | ⚠ practice; Taste mark 6 states the measure rule | ✅ | ⚠ | Method 4 step 2 (§2) |
| 9. Print losses and scope with the result | D001, D004, D005, H001, H008, H009, D013 (7) | ✅ 2010–2023 | ✅ [D005 p. 13; H008 p. 21] | ✗ not a step | ✗ | Taste mark 5 evidence (§2.7) |

---

## 5. New heuristics

SKILL.md has nine heuristics; the framework's band is 5–10. One cluster is added as a tenth heuristic (A); the others qualify at heuristic level but are written into the nearest method step or heuristic, where they add explanatory power without a duplicate (B–H).

### A. New heuristic · State what each deduction certifies

- **One line**: for every bound, fixing, row or cut a component derives, write down what it preserves (a prediction or a valid bound; every feasible point, at least one optimum, or only improving solutions; locally or globally) and under which termination condition, and use it only where that holds.
- **Cards**: a trial LP stopped at an iteration limit gives a predictive objective that need not be a valid bound, for example when final pivots would undo perturbation [D004 pp. 2, 4, 12]; propagated trial LPs give a bound at least as good only when solved to optimality [D003 TR p. 4; D004 p. 4]; the restricted master's value is kept apart from the certified full-master bound, and a node is pruned only once pricing certifies the dual: "This solution can have a better objective value than the optimal solution of the restricted LP, hence the node must not be pruned." [H001 pp. 53–54, 62–64]; a surviving branch's bound or row is valid locally for improving solutions [D005 pp. 6–8]; the dominance fixings and singleton stuffing guarantee at least one optimum, not every feasible point [D006 TR pp. 10–13; H009 pp. 10–11]; a relaxator's solution enters the enforcement loop only if the relaxator declares that it contains all LP rows [H006 pp. 14–15] (credited to Gally, Gamrath and Müller [H006 p. 74]). Team analogue: "It is important to emphasize that it only checks feasibility of a given solution, it cannot check optimality in general." [D012 p. 22; D002 p. 10].
- **Checks**: §4 row 2. Executable, recurrent 2010–2017, stated in his own texts; it fails exclusivity, hence a heuristic, not a method.
- **Steps**: (1) list the component's deductions; (2) tag each with its guarantee, its scope and the termination condition it needs; (3) apply globally only what holds globally, and keep estimates out of pruning; (4) test with a known optimum in a debug build (Hh3) [H002 pp. 18, 22].
- **Placement**: tenth heuristic. If the editor prefers to stay at nine, fold it into Hh3 as its *assert* part.

### B. Method 5 step 3 widened · Close, equalise or price the side channels

- **One line**: a component changes the search through more than its output; close each channel in the isolated stage or give both arms the same side work, and price the main channel in the integrated stage.
- **Cards**: restarts off so presolvers cannot re-enter [D006 TR p. 16]; isolated variants without shared incumbents [D010 p. 18]; the optimum as cutoff, heuristics off and conflicts from temporary strong-branching children suppressed [D009 TR pp. 5–6]; shadow results kept out of the search [D004 p. 5]; the expensive intervals computed in both arms because restoring the LP solution can still change the solver's state [H010 p. 16; H012 p. 145]; a pre-root heuristic could change later search without contributing a solution, so propagation marks are buffered and restored around probing [H006 pp. 12–13]; the conflict side channel of start heuristics priced at about one third of their solve-time gain [D010 p. 27; H012 p. 228].
- **Checks**: §4 row 1.
- **Steps**: as in the proposed Method 5 step 3 (§2); and in Method 1's limitations, the priced side channel (§2, Method 1).

### C. Method 4 step 3 · Give the root its own regime

- **Cards**: standard hybrid branching kept at the root for bound changes that can trigger a restart, the new rule below it [H011 p. 18]; thousands of columns generated at the root against two to six per later node, hence separate root and non-root controls [H001 pp. 119–121]; lookahead confined to the upper tree in the 6.0 experiment [H008 p. 17].
- **Checks**: §4 row 7.

### D. Method 4 step 2 · Read a component on the measure of its task

- **Cards**: [H007 p. 22]; [D010 pp. 25–27]; the partner's measure [H009 p. 19].
- **Checks**: §4 row 8.

### E. Hh1 widened · Report the spread itself; keep the original order apart

- **Cards**: the seed spread as an outcome [H006 p. 14]; the original encoding and the permutations reported apart, with seeds proposed where model order may carry structure [H006 pp. 70–71]; per-instance permutation distributions (team) [D002 pp. 14–15].
- **Checks**: §4 row 6.

### F. Hh2 widened · Order evaluations so that a cheap failure averts an expensive one, and take the order from shadow statistics

- **Cards**: the up child first, from the 69 % share of infeasible up children, and a stop at the first infeasible child [D004 pp. 7–8]; children before grandchildren [H012 pp. 91–92]; the cheaper heuristics first for their cutoff [D010 p. 25]; a one-shot last presolve tier [H006 p. 20].
- **Checks**: §4 row 3.

### G. Hh3 widened · Revalidate or restore state that a component uses outside its own context

- **Cards**: on node re-entry GCG checks only the columns created since the node's last deactivation and fixes violators locally [H001 pp. 92, 97]; probing restores the propagation marks [H006 p. 13]; team analogues: reversible dual fixings in reoptimization (Witzig's line) [D007 TR pp. 8, 16] and parallel presolve reductions revalidated before a deterministic commit: "Instead of applying results immediately, presolvers return their reductions to the core, where they are applied in a deterministic, sequential order." [D013 p. 13].
- **Checks**: §4 row 5.

### H. Hh8 widened · The release protocol in detail

- **Cards**: screening by solvability across versions and seeds, with the bias it creates stated [H007 p. 6; H011 p. 4]; instance–seed pairs as observations, shifts of 1 s and 100 nodes [H007 p. 7; H011 p. 5]; affected = different dual simplex iteration counts [H008 p. 12; H011 p. 5]; both-solved and one-solved rows [H008 pp. 12–13; D013 pp. 4–5]; the release comparison kept apart from component tests [H011 pp. 4–6, 18–21].
- **Checks**: §4 row 6.

---

## 6. Candidate pool (not promoted)

| Candidate | Cards | Why not promoted | Where it can live |
|---|---|---|---|
| Keep reused solver state valid | H001 pp. 92, 97; H006 pp. 12–13; D007 TR pp. 8, 16; D013 p. 13 (4) | §4 row 5; his share in H001 and H006 only (reoptimization mainly Witzig's [H005 p. 26]; PaPILO implemented by Gottwald [H011 p. 39]) | Hh3 (§5 G) |
| Check answers independently (exact checker; debug solution) | D002 pp. 10–11, 17–18; H002 pp. 18, 22 (2; related transferables D012 pp. 22–26, D013 p. 9) | team practice, not credited to him | Hh3 note; technique inventory |
| Repair a benchmark by re-solving its selection model | D012 pp. 43–44 (1) | committee work, one work | technique inventory |
| Transform problem variants onto one backend, with decoders and objective identities | D008 pp. 14–20, 31–32 (1; related transferable H003 pp. 6–13) | SCIP-Jack, Rehfeldt's line [H005 p. 26] | Hh4 example; technique inventory |
| Transfer local cuts with nodes in distributed search | H003 p. 14 (1) | team, one work: "For general MIP, we only transfer bound changes of variables in the default setting." [H003 p. 14] | technique inventory |
| Structure that appears only after presolve | H009 pp. 8, 21 (1) | already Method 2 step 2 | Method 2 evidence |
| Measure decisions by selection frequency and gain ratio | D005 p. 11 (card prose) | one work | Method 1 variant (§2) |

**Withheld.** One single-card new-pattern candidate stands only on sealed material; it is named in the operator's report of this stage, not here, and waits for the validation that unseals it.

---

## 7. Technique inventory

### 7.1 Proof and analysis devices

He writes few theorems; most devices are validity arguments for a solver step.

- **Counting the hidden tree.** The branching oracle [D009 TR p. 5]; Lemma 2.1 with its two conventions [H012 pp. 62–63]; drawing the tree each convention produces for one infeasible strong-branching child before defining the correction [D009 TR pp. 4–5]; a row-by-row recount of the published fair counts [D009 TR pp. 8–29].
- **Relaxation dominance.** A propagated child LP gives a bound at least as high when solved to optimality [D003 TR p. 4; D004 p. 4]; prediction against valid bound under iteration limits [D004 pp. 2, 4, 12].
- **Probing by-products.** The interval hull of the two propagated child domains is valid at the parent, as in Savelsbergh's probing [D004 p. 8; D003 TR pp. 6–7]; an infeasible child gives the complementary bound at the parent, two cutoff children prune it [D004 pp. 7–8; D005 pp. 6–8].
- **Disjunctions from presolve records.** An integer affine substitution gives a valid split; nested substitutions flattened to active variables [D005 pp. 5–7; H012 pp. 180–184].
- **Dominance and stuffing.** The exchange argument (Lemma 1, Theorem 1) with conditional activity bounds, and conflict literals for binary fixings [D006 TR pp. 6–13]; singleton stuffing as a one-row continuous knapsack [D006 TR pp. 5–6; H009 pp. 10–11].
- **Graph arguments in presolve and propagation.** Sign-aware composition along variable-bound paths gives a bound or an infeasibility certificate [H006 pp. 7–9]; in the implication graph, mutual reachability gives equality and a path to the complement a fixing, with a second Tarjan pass from the last node of the topological order and cliques traversed implicitly after Achterberg's observation [H007 p. 10]; a clique partition always exists because singletons are cliques [H004 TR pp. 9–10].
- **Decomposition.** Minkowski–Weyl, discretization and aggregation of identical blocks, and the chain compact LP bound ≤ master bound ≤ MIP optimum [H001 pp. 17, 23–28; D001 pp. 3–4]; Farkas and reduced-cost certificates with termination on a finite column universe [H001 pp. 49–53]; the Lagrangian bound and the integral-objective early stop [H001 pp. 54, 62–63; D001 p. 6].
- **Team devices.** An exact partition of a binary node by a logic-or (reoptimization) [D007 TR p. 8]; transformations with decoders and objective identities for Steiner variants [D008 pp. 14–19, 31–32; H003 pp. 7–12]; exact-rational solution checking and reference values from fixing and exact LPs [D002 pp. 10–11, 17–18]; selection MIPs for diversity and balance [D012 pp. 26–31].

### 7.2 Design moves

- **Bring the processing into the prediction.** Propagation inside strong branching, in the MIP layer to reach integrality and the trial LP solutions [D004 pp. 3–5, 7–8; H012 pp. 75–76].
- **Harvest by-products.** Parent reductions, incumbents from rounded trial LPs [D004 pp. 8, 12–13]; probing as a side product [D003 TR p. 7].
- **Order by statistics.** The up child first [D004 p. 8]; ties kept by the ordinary candidate, which is evaluated first: "Note that possible ties are broken in favor of candidate variables, since those are evaluated first and we are looking for strict improvements." [D005 p. 8].
- **Restore decisions presolve removed.** Multi-aggregations as candidates, scored with the existing product score [D005 pp. 6–8; H005 p. 10].
- **Choose fixings by predicted propagation.** The clique with the most unfixed members, its cheapest member set to one and propagation fixing the rest [H007 p. 22]; a variable-bound order after breaking cycles, with variants by direction and objective [H004 TR pp. 9, 11–12; D010 pp. 16–17, 20]; binaries ranked by locks and fixed toward fewer locks [H006 p. 25; D010 p. 21].
- **Tier the effort.** Fast, medium, exhaustive and a one-shot final presolve level, escalating on the reductions obtained [H005 pp. 6–7; H006 p. 20]; extra work on shared data structures, scheduled conservatively [D006 TR p. 16]; stuffing moved into the linear constraint handler to avoid matrix overhead [H006 pp. 18–19].
- **A cheap signal in the default rule.** Basis statistics reweight the hybrid score and skip strong branching at highly degenerate nodes; the root keeps the old rule [H011 p. 18; H010 pp. 35–36].
- **Cut lookahead's cost.** Shortlist by strong-branching score, reuse, caching and pseudocosts [H008 p. 17; H011 p. 21; H012 pp. 107–109].
- **Stage and score lookahead.** All child LPs come before any grandchild LP, so each child's optimal basis is stored to warm-start its grandchild LPs [H012 pp. 91–92]. The extended product score combines by the product score, for each child, the square root of its best grandchild pair's product score, counts an infeasible grandchild at twice its feasible sibling's gain and adds the share of infeasible grandchildren weighted by the average pair score [H012 pp. 102–103]; SCIP 7.0 made a score of this form its default, with more than 15 % less time, tree size and fair nodes than the previous default on MMMC instances solved within two hours [H011 p. 21].
- **Proxies for partner semantics.** Start-up binaries recognised by a structural test [H009 p. 13].
- **Numerical safeguards for partner scaling.** A larger infinity, a safety threshold, reliability checks on activities, row-relative feasibility [H009 p. 18].
- **Generic core, pluggable specialists.** A pricing-solver interface with specialised replacements [H001 pp. 54–55, 123–124]; two synchronised trees exchanging restrictions and bounds [D001 pp. 4–6; H001 pp. 36–39]; existing separators reached through an adapter [H001 pp. 109–110]; the adapter separates the master solution mapped to the original space with the separators' basis-free callbacks, keeps each cut in both forms so that later columns get their cut coefficients and pricing receives the cut's dual, and is not used when identical blocks are aggregated, since a cut can give identical blocks different coefficients [H001 pp. 108–110].
- **State hygiene.** Column revalidation on node re-entry [H001 pp. 92, 97]; propagation marks restored after probing, bound events coalesced along the path to the new focus [H006 p. 13]; temporary objective edits attached to probing nodes for rollback [H005 p. 16].
- **Ship off what finds nothing.** Cycle detection off by default [H006 p. 9].

### 7.3 Experiment and evaluation protocols

- **Shadow calls.** The new variant run on the same candidate after each standard call, basis restored, results recorded only; calls classified by outcome [D003 TR pp. 5–6; D004 p. 5; H012 p. 73].
- **Sandbox.** The optimum as cutoff, heuristics off, conflicts from temporary strong-branching children suppressed [D009 TR pp. 5–6; D004 p. 5; D005 p. 9; H010 p. 16].
- **Node comparisons.** Only on instances every variant solved [D009 TR p. 4]; raw and fair nodes with their counters per instance [D009 TR pp. 6, 8–29]; raw nodes, fair nodes, strong LPs and LP iterations side by side when strong-branching calls are skipped [H010 pp. 16–17, 23–24].
- **Side channels.** The same side work in both arms [H010 p. 16]; a rerun with the side channel off [D010 p. 27]; no shared incumbents among isolated variants [D010 p. 18]; restarts off [D006 TR p. 16].
- **Do-no-harm splits.** Affected against untouched public instances beside the driver set [D006 TR pp. 16–18]; the overhead on unaffected models [H004 TR pp. 13–14]; affected = different dual simplex iteration counts [H008 p. 12; H011 p. 5].
- **Variability.** Seeds or permutations under one of two counting units: instance–seed pairs as observations, inconsistent pairs excluded [H007 p. 7; H011 pp. 4–5; D010 p. 25; H010 pp. 16, 32]; or one entry per model, a solve counted only if every seed finishes, time averaged over the seeds, the seed spread reported [H006 p. 14].
- **Subsets.** All, oneopt (solved by at least one variant), hard (oneopt and at least 100 s for one), affected, both-solved, exactly one solved, time brackets by the slower run [H012 p. 58; H010 p. 32; H008 pp. 12–13; H011 pp. 5–6; D013 pp. 4–5].
- **Primal measures.** Time to the first solution, primal integral, success counts and the share of runs with a start [D010 pp. 25–27; H004 TR p. 14; H007 p. 22].
- **The partner's measure.** The best primal bound at each customer's limit, deadline-quality classes, primal gap over normalised time [H009 pp. 19, 21, 29].
- **Phase profiling before integration.** Root-only pricing [H001 pp. 66, 71]; root-only heuristic runs with a one-node limit [D010 p. 11; H012 p. 207].
- **Sets.** Small tuning sets apart from complete comparison sets, equal set weights [H001 pp. 41, 43]; MIPLIB 2017's diversity method for the 7.0 base set [H011 p. 4].
- **Team protocols.** Phase-specific benchmark subsets [D002 pp. 6–8]; a frozen replay of a recorded sequence [D007 TR p. 11]; an LP-engine swap on sets with work left after presolve [D008 p. 25]; same-base-build comparisons and a common presolved input [D013 pp. 9, 13]; original-model infeasibility counted apart from bound mismatches and aborts [D013 p. 9]; "The performance data is only a snapshot of current algorithms." [D012 p. 36].

### 7.4 Writing moves

- **Numbered questions matched to experiments** [D004 p. 4; H010 pp. 4–5; H012 pp. 72, 86, 131].
- **An extreme example to motivate a metric**: the rule that solves both sub-problems and records a one-node tree [D009 TR pp. 3–4; H012 p. 60].
- **The mismatch plot first**: predicted against realised bounds at the same nodes [D004 p. 3; H012 p. 70].
- **The negative result in its own section, with likely causes** [D005 pp. 12–13].
- **Credit sections by component, and the precursor named**: the release reports (§9); Schubert's prototype and Melchiori's preliminary version credited, the earlier baseline error stated at the chapter's start [H012 pp. 85, 129–130, 177].
- **Preliminary figures labelled as such, with a pointer to the fuller study** [H008 p. 17].
- **The release comparison kept apart from the component evidence** [H011 pp. 4–6, 18–21; H006 pp. 70–73; D013 pp. 4–5].
- **The ambition first, then the current requirements**: a hypothetical solver log of automatic decomposition before the user-supplied structure [D001 pp. 1–2].
- **Scope in the same sentence as the result**: the standalone-only gain [H008 p. 21]; one instance behind an average [D001 p. 11]; "The time comparison visualizes what has been observed in Table 3: the new version solves more instances, but can be slower." [D013 p. 10] (team).
- **Neutral lesson.** Quote every speedup with its convention (old/new ratio or relative reduction) and with the table it comes from; where a text and its table differ, recompute from the table and give both values.

---

## 8. Trajectory as seen in the full texts

| Period | Works (full or partial) | Topics | Representative texts |
|---|---|---|---|
| 2010–14 | 7 (7) | GCG in the diploma and at SEA 2010; MIPLIB 2010; the SCIP suite tutorial; strong branching with propagation; SCIP-Jack's first report | D001, H001, D002, H002, D003, D004, H003 |
| 2015–19 | 13 (13) | multi-aggregated branching; presolve from SAP models (report 2013); reoptimization; structure-based start heuristics; the 3.2–6.0 release reports; SCIP-Jack; fair nodes; the SAP account (report 2016); degeneracy in branching (report 2019) | D005, D006, D007, H004, H005, D008, H006, H007, D009, H008, D010, H009, H010 |
| 2020–24 | 6 (6) | degeneracy (journal); the 7.0 report; the doctoral thesis; MIPLIB 2017; the 8.0 report and article | D011, H011, H012, D012, H013, D013 |

- **Turns.** (1) 2010: from decomposition to the general solver. GCG runs on SCIP with a user-supplied structure, and specialised codes are expected to win [D001 pp. 4, 8, 11; H001 pp. 34, 134]; by 4.0 the GCG work in the release is credited to Lübbecke, Puchert and Witt [H006 p. 74]. (2) 2010–16: the SAP cooperation sets problems and measures [H009 pp. 4, 8, 19; D006 TR pp. 3–4, 16; H012 p. 3]. (3) 2012–20: branching predictions and how to measure them: propagation in strong branching (2012), multi-aggregations (2015), fair nodes (2017), lookahead (2018), degeneracy (2019) [D003 TR p. 4; D005 pp. 5–8; D009 TR pp. 3–7; H008 pp. 16–17; H010 pp. 3–6]. (4) 2016–20: release engineering with a credited share in every release, ending with the 7.0 report on which he is listed first and whose release I²DAMO hired him to manage [H011 p. 1; H012 p. 3]. (5) After 2020: co-authorships only, with no code credit in 8.0 [D012 pp. 1–2, 8; H013 pp. 82–83]; the COPT years have no card.
- **Constant across the periods.** Two stages, the component's own task first and the default solver second, from 2010 to 2020 [H001 pp. 64–76, 115–123; D004 pp. 5–13; D010 pp. 11, 24–27; H010 pp. 16, 32; H012 p. 230]; information the solver already holds put to new use [H001 pp. 92–95; D004 pp. 3–8; D005 pp. 5–8; D010 pp. 5–6; H011 pp. 17–18]; losses and scope printed [D001 p. 11; D005 p. 13; H008 p. 21; H012 p. 194].
- **What changed.** Replications: none stated in his 2012 report and the co-signed 2013 and 2015 reports, permutations in the 2014 article, seeds from 2017 on [D003 TR pp. 5, 7, 11; D006 TR pp. 16, 23; H004 TR pp. 11–14; D004 p. 9; H006 p. 14; D010 p. 25; H010 p. 32]; side-effects: raw nodes in 2012–14, fair nodes from 2017, applied back to the 2014 method in 2020 [D003 TR pp. 6–7; D009 TR pp. 1, 3–7; D004 p. 1; H012 pp. 69, 78]; the measure: the partner's best primal bound at its limit in the SAP work [H009 p. 19] against solved counts and time over seeds in the thesis [H012 pp. 55–56].
- **Topics he has no method on.** Cuts, conflict analysis, symmetry, restarts and parallel search: the release reports credit those sections to other authors [H011 pp. 22–26, 39–40; H013 pp. 16, 82–83; H007 pp. 13–21, 37; H006 pp. 40–42, 74]; in the studies he wrote or co-wrote they appear as settings or side channels: restarts off [D006 TR p. 16], the root kept for its restart-triggering bound changes [H011 p. 18], conflicts from the start heuristics priced by a rerun [D010 p. 27], a massively parallel niche proposed without an experiment [D004 pp. 13–14]; cuts also appear as integration code of his, with no cut family of his own: the GCG separator of his diploma thesis maps the master solution to the original space, calls SCIP's existing separators on it and moves their cuts into the master, keeping both forms so the cut duals reach pricing (no cuts found on his four test classes) [H001 pp. 109–111], and the 3.2 report credits him with the extended probing mode, in which cuts can be separated during probing and applied to the probing LP [H005 pp. 16, 26].

---

## 9. Collaboration pattern

| Period | Coauthors (cards) | His position |
|---|---|---|
| 2010 | Lübbecke (D001); acknowledgments: Lübbecke and Pfetsch steering the topic, Lübbecke supervising, Achterberg's implementation hints [H001 p. 5] | sole author of the diploma thesis; two-author paper |
| 2011–14 | the MIPLIB 2010 team of sixteen (D002); Berthold, Gleixner, Heinz, Koch, Shinano (H002); Koch, Rehfeldt, Shinano (H003) | sole author of the strong-branching line (D003, D004); team member elsewhere |
| 2015–19 | Berthold in four small-team works (D005, H004, D010, H010); Koch in three (D006, D008, H009); Salvagnin (D005, H010); Heinz and Winkler (H004, D010); Gleixner (D005, H009); Miltenberger, Martin and Weninger (D006, H009); Melchiori (D005); Hiller and Witzig (D007); Maher, Rehfeldt, Shinano (D008); Schubert (D009); SAP's Kniasew and Schlögel (H009); 20–24 coauthors on each of the 3.2–6.0 reports | lines of his own with stable partners; a code-credited share in each release |
| 2020–23 | Berthold and Salvagnin (D011); the thesis chapters with Schubert, Berthold, Salvagnin, Gleixner, Melchiori, Heinz and Winkler [H012 pp. 53, 85, 129–130, 177, 195]; the 7.0 report with 27 coauthors [H011 p. 1]; the MIPLIB 2017 committee (third author of 16) [D012 pp. 1–2, 47]; the 8.0 report and article with 34 coauthors each | first-listed author of 7.0; then co-authorships without a code share |

Frequencies over the 17 small-team works and theses (release reports and libraries left out): Berthold 6, Koch 5, Gleixner 3, Heinz 3, Shinano 3, Salvagnin 3, Rehfeldt 2, Martin 2, Miltenberger 2, Weninger 2, Winkler 2, and one work each with Lübbecke, Melchiori, Hiller, Witzig, Maher, Schubert, Kniasew and Schlögel (coauthor lists on the cards).

**Code credits by release.**
- 3.2: presolving levels; the bound, clique and variable-bound heuristics; multi-aggregated branching; probing extensions; permutation of the original problem; buffer management with Hendel and Pfetsch; a contributor to SCIP-Jack [H005 p. 26].
- 4.0: variable-bound cycle detection; the extension for independent components; presolve levels and stuffing; Locks; the propagation loop with Müller; relaxation enforcement with Gally and Müller [H006 p. 74].
- 5.0: the clique-table presolve analysis; the rework of the clique and variable-bound pre-root heuristics [H007 p. 37].
- 6.0: lookahead branching with Schubert; the SoPlex aggregation presolver with Miltenberger [H008 p. 37].
- 7.0: the implementation of degeneracy-aware hybrid branching, whose method is Berthold, Gamrath and Salvagnin's, and the lookahead update [H011 pp. 18, 40].
- 8.0: none [H013 pp. 82–83].

The pattern: a sole-authored start (GCG, then strong branching), stable small teams around Berthold (heuristics, branching, degeneracy) and around Koch and the SAP project (presolve, the partner account), one student collaboration that produced the measure and lookahead, release reports whose credit sections separate his code from the team's, and after 2020 co-authorship of team works only.

---

## 10. Rejected updates

1. **A seventh core method, *close or price the side channels*.** Rejected as a duplicate of Methods 1 and 5; folded into Method 5 step 3 and Method 1's limitations (§4 row 1; §5 B).
2. **Promoting Hh2 (effort in tiers) to a method.** Rejected: exclusivity only in part and overlap with Method 3 step 3 (§4 row 3); Hh2 is widened instead (§5 F).
3. **Promoting Hh4 (generic inside a maintained framework) to a method.** Rejected: a team ethos without exclusivity (§4 row 4).
4. **A separate heuristic for reused-state validity.** Rejected: not stated, standard hygiene, his share in two works; folded into Hh3 (§5 G).
5. **Independent answer checking and benchmark repair as his methods.** Rejected: MIPLIB and tutorial team practice without a credit to him (§6).
6. **SCIP-Jack's variant transformations and local-cut transfer as his methods.** Rejected: Rehfeldt's line, one work each (§6).
7. **GCG's strong-branching hierarchy as Method 3 evidence for him.** Rejected: Gaul's code [H013 pp. 72, 83].
8. **Release-level speedups as evidence for his components.** Rejected: each measures a combined release [H007 p. 8; H008 p. 12; H011 pp. 5–6; D013 pp. 4–5].
9. **Components of other authors in the release reports (PaPILO, symmetry, restarts, Benders, cut selection, mixing cuts) as his practice.** Rejected: the credit sections name others [H011 pp. 39–40; H013 pp. 82–83; H008 p. 37].
10. **The SCIP 8.0 report and article as evidence of his methods.** Rejected: no code credit to him [H013 pp. 82–83].
11. **Counting earlier versions as extra evidence** (D003 beside D004; H004 beside D010; D009 beside thesis chapter 2; H010 and D011 beside chapter 5; D005 beside chapter 6; the lookahead material of H008 and H011 beside chapter 4). Rejected: counted once (header).
12. **A heuristic *publish negative results*.** Rejected as a duplicate of Taste mark 5 and Method 4 step 4 (§4 row 9).
13. **Two digest links resting on sealed content.** Not used (header).
14. **The cards' reading notes on inconsistencies inside works.** Not carried (header); the numbers this note uses carry both values (§3.2).

---

## 11. Open gaps

- **Works without an open text.** None among the research works: all 26 have a full or partial card. The 19 talk rows (2010–2024) have no transcript and no card, among them the MIP Workshop 2024 talk on COPT presolve; the OR 2021, EURO 2022 and ICIAM 2023 abstracts are not on the work list. The COPT years therefore rest on nothing in the cards: what changed inside COPT, its defaults, test sets and his role stay unknown here.
- **Versions.** The published versions of D001, D002, D003, D005, D006, D007, D008, D009 (the 6-page proceedings paper and the revised report), D010, H004, H009 and D013 were not read; their page citations refer to the files of §1, and a journal page needs the offset.
- **Parts not read.** Parts of thesis chapter 1, most of its bibliography and the appendix tables beyond their openings other than B.1 [H012 pp. 5–8, 253, 265–269]; the diploma thesis's detailed tables [H001 pp. 153–154]; the sections of the 8.0 report beyond those skimmed for its card [H013 pp. 1–6, 11–13, 16, 70–75, 81–83, 113–114]; the multi-aggregation paper's separate instance appendix [D005 p. 10]; appendix rows skimmed in D003, D006, H003 and D009.
- **Divisions of labour.** No split is stated in D005, D006, D010, H004, H009, H010 or D011 beyond their bylines; the release reports name his code only by component (§9).
- **Variability.** His 2012 report and the co-signed 2013 and 2015 reports state no seed or permutation replications [D003 TR pp. 5, 7, 11; D006 TR pp. 16, 23; H004 TR pp. 11–14]; their effect sizes carry no stated variance.
- **Spoken voice.** No talk is transcribed; his voice on the cards is written only.
- **Outside the cards.** SKILL.md's commit hashes, SAP release tags, GCG history, the student theses read in note 04, the COPT talk abstracts and the MIPLIB 2017 records found with COPT 6.5 are not checked by any card.
