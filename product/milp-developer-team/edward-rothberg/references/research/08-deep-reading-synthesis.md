# Edward Rothberg · Deep-reading synthesis (08)

## 2026-12-12 · Reading increment

The first-person retrospective is in the editor’s note in 37(6), printed pp. iii–iv [X001 pp. 2–3]. It answers the earlier question about polishing’s origin. His reasons for trying a new guidance source include a search in which node relaxations persistently omitted some variables in one good solution. His broad negative verdict and his success on hard classes are compatible with the narrower abstract claim [X001 p. 3] [D042]. His account is a later explanation of the same work, so count no new independent experiment. The older paper’s protocol and his unsuccessful variant of RINS remain unspecified.

**Decision change.** Method 4 now tests guidance apart from sub-MIP cost. Heuristic 3 still decides the outcome with the trajectory and proof time. EP18 adds an inferred membership test based on the actual RINS restriction [D037 pp. 5–6]. The portfolio remains six methods. Totals now cover 64 cards (38 full including seven talks, two partial, 19 abstracts, five metadata). The synthesis below preserves the earlier counts and judgments.

## Original synthesis


> Synthesis of all 63 paper and talk cards in `cards/` (index: `07-paper-cards.md`), written 2026-12-05 for the team-synthesize stage (T3.6). This is the first round of this note. It proposes a conservative update of `SKILL.md` under the house rules (paper-reading-card.md §3; research-extraction-framework.md §3 and §11): only add; mark contradictions instead of deleting; existing methods get evidence, not duplicates; a new core method needs at least three distinct works read in full or in part plus the four-way validation; updates that add no explanatory power are rejected. `SKILL.md` itself is not edited here.
>
> **Citation form.** `[D047 p. 54]` is the `[[page N]]` page of the file listed for that ID in `../sources/papers/INDEX.md`. Five works were read in another version and carry its word: D003, D008 and D012 in their Stanford report versions (`[D008 TR p. 4]`), D030 and D032 in the authors' revised preprints (`[D030 preprint p. 11]`). Talks are cited by recording time (`[T007 12:35–14:02]`); slides H001 by file page, which is the slide number. Abstract- and metadata-level cards are cited by ID only. File pages differ from the printed pages that SKILL.md's source keys use: §3.3 maps the keys to card IDs and gives the offsets. Quotation marks enclose only text that a card copied verbatim from a work; wording of SKILL.md and the text proposed here are set in italics (since the review of 2026-12-05).
>
> **Voices.** Sole-authored and read: the thesis D009, the five preprints of 2025–26 (D051–D055) and the polishing patent D058 (sole inventor); sole-authored but read only by abstract or metadata: D014/D027, D024, D042. His own voice in talks: T001 (with its slides H001), T004 and T007 as sole speaker; T002 and T003 as interviews; T006 from 22:17 on; one attributable turn in the T005 panel [T005 34:08–35:14]. Everything else is co-signed, mostly without a division of labour. Stated shares: help with the methodology of D022, thanked in its acknowledgements [D022 p. 17]; the minimum-degree post-pass on separators from his manuscript [D029 p. 5; D030 preprint p. 9]; the AMF ordering as his own code [D032 preprint pp. 2, 4]; Bixby's remark that he played a major role in RINS [T005 37:11–37:34] (observed). Accounts of Gurobi's or CPLEX's code in talks are team accounts.
>
> **Counting.** Pairs that are one study each: D002/D006, D005/D013, D012/D021, D014/D027, D022/D038, D029/D030, D042/D058, D047/D048, H001/T001. *Cards* counts works; *studies* merges these pairs.
>
> **Sealed material and closed files.** Nothing sealed in `holdout.md` is used: no point, quote or decision of a sealed item appears here, the pages that carry them are not cited, and the counts below leave out the digest links that rest on them. Three single-card candidates stand only on sealed material and are withheld (§6). After the T3.6 review two further passages that sit close to sealed points are held back as a precaution and their links left out of the counts (`09-evidence-ledger.md`, Held back). The card batch files are not linked from this note: several hold sealed material and, as for SKILL.md, are not to be opened while using or testing the skill. `07-paper-cards.md` is generated from the digests, and some of its one-line contribution cells restate sealed points; it is closed in the same way until those digest lines are rewritten.
>
> **Not carried.** The cards' reading notes on inconsistencies inside a work (a table that disagrees with its text, a recount of a stated range, a slip in a citation or between a description and a claim) are not findings about the researcher or his coauthors and do not enter this note; §7.4 keeps one neutral lesson.

---

## 1. Coverage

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

---

## 2. Evidence per existing method

Counts are distinct cards whose digest links the method (E = evidence, V = variant, C = contradiction; a card can carry an E and a V link), after leaving out links that rest on sealed pages. *Studies* merges the pairs of the header. *E by period*: 1989–94 / 1995–99 / 2000–07 / 2008–24 / 2025–26.

| Method | Cards (E / V / C) | Studies | Full or partial cards | E by period | Say–do after the full texts |
|---|---|---|---|---|---|
| M1 The baseline is what the user can already run | 30 (26 / 4 / 1) | 28 | 27 | 6 / 4 / 4 / 7 / 5 | ✅ stated and practised 1989–2026; a rival's hardware is brought up to date from 1989, one's own hardware generation only from 2025 |
| M2 Choose the test set for the question; write its rule and bias | 29 (22 / 8 / 0) | 26 | 27 | 4 / 5 / 3 / 5 / 5 | ✅; the rule fixed before the runs from 1997, the direction of setup biases since 1989, a declared set bias in 2025 |
| M3 Bound the payoff before building | 34 (22 / 13 / 0) | 32 | 30 | 6 / 4 / 1 / 7 / 4 | ✅ before building in the parallel work of 1989–1999, the talks and MIPH26; ⚠ after building, as attribution, in the release and presolve studies, CC25 and HYB26 |
| M4 Stay inside the general framework | 19 (12 / 7 / 0) | 18 | 16 | 0 / 0 / 4 / 6 / 2 | ✅ 2003–2026; a kernel-reuse form in 1991–92; hybrids with the incumbent since 1993 (§5 C) |
| M5 Accuracy is part of the result | 14 (9 / 6 / 0) | 13 | 14 | 0 / 0 / 0 / 4 / 5 | ✅ 2013–2026; before that, equal tolerances, exclusion or equal-cost comparisons instead of measured violations |
| M6 Defaults that measure themselves and step aside | 19 (8 / 11 / 0) | 19 | 19 | 0 / 1 / 1 / 4 / 2 | ✅; one rule in five era forms (structure or model, trial window, adaptation, work budget, race) |

### Method 1 · The baseline is what the user can already run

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

### Method 2 · Choose the test set for the question; write its rule and the direction of its bias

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

### Method 3 · Bound the payoff before building: phase accounting, a ceiling, then the residual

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

### Method 4 · Stay inside the general framework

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

### Method 5 · Accuracy is part of the result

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

### Method 6 · Defaults that measure themselves and step aside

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

### 2.7 Heuristics, taste marks, misreadings and other sections

Cards counted here name the heuristic in a digest link or in card prose; links resting on sealed pages are left out.

| Heuristic | Cards | Strongest additions from the full texts | Variant or precision |
|---|---|---|---|
| H1 spare cores, determinism | 9: H001, T001, T004, D047, D051, D055, T007; variants T004, D051, D050, D057 (one link held back, 09, Held back) | "Moreover, this approach makes it virtually impossible to parallelize probing in a deterministic and still efficient way, because it forces the probing candidates to be evaluated in a sequential fashion." [D047 p. 52], hence collect in parallel, apply in one sequential pass; determinism priced at 13% on 4 cores and 20% on 16 [T004 19:10–19:31]; "One often-overlooked advantage of using simplex as the LP solver in MIP is the fact that it only uses one core, which opens up opportunities to exploit parallelism." [D055 p. 12] | after pricing, the LP default is the mildly non-deterministic race [T004 3:54–4:52, 18:57–19:43]; determinism not discussed for the crossover race [D051 pp. 4–5] or the co-invented concurrent tools [D050 p. 26; D057 pp. 25–27]; widened in §5 H |
| H2 root work, incumbents' source | 8: D035, H001, T001, T002, T004, D055, D057; variant D008 | "Better to discover something at the root than rediscover it at every node" [H001 p. 32]; all heuristics and probing at the root, two examples closed at the root [D035 pp. 16, 23–24]; root work pays because branching is not that effective [T004 31:46–32:16]; the source and time of every incumbent logged [D057 p. 26] | one-time preprocessing bought to cut a per-iteration cost [D008 TR p. 3] |
| H3 frontier, anecdotes both ways | 4: D037, D053, D055, T007 | quality over time with losses printed [D037 pp. 9–12]; "Our experience is that, despite significant anecdotal wins, PDHG does not show significant advantages versus existing alternatives when considered over a broad test set, even with very loose convergence tolerances." [D053 p. 12]; the frontier stated as the criterion [D055 p. 2]; losing cases kept in the talk [T007 44:00–49:03] | — |
| H4 next bottleneck | 9: D001, D003, D035, H001, T001, T002, T003, T007, D054 | three programs, each answering the bottleneck the last exposed [D001 p. 4]; larger LPs exposing simplex's bottleneck [D035 p. 5]; crossover named in 2013 as the growing sequential piece [T001 28:05–30:41] and in 2025 as the exposed bottleneck [T007 6:39–7:45]; better solvers bring larger models [D054 p. 2] | — |
| H5 other explanations | 16: D001, D003, D005, D022, D030, D037, D038, D045, D046, D047, D051, D055, H001, T001, D009, D012 | "Instead, removing the dependent equations leads to larger search trees." [D046 p. 13] (node ratio beside time ratio); "Nevertheless, such a small set of problem instances does not provide any meaningful results, and indeed, additional tests that we have conducted showed that the speed-up in Table 23 is just an artifact of performance variability." [D047 p. 40]; another route to the same win priced [D030 preprint p. 15]; contention before the algorithm is blamed [D051 pp. 6–7]; a cheaper explanation tried and printed as failing [D022 p. 9] | widened in §5 G (mechanism reading) |
| H6 one question, plain answer | 5: D012, D032, D051, D053, D055 | one question, answered at the end [D012 TR pp. 7, 28; D032 preprint pp. 1, 8; D051 pp. 1, 9–10; D053 pp. 1, 13; D055 pp. 2, 19]; integration left out in plain words [D051 pp. 7–8] | widened in §5 D |
| H7 re-test old verdicts, carry techniques | 22: D002, D003, D004, D005, D008, D009, D025, D028, D030, D031, D032, D035, D037, D045, D051, D052, D053, D058, D059, T001, T002, T007 | "This situation, where memory system costs are dwarfed by the cost of performing floating-point arithmetic, no longer holds in current machines, and we see no reason to believe that it will hold in future machines either." [D008 TR p. 18]; "Times have changed. Linear-programming solvers are better and we know cuts should be added in groups; moreover, we don't expect cuts to solve the entire problem." [D035 p. 18]; "MIP solvers have improved significantly since the original comparisons were done, and several new techniques have been proposed for finding good feasible solutions to MIP models." [D037 p. 3]; "these are exactly the problems that people cite when talking about pdhg so there may be scope to go back and reexamine iterative solvers within barrier" [T007 29:12] | the near-promotion of §4 row 1; widened with steps in §5 E |
| H8 price every gain | 18: D001, D002, D003, D004, D005, D008, D009, D012, D029, D030, D031, D035, D037, D046, D047, D053, T007; variant D007 | the failed finer split priced at +46% sequential time [D001 pp. 6–7]; each component's runtime beside its gain, and a second metric the change may hurt [D029 pp. 6–7]; the barrage's cost and probing's explosion named [D035 pp. 12, 23]; 11x factorization giving 2.5–3x barrier [T007 45:17–45:31] | widened in §5 F (complexity) |
| H9 isolate the effect | 9: D005, D008, D009, D029, D030, D038, D046, D047, D055 | shared code under all variants [D005 pp. 12, 15, 25]; one modification at a time, each with its own figure [D008 TR pp. 9–17]; "We checked that the communication controller instruction cache miss rate remains unchanged for the instrumented code and does not cloud our results." [D038 p. 15]; master-solve-only knock-outs [D047 p. 5]; a three-arm accuracy control [D055 p. 14] | widened in §5 G |
| H10 thresholds | 12: D004, D005, D009, D022, D035, D046, D047, H001, T001, T004, T007; variant D029 | means and standard deviations across all sizes [D004 pp. 5–9]; size brackets defined by the machine [D005 p. 11]; runtime and node brackets [T004 20:47–21:34, 34:58–35:54] | era: harmonic means of MFLOPS in 1991–92 [D005 p. 11; D009 p. 32]; geometric means of ratios from 1997 [D029 pp. 6–7] and 2000, with arithmetic means of ratios rejected as misleading [D035 p. 3]; the 1 s shift from 2014 [D046 p. 11; D051 p. 6] |

- **Taste marks.** 1 (a fair win): [D001 pp. 2, 7; D003 TR p. 13; D030 preprint p. 11; D051 p. 7; T007 12:35–14:02]. 2 (honest accounting): "Consequently, a major new insight is needed if we are to obtain significant speedup from parallel processing." [D001 p. 7]; a null result printed [D008 TR p. 17]; a component gain not passed off as an end-to-end gain [D032 preprint p. 6]; examples in which the defaults are not enough [D035 pp. 3, 23–26]; losses printed [D037 pp. 8–10; D046 p. 12; D047 pp. 14, 18, 65; D051 pp. 6–7; D053 pp. 9, 12; D055 pp. 2, 15]. 3 (many small gains): [D035 p. 3; T002 26:51–27:50; D046 pp. 13–15; D055 p. 1]. 4 (scepticism settled by measurement): [D001 p. 7; D008 TR pp. 2–3; H001 pp. 11, 26–27; T004 52:12–52:35; T007 12:35–14:02]. 5 (practice as the yardstick): [T002 43:11–43:27, 45:40–45:54, 58:29–59:19; T003 6:15–9:32; D032 preprint pp. 1, 3; D037 p. 3]. 6 (generality): [T003 4:56–5:11; T006 34:01–36:34; D058 pp. 8–9; D042; D005 p. 46]. 7 (a verdict belongs to its context): [D025 pp. 8–9; D008 TR p. 18; T002 25:24–25:53]. Warning sign 2: [T002 45:26–45:54].
- **Common Misreadings.** 1: sets are chosen by a rule before the results, not by badness [D029 p. 6; D030 preprint p. 10; D032 preprint p. 3], and the 2014–16 sets hold models some release solved [D046 p. 11; D047 p. 5]. 2: a robust fixed default plus a cheap per-instance rule already in 1992 [D009 pp. 112–114]; some instances will always need tuning or reformulation [D035 p. 3]; support tunes customer models with distributed tuning [T004 45:22–45:37]. 3: 2.18x on 4 cores and 3.28x on 12 [H001 p. 27]; the *none below about 1,000 nodes* point is in the talk [T001 35:05–36:29], not in the slide text [H001 p. 28]; just over 2x on 4 and close to 4x on 16 cores [T002 48:59–50:28]; 4.22x on 16 cores above 1,000 s [T004 26:49–27:51]. 4: [D051 p. 9; T007 17:07–22:55, with his self-correction that even compute-bound kernels now saturate memory, 22:13–22:55]; an early parallel in 2003, latency easier to hide than a shortage of bandwidth [D038 p. 17].
- **Inner Tensions.** Noise: the co-signed 2016 report re-runs one surprising win and finds it variability [D047 p. 40], and Achterberg describes a team protocol of five seeds for 0.5% effects [T005 19:05–20:04] (observed), while his talks and sole-author papers give single figures [T001 35:18–35:28, 48:39–49:27; D051 p. 6; D055 p. 14]; the tension is between his own record and the team's protocol. Sceptic and builder: PDHG a welcome entrant that sometimes wins and sometimes loses [T007 51:28–53:42]. Accuracy: [T007 37:20, 40:18–40:36] confirmed.
- **Mentor Voice.** Precision: he supplies the customer share (zero) when quantum computing is raised; in the captions the share question may have come from others [T002 45:26–45:54]. Add: declines to make up a number [T002 9:51]; hands a modelling question to the interviewer [T002 52:58–53:27]; keeps regularities apart from guarantees in short empirical answers [T001 33:26–33:34]; voices the listener's question and answers it with a table [T004 18:57–19:10, 21:51].
- **Research Trajectory and Academic Lineage.** §8 and §3.2 items 11–12.

---

## 3. Variants and contradictions

### 3.1 The contradiction link, checked against its card

- **D057 → Method 1 (weak).** The application's case study runs the concurrent tool on 18 nodes against a full Gurobi MIP solve on one node [D057 pp. 37–38]: "the results of the enhanced polishing method were compared with the results of a Gurobi full MIP run performed on the same hardware using a single node" [D057 p. 38]. Step 1 holds (the baseline is the operator's full MIP solve); step 2 (equal resources) does not. The document is a patent application with five inventors, Rothberg fourth and on the application only, with no division of work stated [D057 p. 1]. **Decision:** a limitation line under Method 1 (genre and share named), not a change to the method; his papers keep equal hardware or state the ratio [D051 p. 6; D054 p. 11; T007 24:11–25:23].

### 3.2 Claims of SKILL.md that the full texts change (full texts win over web snippets and abstracts)

1. **Method 2, practice (SIM13 threshold).** The skill says raising the threshold *changes which algorithm looks better*. The slides show the win count reversing (dual 541 against barrier 483 above 0.01 s; 121 against 207 above 1 s) while the geometric mean favours barrier at all three thresholds (0.95, 0.70, 0.49) [H001 pp. 18–19]; the talk says the same [T001 21:33–24:38]. Change: *the win count reverses; the geometric mean favours barrier at every threshold, from 5% to about twofold*.
2. **Method 3, practice (IJCAI89).** *Lock-time predictions of 7x or more*: the paper gives the ceiling as "7 or more" from the lock share, without its arithmetic, against measured 3.9, 1.6 and 6.5 [D001 p. 5]. Change: say *a ceiling from the lock share* rather than a prediction per program.
3. **Method 3 and Method 2, stated (GLP25 times).** The per-model cost model runs [T007 7:45–11:23] (4:48 is the list of barrier steps), and its numbers (about 100 barrier and about 10,000 PDHG iterations, 2,576 models) are legible in the captions; garbled are a runtime at 43:43 and an exponent at 35:41. The set-bias statement sits at [T007 11:23–12:22], not 10:03–12:00. Change the times and narrow the limitation *the 2025 numbers rest on garbled captions* to those two passages.
4. **Field boundary and blind spots** (Activation Rules, Honest Boundary, Roundtable Card). The skill says his record is silent on cut design, conflict analysis and symmetry. The full texts hold co-signed records: six cut families in CPLEX 6.5 with separation details and the argument for taking Gomory cuts back [D035 pp. 16–18]; Gurobi 6.5's conflict analysis (Farkas proofs in a pool of 100) and its symmetry handling (symmetric aggregation, orbital fixing) [D047 pp. 46–48, 62–64]; conflict refinement for infeasible MIPs as co-inventor [D059 pp. 7, 10–13]; his own talk explanations of clique cuts and symmetry detection at the root [T001 41:43–45:17; H001 pp. 33–34]. Change: *co-signed descriptions exist; no design method of his own for these components is documented*; the hand-offs stay.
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

### 3.3 Source keys of SKILL.md and the card pages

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

---

## 4. Promotions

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

---

## 5. New heuristics

SKILL.md already has ten heuristics, the top of the framework's band (5–10). Eight clusters qualify at heuristic level (executable plus at least one other check). None is added as an eleventh entry: each is written into the nearest method step or heuristic, where it adds explanatory power without a duplicate. If the editor prefers a separate entry, A is the strongest; keeping ten would then need one merge, most naturally H10 into Method 2 step 4, since the skill already marks H10 as otherwise field standard.

### A. Method 5 step 5 (design side) · Set each phase's stopping point by what the next phase needs

- **One line**: inside a solver the consumer of a phase's output is the next phase; tune the upstream tolerance by the downstream total, per consumer, and stop on the quantity the consumer uses.
- **Cards**: the Gurobi 13 PDHG default (1e-6) chosen to balance PDHG time against crossover time [D051 p. 5], with the ladder of crossover starts trimmed by where the winners started [D051 pp. 7–8]; crossover works best from 1e-6 and the interior-point warm start from 1e-4 [D053 p. 8]; a 1e-4 2-norm criterion absorbs the violation of new cuts and ends the cut loop early, so 1e-6 is kept [D055 p. 13]; an auxiliary PDHG solve stopped once the primal residual is back to tolerance, because crossover needs only the primal point [D052 p. 6]; tighten barrier before crossover, cheap under quadratic convergence [D054 pp. 5, 11]; three PDHG tolerances timed with crossover per model, the best differing by model [T007 41:31, 43:30–48:47]; with crossover in the loop the user effectively chooses what tolerance crossover will accept [T007 50:32–51:15]; time the path to the deliverable, not the algorithm's natural stopping point [T001 30:48–31:51]; analogue in 1998: an ordering judged by how many factorizations reuse it [D030 preprint p. 19; D032 preprint p. 6].
- **Checks**: §4 row 4.
- **Steps**: (1) name the consumer of the phase's output (crossover, a warm start, the cut loop, the next factorization); (2) sweep the upstream tolerance and record the total including the consumer, per model; (3) set the default per consumer, and where the best point differs by model, race the candidates (Method 6) rather than guess; (4) stop the upstream phase on the quantity the consumer uses.

### B. Method 2 step 3 widened · Resolve every open setup choice against your claim, and say which way it cuts

- **One line**: where an experimental setup leaves a choice (time-out accounting, simulator and model assumptions, error propagation, input order, the rival's hardware), take the option that biases against the claim and write the direction next to the result.
- **Cards**: time-outs counted at the limit, "As a result the comparisons we made underestimated the actual improvements." [D035 p. 9], and runs biased against barrier named [D035 p. 12]; "All of these assumptions minimize the burden on the communication controller and hence expose more fundamental limitations." [D022 p. 3; same in D038 p. 3], with a base speed ratio called generous to the less aggressive designs [D038 p. 7]; errors assumed to compound and confidence intervals added [D025 pp. 4, 9]; "We use the initial ordering given by the application to avoid unfairly penalizing minimum degree methods." [D030 preprint p. 11]; the rival's times adjusted in its favour [D003 TR p. 13; D002 pp. 14–15]; the alternatives deserve the best hardware [T007 12:35–14:02].
- **Checks**: §4 row 2. Co-signed except the 2025 statement; label it so.

### C. Method 4 step 2 widened · Hybrid with the incumbent at a measured cut-off

- **One line**: when the new method and the incumbent each win in a different regime, split the work at a measured cut-off and keep the incumbent where it is strongest, instead of replacing it.
- **Cards**: nested dissection on the top levels and minimum degree below n/32 and on the separators [D029 p. 5; D030 preprint pp. 8–9], better than either alone on 21 and 24 of 25 matrices at essentially no extra runtime [D030 preprint pp. 15, 17]; AMF on the separators of a vertex-separator ordering for LP [D032 preprint pp. 3, 5]; the block method above domains that the efficient sequential column code factors [D012 TR pp. 19–20]; multifrontal on the subtrees whose stack fits in memory [D033] (abstract); PDHG for the rough work and interior point for the finish [D053 pp. 3–4, 8]; PDHG at the root while sub-MIPs keep the default LP [D055 p. 13]; the iterative solver inside barrier with a hand-over to the direct solver [T007 28:07–30:25].
- **Checks**: §4 row 3.
- **Steps**: (1) find the regimes where each method wins (tree level, accuracy band, model size); (2) put the cut-off in one parameter; (3) measure the hybrid against both pure methods; (4) keep the hand-over path to the incumbent.

### D. H6 widened · Write what was measured, expected and believed apart; print the miss

- **One line**: tag each causal claim as measured or believed, write the expected outcome before the run, and report where the expectation failed with the reason.
- **Cards**: a cost predicted before the table and confirmed after it [D002 p. 11]; beliefs marked as beliefs where measurement stops [D009 pp. 99, 110, 147; D012 TR pp. 9, 15]; an explanation offered as intuition, tested and declared incomplete [D030 preprint pp. 13–15]; "we suspect" for an untested hypothesis against a measured discovery [D032 preprint pp. 5, 7]; an expectation that a rival would win, stated and refuted [D037 p. 13]; a section on what the authors expect to see before the results [D038 p. 5]; conjectures labelled [D046 p. 13; D047 pp. 28, 53]; "Hoping for a practical benefit was perhaps wishful thinking, and indeed our experiments did not find a consistent advantage." [D053 p. 12]; a surprising growth result read against what is known [D054 p. 14].
- **Checks**: §4 row 5.

### E. H7 widened · Re-open a verdict by listing the conditions under which it formed

- **One line**: before accepting or dismissing a technique by reputation, write down the conditions of the tests that formed the verdict, check which still hold, and re-measure under today's ones against today's strongest baseline; if the expensive option wins, look for the cheap approximation.
- **Cards**: Gomory cuts reconsidered by listing what has changed since their early tests [D035 pp. 17–18]; the interior-point warm-start reputation traced to a different problem (reoptimizing a modified LP) [D053 pp. 1, 4]; an idea rejected for interior point re-examined because PDHG's convergence order changes the trade-off [D051 p. 4]; earlier parallel speedups re-run on a machine whose arithmetic is no longer cheap relative to memory [D008 TR pp. 2–3, 17–18]; hybrid methods re-compared with an improved MIP solver [D037 pp. 1, 3]; a field's ordering default re-tested on a new problem class [D032 preprint pp. 3, 8]; "Contrary to popular belief, we find that minimum local fill produces significantly better orderings than minimum degree, albeit at a greatly increased runtime." [D031] (abstract), followed by a cheap approximation; iterative solvers in barrier re-opened because PDHG is forgiven the same faults [T007 28:39–29:29]; crossover's exact-start assumption named as the hinge for rethinking it [T007 55:13–56:01]; a technique carried to the neighbouring component and its negative result printed [D045 p. 30]; techniques carried across method boundaries [D002 pp. 6, 11; D028 p. 6; D052 pp. 4–5; D058 pp. 8–11; D059 pp. 8–10].
- **Checks**: §4 row 1.

### F. H8 widened · Price the complexity too

- **One line**: count implementation and maintenance complexity among the costs; build the simple, regular version first, measure what the simplicity loses, and say it.
- **Cards**: rigid global partitions chosen over locally tailored blocks, the loss measured as minor [D012 TR pp. 10–11, 14–15], the rival called much more complex [D012 TR pp. 27–28]; a 5–20% gain judged not worth its complexity [D009 p. 111]; the coarsening saving left untried in a modular code, and said [D030 preprint pp. 18–19]; highly non-deterministic algorithms kept out of the product [T004 3:26–4:52]; the iterative barrier solver kept in its simplest parallel form [T007 1:01:15–1:01:48] (team).
- **Checks**: §4 row 8.

### G. H9 widened · Nested knock-outs, the rival's design inside your own code, and the side metric

- **One line**: attribute a gain by knocking out the whole component, then its family, then each member against one default; put the rival's key design choice into your own code to isolate it; when inflating a cost artificially, check the side metric that could confound the result.
- **Cards**: presolve off, the multi-row family off, each member off, all against Gurobi's default [D046 pp. 11–15]; class totals before members, small totals read as overlap [D047 pp. 8, 20, 26]; time and node ratios read together to locate the mechanism [D046 pp. 12–13; D047 pp. 9, 28, 33]; edge against vertex separators and balanced against unbalanced runs inside one code [D030 preprint p. 12]; occupancy inflated with NOPs while the instruction-cache miss rate is checked [D038 p. 15]; a matched control that removes the suspected cause at equal work [D009 p. 150]; a ladder of variants on shared code, each adding one design choice to the last [D005 pp. 12, 15, 25; D009 pp. 34, 59].
- **Checks**: §4 row 9.

### H. H1 widened · Count the cores each engine consumes; race on the idle resource and price the contention

- **One line**: before spending spare cores, count what each engine uses (single-core simplex leaves room; PDHG takes many cores or a GPU), race on the resource the main engine leaves idle, and price the contention it causes.
- **Cards**: crossover threads on the CPU that GPU PDHG leaves nearly idle, a few threads reserved on CPU-only machines, losses traced to contention [D051 pp. 5–7]; the single-core argument and the parallel root threads lost to PDHG [D055 pp. 12, 19]; concurrent LP cores allocated by count [T004 16:55–17:24]; jobs per hour on a shared server as the measure for thread settings [T004 46:42–49:47] (one model, one server; stays claimed, not verified, as in the skill).
- **Checks**: §4 row 10.

---

## 6. Candidate pool (not promoted)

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

---

## 7. Technique inventory

### 7.1 Proof and analysis devices

He writes few theorems; his devices are performance arguments.

- **Kernel accounting.** Memory references per flop from the inner loop (3.5 for the scatter kernel, 3 for DAXPY, 1 + 2/u with u-way unrolling, 1/2 + 2/u for supernode pairs), checked against traced counts [D005 pp. 13–15; D009 pp. 37–40, 45–46]; loads and stores per column addition [D003 TR p. 8]; operands per DAXPY loop expected to miss [D002 pp. 8, 10].
- **Cost models.** Top(B) = O + M/B per supernode update and a two-cost machine model calibrated on DASH [D009 pp. 85–88]; a three-parameter model (flop, miss, word sent) for machines one does not own, with its omission named [D012 TR pp. 9–10]; a linear latency fit from one simulation predicting within 1–2% [D038 pp. 11–12]; a per-model cost ratio with a break-even line [T007 7:45–11:23].
- **Upper bounds.** Maximum-load and critical-path bounds, the critical sub-path recursion, concurrency n/B against n³/3 work [D009 pp. 100–106]; a phase-share and a bus-bandwidth ceiling [D008 TR pp. 4, 20]; bisection and link-bandwidth bounds [D009 pp. 157–158; D012 TR p. 26]; an ideal resource of the same size as the yardstick [D004 pp. 5, 12].
- **Cache analysis.** Periodicity of self-interference and calculus on the miss formula [D004 pp. 4, 6–8].
- **Hardness to justify heuristics.** The partition problem NP-complete [D008 TR p. 16]; non-redundancy NP-complete by appending 0 ≤ −1 [D046 p. 3; D047 p. 27].
- **Counterexample.** A graph whose minimum edge separator gives n/2 − 1 separator vertices where 2 suffice [D030 preprint p. 13].
- **Queueing.** M/M/1 waiting time (contention faster than quadratic in occupancy) and an M/M/1/N regime (linear) [D038 pp. 13–15]; queueing models tried and rejected earlier [D022 p. 9].
- **Co-signed proofs.** An exchange argument for dominated columns and complementary slackness on the fixed LP [D047 pp. 45, 58–59]; the Gomory mixed-integer cut by a disjunction, with the picture x + y ≥ 3.5 giving 2x + y ≥ 4 [D035 p. 18]; the disjoint-copies argument (LP time linear, nodes multiplying) [D035 pp. 25–26].
- **Validity sketches in talks.** Pairwise-incompatible binaries give x + y + z ≤ 1; a subtree isomorphic to an explored one can be skipped [T001 42:23–45:04; H001 pp. 33–34].
- **Bounds and identities in the PDHG work.** Any dual gives a valid bound when every variable is boxed [D055 pp. 10–11]; the objective identity used to fix variables on the optimal face [D052 pp. 4–5]; QuickXplain's test count, Junker's analysis [D059 pp. 8–10]; variance reduction for expected optima [D025 p. 8].

### 7.2 Design moves

- **Cheap where it cannot help.** Incremental bound strengthening without matrix changes, capped passes, no node strengthening on 0-1 matrices because without rounding the LP already implies every deduced bound [D035 pp. 13–15]; compression in O(|E|), under 3% when useless [D030 preprint pp. 4, 12–13]; work limits in touched non-zeros scaled by success [D046 p. 7; D047 pp. 49, 66]; multiplier caps and propagation guards [D046 p. 7; D047 pp. 11, 33].
- **Self-measuring defaults.** A 100-node trial window with periodic re-check; variants raced at the root, the winner kept [D035 pp. 15–16].
- **Sub-MIP operators.** RINS every 100 nodes under a node limit [D037 pp. 6–7]; polishing's adaptive fixing fraction, distance-admitted pool and mutation-first order [D058 pp. 10–12]; RINS sub-MIPs on separate processes, constraints with large slack made lazy, time-indexed fixing only where the solutions agree at t−1, t, t+1 [D057 pp. 30–31] (co-invented).
- **Cheap-to-exact escalation.** Bound strengthening or presolve, then an LP IIS, then complete branch-and-cut on the reduced set; members reported as proved or possible [D059 pp. 12, 16]; a constraint demanding a better objective to find what limits it [D059 pp. 11–12].
- **Determinism.** Races decided by work estimates [T004 5:10–7:10]; collect in parallel, apply in one sequential pass [D047 p. 52]; one passage held back (09, Held back).
- **Concurrency.** A geometric ladder of crossover launches on idle cores, first finisher wins [D051 pp. 4–5]; a root helper thread on a perturbed copy feeding the main root [T004 32:16–33:26]; distributed MIP that keeps the most advanced ramp-up run [T004 42:55–43:39].
- **Hybrids and hand-overs.** Nested dissection over constrained minimum degree at n/32 [D029 p. 5; D030 preprint pp. 8–9]; a centred warm start in scaled space with a backoff until the first step is non-trivial [D053 pp. 4–5]; the corner-push model (bounds fixed by reduced-cost sign, a random positive objective, a restart, a stop on the primal residual) [D052 pp. 5–6]; an iterative solver inside barrier with a hand-over [T007 29:12–30:25].
- **Repeated oracles.** A once-per-problem precompute and a cheap per-call evaluation; low-rank factors multiplied right to left; rows screened by cheap bounds before exact evaluation [D050 pp. 21–23, 27]; violations returned in the master's variables and added in one branch-and-bound pass [D050 pp. 14–16, 24–25].
- **Data structures.** Shared state made consistent only where it is read; modal access to a shared table [D001 pp. 4–5]; readiness signalled in the data itself [D008 TR pp. 12–13]; two stacks growing toward each other [D005 p. 9]; two-level hashing for parallel rows [D046 pp. 5–6]; 32-bit support signatures [D047 p. 45]; Farkas-proof conflicts in a pool of 100 [D047 pp. 63–64]; components solved in presolve, then interleaved 500 nodes at a time [D047 p. 54].
- **PDHG inside MIP.** Rescale after each cut round; keep 1e-6 so new cuts register; heuristic-mode reductions behind a strict feasibility check [D055 p. 13].
- **Crossover start.** A left-looking LU on the candidate columns after singleton elimination, stopped after r pivots [D045 pp. 7–14] (a colleague's slides).
- **Parallel grain.** Split finer near the root where concurrency runs out, coarser deeper, and price the split [D003 TR pp. 9–11; D001 pp. 5–7].

### 7.3 Experiment and evaluation protocols

- **Speedup denominator.** The best sequential code, given every preprocessing gain the method uses [D001 p. 2; D009 pp. 140, 147; D012 TR p. 15]; throughput credited at the baseline's operation count [D002 p. 8].
- **Rivals.** Brought to current hardware and charged with the steps users pay [D002 pp. 14–15; D003 TR p. 13]; a GPU against both its host CPU and the fastest CPU [T007 24:11–25:23]; one box with component speed ratios [D051 p. 6].
- **Sets.** Frozen before the runs with a written rule and named sources [D029 p. 6; D030 preprint p. 10; D032 preprint p. 3]; components tested on their pipeline inputs [D032 preprint pp. 3–4]; graded generated families with realism caps [D054 pp. 7–8].
- **Thresholds and brackets.** Win counts and geometric means at several thresholds [H001 pp. 17–19; T001 23:49–24:38]; brackets by the slower run, ±10% counts, shift 1, an affected subset [D046 pp. 10–12; D047 pp. 5–6]; the aggregate with and without the subset that drives it [D030 preprint p. 12].
- **Phase profiles.** Shares by core count and bracket [T001 27:26–30:20; T004 22:05–24:26; T007 5:49–7:45]; per-model speedup against nodes and root share [H001 pp. 28, 30]; a phase quality test by node bracket [D055 pp. 6–7]; kernel saturation curves [T007 17:07–22:55].
- **Accuracy.** Violations on the original model, the residual chain, a constructed instance before real ones [T007 34:05–40:18; D053 pp. 6–7]; a degraded-baseline and a three-arm control [D055 p. 14]; models converged in at most ten iterations beside the iteration ratio [D053 pp. 11–12].
- **Simulation.** A simulator validated on a real machine, its error direction stated [D022 p. 5]; calibration with a matched toolchain, then the better one on the real machine [D038 p. 15]; the smallest problem that reaches a target efficiency [D022 p. 4]; performance against uncontended latency to reveal contention [D022 pp. 6–7].
- **Variability.** A surprising win re-run before it is reported [D047 p. 40]; a seed example beside a speedup claim [H001 p. 29]; a second random number generator and higher input precision [D025 p. 8].
- **Reporting heuristics.** Anecdotes counted both ways at the same 10% threshold [D053 p. 12]; the aggregate first, then per-model curves [D055 pp. 2, 15–18]; the source and time of every incumbent logged [D057 p. 26].

### 7.4 Writing moves

- One question in the abstract, answered at the end [D012 TR pp. 7, 28; D032 preprint pp. 1, 8; D051 pp. 1, 9–10; D053 pp. 1, 13; D055 pp. 2, 19].
- The diagnosis posed as a question title [D008 TR p. 7]; question titles answered by data in talks [H001 pp. 11, 26–27].
- Findings as numbered observations, each with its gain and its cost [D029 pp. 6–7; D030 preprint p. 18].
- Negatives in plain words [D001 p. 7; D046 p. 12; D047 pp. 18, 65; D053 p. 12].
- Measured, expected and believed kept apart (§5 D).
- A release study opened with the practitioner belief it should change [D035 p. 2]; examples in which the method under report is not enough [D035 pp. 3, 23–26].
- Two conclusions: which option is best, and what any good option needs [D005 p. 48].
- A claim worded at the scale where it was measured, the rest a stated potential [D021] (abstract).
- When another solver's figure differs, name the differences (implementation, environment, test set) instead of ranking [D047 p. 64].
- Pre-readers credited by name [D051 p. 10; D053 p. 13; D055 p. 19].
- In talks: the audience's expectation set up, then measured [T001 13:08–13:43]; the listener's question voiced and answered with a table [T004 18:57–19:10, 21:51]; a bottom line per case with the losing cases kept [T007 44:00–49:03]; adoption told as before, threshold, now [T003 6:15–9:32].
- Neutral lesson from the cards' reading notes: recompute headline ranges and ratios from the table before writing the summary.

---

## 8. Trajectory as seen in the full texts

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

---

## 9. Collaboration pattern

| Period | Coauthors (cards) | His position |
|---|---|---|
| 1989–93, Stanford | Anoop Gupta (13 works: D001–D003, D005–D008, D010–D013, D016, D021); Lam and Wolf (D004); Ng and Peyton (D007); Singh (D011) | first author with Gupta; alphabetical with Lam and Wolf; sole author of the thesis, advised by Gupta [D009 p. 6] |
| 1993–99, Intel and SGI | Schreiber (4: three 1994–95 papers on distributed sparse Cholesky and the out-of-core paper D033); Singh (D016, D022, D038), with Hennessy, Holt and Heinrich on D022 and D038; Hendrickson (D029, D030, D032); Pothen, Simon, Wang (D017); Eisenstat (D031); Lustig (D026); Johnson and McGeoch (D025); Berger, Mulvey, Vanderbei (D028); McCalpin (D034) | first author on D032; second on D029/D030; second to fifth in the architecture papers, thanked for help with the methodology of one [D022 p. 17]; sole author on D014/D027 and D024 |
| 2000–07, CPLEX | Bixby, Fenelon, Gu, Wunderling (D035, D039); Danna and Le Pape (D037, D040); Bixby (D041); Wunderling (D059) | alphabetical team papers; second of three behind Danna; sole author of polishing (D042) and sole inventor (D058) |
| 2008–24, Gurobi | Bixby and Gu (D044, D045, D046, D047, D048; T005); Achterberg and Weninger (D046, D047, D048); Maes (D045); Pan, Holzer, Chen (D049, D050, D057), with Veeramany (D049, D057) and Ma (D049) | alphabetical team papers; fourth author or inventor in each power-grid work; talks alone |
| 2025–26 | none; pre-readers thanked: Achterberg, Lu, Luce, Torres Sanchez [D051 p. 10]; Lu, Torres Sanchez [D053 p. 13]; Dutton [D054 p. 19]; Kempke and Lahrs for draft feedback, Maes for the valid-bound reminder [D055 p. 19] | sole author of all five |

The pattern: a long first-author apprenticeship with one advisor, a decade of short collaborations with specialists in each neighbouring field (orderings, architecture, experimental algorithmics, stochastic programming), then two company teams with stable partners (Bixby and Gu since 1997–98; Achterberg since the Gurobi presolve work), and finally sole authorship with named pre-readers from both his company and the academic PDHG school.

---

## 10. Rejected updates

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

---

## 11. Open gaps

- **Works without an open text.** RINS05 [D040]: its own protocol and dropped variants (the CPAIOR companion covers one application only [D037]). POL07 [D042]: polishing's computational evaluation; the patent has none, and which CPLEX release first shipped polishing stays unverified (that it shipped: later papers use it as a CPLEX switch, 05 §1.2). PROG04 and BR07 [D039; D041]: what the CPLEX feature studies measured and how. ORL96 [D026]: the parallel CPLEX barrier's baseline and set. SIMAX98 [D031] and OOC99 [D033]: test sets and protocols. PRE20 [D048]: differences from the read report. TOMS91, SISC94 and PAN96 are covered by their read report versions or not at all (PAN96 by abstract only [D027]).
- **MIPH26 v1.** Only v2 was read [D055]; the v1-to-v2 reversal in SKILL.md's anatomy is not checked by the cards.
- **Divisions of labour.** Unstated in every co-signed text except the few shares in the header; the CPLEX 6.5 components credited to him rest on Bixby's interview, not on the paper [D035].
- **Spoken evidence.** T002–T007 are automatic captions not checked against the audio; the T005 panel has one attributable turn of his.
- **Variability.** No seeds or repeats in his own papers; the team protocol is known only from Achterberg's account [T005 19:05–20:04].
- **Dates.** PhD 1992 or 1993 [D009 p. 5; D038 p. 19]; joining CPLEX in 1997 or 1998 [T005 5:31–6:08]; his "only foray" remark [T007 59:09–59:34] against the 1993–97 distributed-memory record.
- **Closed code.** Gurobi's and CPLEX's implementations are known only through team accounts and co-signed papers; current defaults are not inferable from these cards.
