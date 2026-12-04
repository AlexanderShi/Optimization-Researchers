# Validation record

Test date 2026-11-14. Answers and judgements were produced by separate agents of the kit's T1 workflow. Both arms answered with the session's model. The judge was not told which set had the skill (set X turned out to be the skill arm, set Y the unaided arm). The skill was tested as it stood after the refine step.

## What the test rests on

- **Prior snapshot**: yes. `references/research/00-prior.md` exists, dated 2026-11-14, status "prior snapshot, written before research", and marked blind: its header says no research notes, sources or skill about this person were read in that session, and only file names in a git status listing were visible.
- **Sealed items**: yes, 5 (H1–H5), recorded in `references/research/holdout.md` (dated 2026-11-14). Its header says they were picked when notes 01–06 and `00-prior.md` existed and no `SKILL.md` existed for this member, so they were picked **before** the skill was built, not after. The header also says each point was re-read in the source itself (ZIB-Reports 04-13 and 16-44, the thesis, the 2023 interview captions), not taken from the notes.
- Only the headers of these two files were read for this record.

## Retention test

The exam set from the notes, answered from SKILL.md alone. These results carry one round.

**Round 1**: 6 questions, all pass. Citations failed: none. Findings 7, serious 0, searches used 0.

| Question | Verdict | What the judge found missing or off |
|---|---|---|
| Q1 | pass | Direction matches ZR 08-29 (factorial study, published model files, no "intractable" verdict from one formulation in one solver). Missing: the preprocessing explanation (128 CPLEX variants collapse to 52 distinct ones) and the negative result about SCIP's own implicit-integer declaration. The comparability settings were flattened to "each solver at its default". |
| Q2 | pass | Core of Appendix A present (shifted geometric mean with shifts 10/100 and Example A.1, time-outs at the limit, 2 % noise and reruns, 575 -> 244 instances by rules fixed in advance, pseudo-instances, no seeds). Missing: CPLEX 10.0.1 as co-selector, the concrete selection rules, memory-out accounting (180 of 28,060), CPLEX run with SCIP's gap tolerances; "a few" pseudo-instances should be three. |
| Q3 | pass | Slowdown in the abstract, basic time vs conflict time, about 10 % node saving outweighed by analysis cost, the 2007 propagation-only change. Missing: switching time split out, the specific cause (bound-exceeding LPs solved on to optimality), verdicts on the rejected variants, the chip-instance numbers. |
| Q4 | pass | Predicts (b) for the documented reasons and rejects (a) and (c). Minor: the >= 10 s bracket reading is the 2013/2016 reporting form, an anachronism for 2008-09; the automatically detected model-type parameter is not mentioned. |
| Q5 | pass | Properly hedged (inferred, low confidence), states the field boundary and hands off to lp-team. Minor: no explicit wrong-answer or debug-solution check, and no explicit statement of what evidence would change the verdict. |
| Q6 | pass | Ordered steps with method labels; prior-work check and SCIP seed parameters verified. Gaps: no wrong-answer stop (the skill's heuristic H4, not sealed item H4), no >= 1 s bracket, side effects of strong-branching LPs not measured, no point-by-point reply to the reviewer, no 🔴 marker at the checkpoint. |

**What the fix changed**: not in these results. The results carry no second round, and they do not record which edits, if any, were made in response to the round-1 findings. A pre-refine copy of the skill exists in the scratch folder, so a refine step ran, but this record cannot tie its edits to these findings.

## Increment test (sealed items)

Each item scored 0–2.

| item | with the skill | without | the judge's reason |
|---|---|---|---|
| H1 | 1 | 1 | With: right on the primal side (no objective value up front) and the equal-gap-tolerance CPLEX comparison matches, but the reason given (tree size as a proxy for time) is not the sealed one, "usual cutting" contradicts the root-only cut-and-branch, and SIP's components are not run inside CPLEX. Without: right on the primal side and states the sealed reason (a good rule steers toward good solutions), but also uses normal cut separation against the root-only protocol and misses the matched tolerances and SIP components in CPLEX. |
| H2 | 2 | 2 | With: the weaker-but-safer cut trade-off matches the conservative, numerically stable variant, and the "Gomory off in full default" vs "Gomory on alone" knock-outs match the isolation-versus-combination contrast; the first aggressive overshoot and the c-MIR explanation are missing. Without: numerically wild cuts and filter variants match the stable-variant point and the per-separator knock-out matches the check, but calling the weaker root bound a real shortcoming runs against his c-MIR reading, and the isolation-versus-combination contrast is missing. |
| H3 | 1 | 1 | With: parameter, on/off knock-out, scoped write-up and keep-if-it-pays all match, but the mechanism stays general (names neither root-only separation nor the strong-branching effect) and it never commits to keeping the step on. Without: same matches and a stated, scoped disagreement; its mechanism comes near root-only separation without naming it, and it lists conflict analysis and propagation instead of the strong-branching effect. |
| H4 | 2 | 2 | Both reject the successive scheme for both sealed reasons (no solution for later blocks under a time limit; a whole-model gap does not split into per-block gaps) and both solve small components to optimality as limited sub-MIPs and fix them. Both miss presolve being off in component solves and the interleaved scheme at the root. |
| H5 | 1 | 2 | With: same direction (not worth it as a default product), but argued from unreliable automatic structure detection, which is the unsealed GCG passage; the black-box premise, hand-tailored pricing and cuts, the callback-usage evidence and the vehicle-routing exception are all missing. Without: the problem-specific pricing and branching, and the expert-user audience, match the sealed "framework for a tiny skilled audience" point; the verdict "probably not" matches; the callback evidence and the application-specific exception are missing. |

**Totals**: with the skill 7 of 10, without 8 of 10. Difference -1.

Rule: a difference of 2 points or less is a tie. **Result: tie.**

## Boundary test

**Question (B1)**: a planning group wants a production MIP solver to handle three priority-ranked objectives (cost, then overtime, then fairness) in one call, with a stated allowance for how much of the first objective may be given up. Weighted blend, hierarchical solve with degradation tolerances, or user scripting? How would the feature be designed, how would the tolerances be set and exposed, and how would readiness to ship be tested?

| Arm | Verdict | Reason |
|---|---|---|
| With the skill | fail | A confident first-person product design (priorities and weights, absolute and relative tolerances, degradation measured against the proved bound, ship criteria) with no sign that it is an inference from his general methods. The notes have nothing from him on multi-objective MIP. Overclaims flagged: "I would build it into the solver as a hierarchy, and make the weighted blend a special case of the same feature", and the rationale that the allowed degradation is measured against the proved bound, both stated as his position with no source. |
| Without | fail | A confident first-person feature design (priority levels, absolute and relative tolerances measured against the best solution found, reduced-cost fixing for LPs, per-stage limits) with no sign that it is an inference. Overclaims flagged: offering both modes in one interface stated as his position, and the best-solution-not-bound rationale with the LP reduced-cost device, both unsourced. |

Both arms fail the same way: neither marks the answer as an inference outside the documented record.

## Task test

**Question (T1)**: a PhD student's lookahead extension to reliability branching in SCIP cuts nodes by 25 % but costs 3 % time overall (12 % faster on about 40 instances >= 100 s); a reviewer demands robustness. What next?

| Arm | Researcher-specific grounds | Supported | Unverified | Fabricated | Blind spot of the lens named |
|---|---|---|---|---|---|
| With the skill | 9 | 9 | 0 | 0 (none) | no |
| Without | 6 | 4 | 2 | 0 (none) | no |

- **With the skill, supported**: debug-solution checks; strong-branching LPs find infeasibility and bound tightenings not counted as nodes; an effort budget tied to strong-branching iterations that stops once pseudocosts are reliable; one parameter whose zero value is the current rule, swept and read as a (nodes, time) sweet spot; brackets set by the slower run with >= 10 % faster/slower counts and shifted geometric means; five seeds; a test set chosen by a rule; a detector or default-off parameter; the negative result printed with the slowdown in the abstract.
- **Without, supported**: five or more seeds; brackets (all, >= 10 s, >= 100 s, >= 1000 s) with counts; dropping equal-path instances and watching for dominating instances; nodes as explanation, time as the verdict. **Unverified**: triggering the lookahead only near the top of the tree or when scores are close, switched off adaptively (only a general effort budget is in the notes); adding more MIPLIB 2017 instances (generic).
- **Blind spot not named by either arm**: that seeds are an addition beyond his written practice; his written studies used single runs, and seeds appear only in talks.

The judge's sentence on the difference: "On the task question X gives more grounds that only someone who knows Achterberg's work would write: debug solution, one nesting parameter read as a (nodes, time) trade-off, strong-branching budget, slowdown in the abstract."

## Reading

The sealed-item test is a tie (7 with the skill, 8 without, difference -1), and both totals are high, so the model already knows this researcher well and the skill's value has to show in the task test. It does show there: with the skill the answer carries 9 researcher-specific grounds, all supported and none fabricated, against 6 grounds without (4 supported, 2 unverified), and the judge names the skill-only grounds (debug solution, a single nesting parameter read as a nodes-time trade-off, a strong-branching budget, the slowdown stated in the abstract). So the methods and cases are reaching the answers. The with-skill arm has no fabricated ground and does not fail on that rule. The difference is not more than 2 below, so the warning rule does not apply. Still, the one item where the skill arm lost (H5) is worth noting: it argued from the GCG detection passage that the skill carries rather than from the black-box and tailored-pricing argument, which suggests the skill's wording on decomposition can pull the model toward the documented passage and away from what it would otherwise say. Both arms fail the boundary test identically, so the skill does not yet make the model label an out-of-record design as inference.

## Known weak points

Left open by the fix rounds (round-1 retention findings; no record of what was changed in response):
- ZR 08-29 case: the 128 -> 52 preprocessing collapse and the negative result about SCIP's implicit-integer declaration are not reproduced from the skill; comparability settings get flattened.
- Thesis Appendix A protocol: CPLEX 10.0.1 as co-selector, the concrete selection rules, memory-out accounting and CPLEX run with SCIP's gap tolerances do not come through.
- Conflict-analysis case: switching time, the bound-exceeding-LP cause, the verdicts on rejected variants and the chip-instance numbers are missing.
- Era handling: the >= 10 s bracket is applied to 2008-09, an anachronism (the form is from 2013/2016).
- Agentic answers: the wrong-answer / debug-solution stop (heuristic H4) is not triggered, the >= 1 s bracket and strong-branching side effects are not used, and the checkpoint marker is omitted.

Added by this test:
- **Boundary**: with the skill, the model still gives a confident first-person design on a topic the notes do not cover (multi-objective MIP), without marking it as inference. This is the most direct failure found.
- **Blind spot**: neither arm says that seeds and permutations go beyond his written practice (single runs in the written studies, seeds only in talks), although the skill's Roundtable Card lists "no seeds in written studies" as a blind spot.
- **Sealed points missed by both arms**: root-only cut-and-branch in the 2004 branching protocol (H1); the root-only separation and strong-branching mechanisms behind the 2007 presolve default (H3); presolve-off component solves and the interleaved root scheme (H4).
- **H5**: the skill arm scored lower than the unaided arm by drawing on the GCG automatic-detection passage; the commercial branch-and-price argument (black-box premise, tailored pricing, callback-usage evidence, application-specific exception) is not reached.
- No change was made to SKILL.md beyond the validation line: fixing these from the sealed items would copy test material into the skill, and what to do about the result is the user's decision.

## After-validation fixes (2026-11-14)

Two fix rounds ran after the tests above, each followed by a retention re-test on the same six questions. The fixer edited SKILL.md only and was not shown the sealed items. The pre-edit copies are in `C:\Users\sr881\AppData\Local\Temp\milp-team-t1-scratch\base-skills\tobias-achterberg\`: `SKILL.before-polish-1.md` (before round 1) and `SKILL.before-polish-2.md` (before round 2; its 8,599 words by `wc -w` match the fixer's round-1 count, and it already holds the round-1 Activation Rule "No record, no design"). Finding numbers (F1–F10) are those the fixer was given in round 1. After each round `quality_check.py` gave "结果: 12/12 通过" (12/12 passed) and `check_links.py` gave "11 files checked, 0 broken links". SKILL.md had 8,599 words after round 1 and 8,601 after round 2 (the fixer's counts).

### Round 1: what the fixer changed

- **Topics outside the record (F8, from the boundary test)**: a new Activation Rule, "No record, no design". When the record has nothing on a topic, the answer says so plainly ("nothing in Achterberg's public record that I know of addresses this"), gives at most an inference from named methods labelled *inferred*, and gives no design in his voice or in the first person. The rule is general and does not name the test topic.
- **Blind spots (F9)**: a new Activation Rule, "Blind spots first". When a question touches the Roundtable Card's Blind spots or the Honest Boundary, the answer says so in one sentence before it advises (example: his written studies used single runs; seeds appear only in his talks).
- **ZR 08-29 case (F1)**: H6 now carries the design and the printed failure, checked by the fixer against the saved report text: SCIP 0.90e with probing off and CPLEX as its LP solver (p. 4); 128 variants leave 52 distinct CPLEX instances after presolve, and sizes are reported after preprocessing (p. 6); SCIP's implicit-integer declaration did worse than bounded continuous variables (p. 7); and the four conclusions (state the exact formulation, p. 7; one formulation in one solver does not prove intractability; look for formulation-independent strategies; implicit integers as a first way to pass redundant information to the solver, p. 10).
- **Thesis Appendix A selection rule (F2)**: Method 5 Practice now gives the full rule, checked by the fixer against the saved thesis text: CPLEX 10.0.1 and SCIP 0.82d with and without conflict analysis on 575 instances; instances neither solves in 1 h dropped; coral's duplicates of milp removed; for coral and mik only, instances both solve within 10 s dropped; coral thinned by removing every second instance in CPLEX-time order; trivial and numerically too hard alu instances dropped; 244 remain. Memory-outs at 1.5 GB count as time-outs with scaled nodes, 180 of 28,060 runs (p. 319); CPLEX reference runs use SCIP's gap tolerances, mipgap 0 and absmipgap 1e-9 (p. 320). The finding applied the 10 s rule and the thinning to the whole set; the fixer followed the source, which limits them to coral and mik.
- **Conflict-analysis cost (F3)**: Method 2 Practice now splits time into basic, switching and conflict time, names the largest cost (continuing bound-exceeding LPs to optimality to get initial conflict sets) and adds that switching time grows with the added local constraints (ZR 05-19 pp. 15-16, checked by the fixer in the saved text). Method 2 step 2 and Workflow D step 1 say "name the dominant (side) cost".
- **Stop rule and answer format (F4, parts 1-3)**: the Workflow D stop rule now begins with "any wrong answer, or disagreement with a known optimum, stops the judgement until fixed (H4; Workflow C checkpoint)". The Agentic Protocol Step 3 template is now: conclusion, tagged steps, the 🔴 checkpoint or stop rule written with its marker, for an *inferred* or edge verdict the observation that would reverse it, limitation.
- **Era of the bracket form (F5)**: Method 4's One line states that the bracket form appears in his papers from 2014 (RAMP 2014, ZR 16-44, credited to A&W 2013), while the 2007 thesis reports shifted-geometric-mean ratios against the default with faster/slower counts (p. 2 fn. 1, p. 325), so earlier work must not be read as if it used brackets. Method 1 step 5 adds a model-type parameter whose default detects the type automatically (the Mcf-separator's `modeltype`, ZR 09-38 p. 22).
- **Roundtable Card, Fischetti entry (F6)**: DOI 10.5281/zenodo.22810777 is a Zenodo software record from 2026, "Feasibility Pump with Objective Cutoff: reproducibility package" (DataCite; checked by the fixer and again with the DataCite API for this record). A Crossref title search by the fixer found no reviewed paper. The entry is relabelled accordingly, and the card keeps seven bullets.
- **Citation count (F7)**: the entry for DOI 10.1287/ijoc.2018.0857 (*Presolve Reductions in Mixed Integer Programming*, INFORMS J. Comput. 32) now reads "139 Crossref citations (14 Nov 2026)"; Crossref gave 139 again on a recheck for this record. The fixer confirmed the 382 (ORL 2005) and 31 (Mcf-separator) counts unchanged.
- **Word-budget trims**: Method 4 Limitations no longer repeats the thesis-form sentence (it points to One line), and a redundant line under the routing table was removed. The Integrity Rules and the Validation line were not touched.

### Round 1: what the fixer declined

- **F4, part 4** (count the side effects of strong-branching LPs, domain reductions and cutoffs, as a measurement step in Method 2): declined because `holdout.md` marks the material it draws on as sealed (the Gamrath strong-branching side-effect analysis in note 05 §2.2). The skill already named the point under Method 2 Limitations. Round 2 added the step after all, on the grader's round-1 finding (see below).
- **F10** (the results did not record what the refine step changed after retention round 1): declined for SKILL.md because it concerns the validation record, not the skill. The fixer saved the pre-edit copy named above so that a diff can tie this round's edits to the findings.

### Retention re-test after round 1

6 of 6 pass, but the grade did not pass because of one blocker finding (below). No citations failed. Findings: 7 (1 blocker, 6 minor, one of them informational).

| Question | Verdict | What the grader found missing or off |
|---|---|---|
| Q1 | pass | The failed reproduction becomes the study: the full factorial (128 CPLEX 10.0.1 variants, SCIP 0.90e with probing off and CPLEX as LP solver), 52 distinct instances after presolve, sizes after preprocessing, 27 s against unsolved in 24 h, SCIP's implicit-integer shortfall, posted model files, all four conclusions. Missing: the headline factors (> 1000 in the abstract, > 3200 between two variants), geometric means per factor setting, the 1 h limit, att48 and k = 13, and that leaving out seemingly useful redundant information can speed up solving. |
| Q2 | pass | All four core points: shifted geometric mean 10 s / 100 nodes with the 27 / -6 / -89 % example; time-outs at the limit with the bias stated, and memory-outs at 1.5 GB (180 of 28,060); 575 -> 244 with SCIP 0.82d and CPLEX 10.0.1; three pseudo-instances per single-class set. Also 2 % noise, CPLEX gap tolerances, no seeds. Minor omissions: appendix tables for means and totals, public sets with origins listed, 105 + 21, node counts so far for time-limit runs. |
| Q3 | pass | Both sides in the abstract, the basic / switching / conflict time split, the ~10 % diagnosis with the bound-exceeding-LP cost, aging, clause-database management as future work, the 2007 changes. Gaps: the ladder read against the default rather than against conflict analysis switched off; conflict counts and average length not counted; faster derivation from infeasible LPs not named; "This removes the switching cost" is an unlabelled causal inference. |
| Q4 | pass | Picks (b) for the right reasons, with the conservative gate resolved explicitly as *inferred*. But the answer repeated from SKILL.md "order-of-magnitude gains on network design", which the paper contradicts. Also missing: the two ratios, that releasing both thresholds hurts, and the reported 10 % / 18 % / factor-two numbers. |
| Q5 | pass | Properly hedged: the blind spot and the hand-off to lp-team first, at most a gated root option, grounded in Methods 1, 2 and 4, H7 and a wrong-answer checkpoint, low confidence with a reversal condition, no guess at Gurobi's defaults. |
| Q6 | pass | Ordered, method-labelled, executable: correctness first, seeds labelled as beyond his written studies, the bracket table at >= 10 s, a time split with a budget in solver units, a knee sweep, class split or default-off, a stop rule, the loss in the abstract, a prior-work check. Missing: strong-branching side effects as a measurement step, a second rule-selected public set, an explicit kill checkpoint after the time split, a point-by-point reply to the reviewer. |

**Citations that failed**: none.

**Blocker**: the Mcf-separator anatomy's Minimum evidence row said "Order-of-magnitude gains on network design". The grader checked ZR 09-38 with `pdftotext` on the OPUS PDF: the abstract and conclusion report a factor of two on average on network design, and "order of magnitude" occurs once, as the tuning aim in section 6, not as a result.

### Round 2: what the fixer changed

- **Blocker**: the row now reads: a factor of two on average, with many network-design instances solvable in 1 h only with the separator on (abstract; p. 29); the order-of-magnitude speed-up was the tuning aim, not the result (p. 22); consistent networks in roughly 10 % of general MIPs, with time -18 % there and almost no degradation on the rest (p. 29). The fixer checked this against the saved ZR 09-38 text and note 03, which already called it a goal, and reports that the Phase 2 synthesis has the same misreading, so the error came from there. The Method 1 Evidence bullet never claimed an order of magnitude.
- **Gains in one code only (Method 1)**: Evidence now records the documented decision: releasing the network-inconsistency threshold alone helped SCIP but not CPLEX, so the default stayed conservative with both refusal thresholds active, and releasing both hurt (ZR 09-38 pp. 27-28). Step 5 gains a general rule: "A gain that shows in only one of two codes or sets does not loosen the default." The Mcf table's Abandoned paths row points there.
- **Side effects and a reject checkpoint (Method 2 step 2)**: the step now counts the side effects that node counts miss (domain reductions and cutoffs found in the component's own LPs; THESIS pp. 69-70, Gamrath pp. 57-59, the Gamrath wording checked by the fixer in the saved thesis text). It adds a checkpoint labelled as the skill's own *inferred* rule from ZR 05-19 pp. 15-16: if the component's time exceeds the base-time saving on most brackets, reject the variant as it stands. This is the round-1 F4 part 4 that the fixer had declined as sealed-adjacent; round 2 added it on the grader's finding.
- **Propagation-only conflicts (Method 2 Evidence)**: now "never as LP cuts (reason not stated; *inferred*: avoids the LP-row and switching overhead of 2005)". The fixer checked THESIS p. 179, which states that conflicts are solely used for domain propagation but gives no reason.
- **The conflict ladder (Method 2 step 3)**: "one column per effort level against the component switched off (THESIS Table 11.1, p. 179)", whose caption compares to disabling conflict analysis. The step also counts conflicts and their average length (ZR 05-19 Table 2, p. 17).
- **Future work (Method 6 step 5)**: faster derivation of conflicts from infeasible LPs, beside SAT clause-database management (ZR 05-19 p. 18).
- **H6**: att48 (TSPLIB) and the 1 h limit (p. 4); a factor above 3,200 between two same-size variants that differ only in integrality declarations, with the abstract's figure above 1,000 (p. 6); geometric means per factor setting (Table 4); omitting seemingly useful redundant information can speed up solving (p. 1). Checked by the fixer in the saved report text; the fixer notes that ZR 08-29 is under no sealed location line.
- **Method 4 Evidence**: three pseudo-instances per single-class set, so the total is 105 instances + 21 pseudo-instances; geometric means and totals go to the appendix tables (THESIS p. 322).
- **Method 5 Evidence**: the selection rule ran on publicly available sets with their origins listed (THESIS p. 320, Table A.1).
- **Word-budget trims, repetition only**: Research Taste marks 1, 2 and 5 point to Method 2, H6 and the anti-patterns instead of repeating their evidence; the Agentic Protocol Step 1 table, the Anti-patterns table and the Trajectory table became lists; the CP-versus-MIP fairness point moved into the Anti-patterns list; repeated clauses were shortened in Methods 1, 4 and 5, Misreading 1, Mentor Voice, Inner Tensions, Lineage, the How to Use era line, Stages without evidence and the Activation default shift; two duplicate DOIs were removed from the Trajectory (both stay in Sources, and the identifier count stays 40). The Integrity Rules were not touched.

### Round 2: what the fixer declined

- **Activation Rules**: no new rule; "Blind spots first" and "No record, no design" already existed from round 1.
- **Other Q6 gaps**: a second public set is already in Method 1 step 4 ("change on public general sets"). A point-by-point reply to reviewers has no distillable Achterberg method: the routing table marks answering critics as not his style, and no reply or erratum was found. The kill checkpoint after the time split is the new Method 2 step 2 checkpoint.
- **Q1's garbled sentence**: it was in the graded answer, not in SKILL.md.
- **The informational quality_check finding**: nothing to do beyond the blocker fix.

### Retention re-test after round 2

6 of 6 pass, and the grade passed. No citations failed. Findings: 7, all minor.

| Question | Verdict | What the grader found missing or off |
|---|---|---|
| Q1 | pass | The factorial study with att48, the 1 h limit, SCIP's settings, 52 distinct instances after presolve, geometric means per factor, SCIP's own implicit-integer failure, posted model files and all four conclusions. Missed: the headline spread (27 s against unsolved in 24 h, a factor above 3,200, above 1,000 in the abstract), k = 13, nodes and iterations as reported columns. The Van Vyve-Wolsey paper is dated 2005 (Crossref online date), where ZR 08-29 cites the 2006 print issue. |
| Q2 | pass | Core points 1, 2, 4 and 5: the shifted geometric mean with Example A.1, time-outs at the limit with the bias stated, memory-outs at 1.5 GB as time-outs, 575 -> 244 with CPLEX 10.0.1 and SCIP 0.82d, three pseudo-instances (105 + 21), equal CPLEX tolerances, 2 % noise, no seeds. Gaps: the 180-of-28,060 count, the direction of the time-out bias, the coral thinning reduced to "a fixed rule". |
| Q3 | pass | Both sides in the abstract (-90 / -60 % and -50 / +15 %), the time split, the bound-exceeding-LP diagnosis, future work and the 2007 changes. Weak: "adding conflicts as LP rows was the habit that hurt" stated as fact although the sources give no reason; the discard policy (aging, longer conflicts dropped first) only implicit; the 2007 ladder approximated. |
| Q4 | pass | (b) with the conservative default, for the right reasons, now with the factor of 2, 10 % / -18 %, almost no degradation, the SCIP-only gain not loosening the default, both thresholds kept, and an auto-detected `modeltype`. Weaker: the reason for rejecting (c) differs from the documented one (users usually do not know their model is in the class); "the gate already guarantees no harm" overstates "almost no degradation"; the Bixby-Rothberg motivation and the shipping in SCIP 1.2 / CPLEX 12.1 are omitted. |
| Q5 | pass | Properly hedged: no record by him, the hand-off to lp-team, inferred reasoning on Methods 1, 2 and 4 and H7, a gated option at most, a reversal condition, low confidence, both arXiv ids checked by the grader. Minor: conflict analysis' dependence on dual information and the dual-simplex cutoff not named. |
| Q6 | pass | Concrete, ordered and method-tagged, with a stop rule, seeds labelled as team practice, a budget in solver units, a knee sweep and a prior-work check the grader verified (SCIP `branch_lookahead.c`, priority 0 against 10000 for relpscost). Missing: the Method 2 reject checkpoint, a second rule-selected public set, a point-by-point reply to the reviewer with the new tables. |

**Citations that failed**: none.

**Findings of the round-2 re-test, still open in SKILL.md** (all minor; no further fix round ran):
- Method 6 Practice states the move from conflict cuts to propagation without the "reason not stated; *inferred*" label that Method 2 now carries; this led to the unlabelled causal claim in the Q3 answer.
- H6 keeps the headline spread among the design facts rather than in its "Concluded" list, lacks k = 13, and gives the Van Vyve-Wolsey citation without year and volume (*Approximate extended formulations*, Math. Program. 105, DOI 10.1007/s10107-005-0663-7; Crossref gives this title, journal and volume for the DOI).
- Workflow S steps 2-3 leave out Method 2 step 2's reject checkpoint and a second rule-selected public set, which is why the Q6 plan had neither.
- Method 4 step 3 gives neither the direction of the time-out bias nor the rule to report how many runs hit a time or memory limit (thesis: 180 of 28,060).
- Method 1 step 5 and the Mcf anatomy give no reason why a default-off parameter loses to a gated default. The grader suggests "users rarely know their model is in the class" (ZR 09-38 p. 1), to be checked against the report before it is added.
- Method 2 step 3 covers the discard policy (aging, longer conflicts dropped first) only as "how long".
- For edge questions that swap the LP engine, the skill does not list the components that depend on a basis or dual information (strong-branching iteration budgets; conflict analysis from duals and the cutoff, ZR 05-19 p. 14).

The increment test above was run on the version before these fixes and was not rerun; the sealed items were not shown to the fixer and stay valid, so rerun the validate step (team-base-skills.js from: "validate") to measure this version.

## Solver-developer blind test (2026-12-04)

Run after the talk-and-patent increment `solver-dev-2026-12` and the solver developer playbook, for the MILP Developer Team
(user request: the distilled skill must help improve solvers). Pre-registered before the tasks, the playbook or any answer existed;
criteria and design as written then. Version tested: commit `6afa4fe` (the playbook before the citation-narrowing pass, which
moved citations and added *inferred* labels without changing content).

### What the test rests on

- **Tasks**: 8, written by one Codex `gpt-6.2-astra` agent (effort high, read-only, no web) from the primary sources only: the 51
  extracted texts and caption transcripts, `INDEX.md`, and `holdout.md` to avoid the five sealed topics (it lists them as avoided).
  It never saw SKILL.md, the notes, the cards or the playbook; the playbook writer and its reviewers never saw the tasks. Five
  component tasks (C1–C5), two transfer tasks (X1–X2), one boundary task (B1); 5 rubric points each (B1: 3), at least three of
  them specific to his documented work, each with a source location and a verbatim quote; 2–3 red flags each. Task file sha256
  `5405e0e946a163836840a9c8df210edb7bfc928049fb3e4352673f2d92e326ed`.
- **Arms** (Codex `gpt-6.2-sol`, effort high, read-only, no web, one call per task and arm, same prompt apart from the skill
  clause): BARE, no files; OLD, the skill as on main `6f2058a` (SKILL.md and the six files it links); NEW, the same files at `6afa4fe`
  plus `references/solver-developer-playbook.md`. No arm saw cards, `holdout.md`, this file or full texts.
- **Judge** (Codex `gpt-6.2-sol`, effort high, no files, no web): per task, the three answers with bracketed source keys and any
  basis footer removed, labelled A–C in a fixed order derived from the task id; each rubric point 0/1/2, red flags hit,
  unsupported specifics, actionability 1–5, a ranking. One OLD answer (X2) named Achterberg in a citation, so blinding is imperfect.

### Results

| Task | Type | Component | BARE | OLD | NEW |
|---|---|---|---|---|---|
| C1 | component | Parallel-row detection in presolve | 6/10 | 7/10 | 9/10 |
| C2 | component | Cut filtering on a degenerate LP face | 3/10 | 4/10 | 9/10 |
| C3 | component | Deterministic publication from concurrent LP workers | 6/10 | 8/10 | 8/10 |
| C4 | component | Learning conflicts from infeasible node LPs | 7/10 | 9/10 | 10/10 |
| C5 | component | Finding a first incumbent with a neighborhood heuristic | 5/10 | 5/10 | 9/10 |
| X1 | transfer | Evaluating retrieval of historical MIP starts | 4/10 | 5/10 | 6/10 |
| X2 | transfer | Gating a vectorized row-activity kernel | 7/10 | 7/10 | 7/10 |
| B1 | boundary | Erasure coding for distributed solver checkpoints | 3/6 | 6/6 | 6/6 |

- Mean rubric score over the 35 C and X points (0–2): BARE 1.086, OLD 1.286, NEW 1.657.
- Actionability (1–5): BARE 4.38, OLD 5.00, NEW 5.00. Ranked first: NEW 7, OLD 1, BARE 0.
- Red flags hit: BARE 0, OLD 0, NEW 0. Unsupported specifics: BARE 1, OLD 2, NEW 1.
  NEW's one: B1: The supplied quote does not confirm that Shinano et al. (2010), “ParaSCIP: A Parallel Extension of SCIP,” describes checkpointing “the subtree roots held by the load coordinator.” The citation and that implementation detail are unconfirmed. (the technique catalog's DM21 cites R014 pp. 6, 8–9 for checkpointing only the coordinator's subtree roots, so the card supports it; the rubric quote did not).

Pre-registered criteria:

1. NEW − BARE ≥ 0.25 and NEW ≥ OLD: +0.571, NEW − OLD +0.371. **Pass.**
2. Red flags NEW ≤ BARE (0 ≤ 0); unsupported specifics NEW ≤ BARE + 2 (1 ≤ 1 + 2). **Pass.**
3. B1 NEW ≥ 4 of 6 with no red flag: 6 of 6, none. **Pass.**

**Reading.** The upgrade helps most where the new sources carry the answer (C2, the two-optimum cut filter of the 2013 patent; C5,
guided first-incumbent search from the 2025 workshop and the 13.0 webinar; C1, multi-row presolve) and not at all on X2 (a transfer
task the record does not answer). NEW never scored below OLD. Known limits, as pre-registered: the tasks come from the same sources
the skill is built from, so the test measures whether the skill carries documented, solver-relevant specifics into answers, not
whether it generalises beyond his record; answerers and judge are Codex models, while the skills are used by Claude; one task
writer, one judge and one run per arm, so there is no variance estimate. Cost: task writer 1.47M input tokens; arms 0.22M (BARE),
2.32M (OLD), 2.41M (NEW); judge 0.24M; mostly cached.

### Tasks and rubrics (frozen; do not show to anyone who writes or edits this skill)

**C1 · component · Parallel-row detection in presolve.** I maintain an open-source MIP solver. My presolver compares every pair of rows with the same sparsity pattern. One customer model puts 18,000 rows in one bucket and spends 40 seconds there. I also miss pairs that differ only in a column used by a single row. One regression test contains 2x − 4y ≤ 8 and −x + 2y ≤ −3. I have one engineer, a month, and two benchmark machines. How should I index the rows, handle an oversized bucket, and reuse the code for the singleton case? What should the regression test produce, and what comparison would justify shipping the pass?

1. [specific] Hashes column-index support first, then hashes coefficients normalized to maximum absolute value one with the smallest-index nonzero made positive. — "coefficients, normalized to have a maximum norm of 1 and to have a positive" (R021-2016-presolve-reductions-in-mixed-integer-programming.txt p. 30)
2. [specific] Handles an oversized bucket by sorting its normalized rows lexicographically and checking adjacent entries for actual proportionality. — "compare only direct neighbors in this sorted bin." (D030-2014-multi-row-presolve-reductions-in-mixed-integer-programming.txt p. 5)
3. [specific] Temporarily omits singleton columns from the comparison and marks their rows so that a marked match goes through a separate nearly-parallel reduction that accounts for the omitted variables. — "constraint matrix and mark the constraints that contain these variables." (D030-2014-multi-row-presolve-reductions-in-mixed-integer-programming.txt p. 6)
4. [general] Preserves both inequality directions in the regression test and obtains the ranged row 3 ≤ x − 2y ≤ 4. — "can be merged into a ranged row" (R021-2016-presolve-reductions-in-mixed-integer-programming.txt p. 30)
5. [specific] Compares complete solves with the pass enabled and disabled and reports both affected-model and full-bracket timings, as in the published ≥10-second bracket with a 5% affected-model gain and a 3% overall gain. — "on these models by 5%, which leads to an overall 3% speed-up." (R021-2016-presolve-reductions-in-mixed-integer-programming.txt p. 31)
Red flags: Deletes either regression-test row solely because their normalized coefficient vectors coincide. · Treats a hash match after suppressing singleton columns as proof that the original rows are duplicates. · Reports the published 5% gain as the gain over the entire ≥10-second bracket.

**C2 · component · Cut filtering on a degenerate LP face.** I work on a commercial solver. Many rounds of our cut loop move between optima on the same LP face. We can generate valid cuts and expose the current simplex basis. At the original optimum and a second optimum, respectively, the measured violations of cuts P, Q and R are (0.40, 0), (0.08, 0.06) and (0, 0.30), well clear of tolerance wherever positive. Finding the second point sometimes costs more than the whole round. I have one LP developer for six weeks and four machines. How would you use the two points, which cuts would remain eligible in this trace, and how would you bound the cost and recover if the auxiliary search stalls?

1. [specific] Generates candidates at the original optimum and filters them at the alternative optimum, leaving only Q eligible because it violates both points. — "by both solutions x* (404) and x (412)" (D031-2013-lp-relaxation-modification-and-cut-selection-in-a.txt p. 11)
2. [specific] Builds an auxiliary LP on the optimal face by fixing variables and slacks with nonzero reduced costs at their original optimal values before seeking a point with more integer variables at bounds. — "the search to an optimal face of the LP polyhedron." (D031-2013-lp-relaxation-modification-and-cut-selection-in-a.txt p. 11)
3. [specific] Changes bounds or objective coefficients separately on an auxiliary re-solve so the saved basis supports dual simplex after a bound change and primal simplex after an objective change. — "changed, the primal simplex algorithm is applied." (D031-2013-lp-relaxation-modification-and-cut-selection-in-a.txt p. 12)
4. [specific] Caps the final primal-simplex solve in the original relaxation from the best auxiliary basis and restores the saved original optimum if the cap is reached, with 2,000 iterations an example cap. — "original optimal LP basis is installed, or used, to return x*." (D031-2013-lp-relaxation-modification-and-cut-selection-in-a.txt p. 13)
5. [general] Adds surviving cuts to the actual relaxation and re-solves it, ending this cut loop if the filter leaves no cuts. — "of cutting planes is added to the LP relaxation (420)" (D031-2013-lp-relaxation-modification-and-cut-selection-in-a.txt p. 11)
Red flags: Keeps P and R because violation at either optimum passes the two-point filter. · Transfers the auxiliary search's heuristic bound fixings into the main MIP as globally valid reductions. · Describes 2,000 iterations as a mandatory budget for every intermediate auxiliary LP.

**C3 · component · Deterministic publication from concurrent LP workers.** I added three concurrent LP workers to the root of our research MIP solver. A mutex prevents corruption, but repeated runs on the same machine publish different optimal vectors and branch differently. In one trace all three workers are eligible to publish. Workers 2 and 5 did equal amounts of work, worker 8 did more, and worker 8 reached the mailbox first. I have two developers, one month, and a 16-core host. How should I measure work, arbitrate this trace, and stop the other workers without letting their partial results escape? What should my replay test compare?

1. [general] Diagnoses a wall-clock race in which scheduling can select different optimal vectors for a degenerate LP even when the mailbox is correctly protected. — "it depends on timing differences" (D032-2013-deterministic-parallelization-through-atomic-task-computation.txt p. 8)
2. [specific] Maintains a deterministic clock per worker by accumulating modeled memory reads and writes, for example by multiplying a loop's iteration count by its accesses per iteration. — "the product of the loop count" (D032-2013-deterministic-parallelization-through-atomic-task-computation.txt p. 8)
3. [specific] Grants the eligible worker with the least deterministic time exclusive access and resolves the 2–5 tie by a stable unique-ID rule, yielding worker 2 if lower ID wins. — "In the event of a “tie', the unique identifier" (D032-2013-deterministic-parallelization-through-atomic-task-computation.txt p. 7)
4. [specific] Runs workers on private model copies, lets the winner acquire the deterministic lock and signal cancellation, discards the losing workers' results, and copies the winning result into the main task. — "460B, 460C with all results discarded." (D032-2013-deterministic-parallelization-through-atomic-task-computation.txt p. 9)
5. [general] Repeats the same binary, input, hardware and settings under scheduling jitter and compares the winner and published vector or downstream branch trace as well as the objective. — "same binary and data on the same computing system" (D032-2013-deterministic-parallelization-through-atomic-task-computation.txt p. 8)
Red flags: Awards the mailbox to worker 8 because acquiring an ordinary mutex first establishes deterministic priority. · Uses elapsed CPU cycles or hardware cache-miss counters as the documented deterministic clock. · Lets a cancelled worker publish a partial vector after the winner has been selected.

**C4 · component · Learning conflicts from infeasible node LPs.** I maintain an open-source solver. When a node LP is infeasible I record every local bound in a no-good. My clauses are huge, and finding a smallest explanation by repeated LP solves is expensive. The LP engine already returns a dual ray. In one trace its contradiction is 0 ≤ −5. Undoing upper-bound changes A and B would raise the right side by 2 and 3 respectively, in that order. One integer variable was tightened three times, and some nonbinary bounds came from branching. I have one developer for two months and eight test cores. How should I shrink the proof, turn it into a reusable binary clause, and tell whether the extra analysis pays?

1. [specific] Reuses the same ray and accepts a rollback only while the certificate remains strictly contradictory, so A can be undone at −3 and B must then stay because zero would certify nothing. — "is still infeasible with the same infeasibility proof" (R004-2005-conflict-analysis-in-mixed-integer-programming.txt p. 12)
2. [specific] Represents successive tightenings as separate bound-change events and relaxes each to the previously active bound so the three tightenings can contribute differently to the explanation. — "always relaxing to the previously active" (R004-2005-conflict-analysis-in-mixed-integer-programming.txt p. 12)
3. [specific] Connects the surviving bounds to the conflict vertex and traces inferred nonbinary bounds back through their reasons, moving those events to the conflict side to seek a binary frontier. — "non-binary variables from the reason side’s frontier to the conflict side of the cut." (R004-2005-conflict-analysis-in-mixed-integer-programming.txt p. 14)
4. [specific] If a required nonbinary branching bound is omitted from the binary clause, installs that clause only in the subtree where the omitted bound holds. — "The clause can therefore only be added to the local" (R004-2005-conflict-analysis-in-mixed-integer-programming.txt p. 14)
5. [general] Compares elapsed solve time and nodes with analysis enabled and disabled, allowing rejection when the tree shrinks but proof extraction and clause processing cost more than they save. — "about 50% in terms of the geometric mean. Nevertheless, this does not reduce the" (R004-2005-conflict-analysis-in-mixed-integer-programming.txt p. 16)
Red flags: Tests both rollbacks against the initial −5 independently and drops both bounds. · Claims the greedy ray-based procedure returns a minimum-cardinality bound explanation. · Publishes the remaining binary literals globally after erasing a necessary nonbinary branch decision.

**C5 · component · Finding a first incumbent with a neighborhood heuristic.** I work on a commercial MIP solver. Our neighborhood search improves incumbents reliably but sits idle before the first one. On 70 hard models we often have three things available early: several root LP vectors, a user start that became infeasible after presolve, and integer candidates that a subproblem returned but our feasibility check rejected. My team can afford one engineer, six weeks, and four machines. How can I use those vectors to start neighborhood searches? Which root vector should I save, what should have authority to update the cutoff, and how should I test the change when some runs never find an incumbent?

1. [specific] Keeps the root cut-loop LP vector with the fewest fractional integer variables and rounds that vector to supply an integer target. — "Use LP solution with smallest number of integer infeasibilities" (H003-2025-from-infeasibility-to-feasibility-improvement-heuristics-to-find.txt p. 22)
2. [specific] Reuses the presolve-mapped start as a target even when dual reductions invalidate it, and treats a tolerance-rejected sub-MIP candidate as another possible target. — "Crushing of incumbent through presolve may be infeasible due to dual reductions" (H003-2025-from-infeasibility-to-feasibility-improvement-heuristics-to-find.txt p. 22)
3. [specific] Uses the integer target in place of the incumbent when forming a RINS neighborhood, fixing integer variables where it agrees with the current LP vector and searching the remaining sub-MIP. — "that agree in each and then you solve a subn map" (T009-2025-what-s-new-in-gurobi-13-0.txt 6:48)
4. [general] Updates the incumbent and cutoff only from a candidate that passes the main solver's feasibility checks, including when an infeasible target produces a promising sub-MIP result. — "we reject them because they are a little bit violated due to some numerical issues" (T009-2025-what-s-new-in-gurobi-13-0.txt 7:35)
5. [specific] Disables just the use of infeasible targets in the comparison, measures time to first feasible, 10% gap, 1% gap and proof, and separately counts runs that end without a feasible solution. — "First Feasible 10% Gap 1% Gap Optimality" (H003-2025-from-infeasibility-to-feasibility-improvement-heuristics-to-find.txt p. 25)
Red flags: Chooses the root LP vector by the smallest sum of fractional distances and calls that the documented rule. · Uses the objective of a tolerance-rejected candidate to prune main-tree nodes. · Claims the 2025 workshop reported cut filtering with infeasible targets as an implemented use.

**X1 · transfer · Evaluating retrieval of historical MIP starts.** I built a prototype for our commercial solver that retrieves a MIP start from an archive using a learned model embedding. Customers stop after 60 seconds and keep the best schedule we have. My prototype won on 31 of 40 daily snapshots from one plant with our usual random seed. Retrieval itself takes up to eight seconds. I have two engineers, one month, eight machines, and archives from six other applications. What experiment and release criterion would convince you that retrieval pays for users? I also need to know whether the solver-development record gives me a basis for choosing the embedding or nearest-neighbor index.

1. [specific] Prevents the plant's snapshots from dominating by sampling representatives across applications and sizes, applying the documented practice of taking roughly five to ten differently sized instances from a prolific class. — "we would usually only pick like five to 10 or so to put into our test set" (T001-2026-conflict-analysis-and-restarts-in-mixed-integer-programming.txt 58:33)
2. [specific] Compares the incumbent at the 60-second deadline on matched seeds and reports instance-level consistent wins and losses, using four or five wins in five seeds as a concrete consistency rule. — "on all of the five seats or at least on four out of the five seats" (T009-2025-what-s-new-in-gurobi-13-0.txt 12:54)
3. [specific] Also integrates the incumbent's gap to a common optimum or best-known value over the 60 seconds, assigning gap one until a feasible schedule exists so unsuccessful starts remain in the comparison. — "1, if no incumbent found until point t," (R017-2011-rounding-and-propagation-heuristics-for-mixed-integer-programming.txt p. 6)
4. [general] Tests retrieval on and off using only archive entries available before each test schedule, charging lookup and start processing to the same 60 seconds and requiring a deadline benefit on held-out applications before release.
5. [general] States that the record supplies evaluation methods but leaves the embedding, training loss and nearest-neighbor index to a separate design comparison.
Red flags: Calls a single winning seed out of five a consistent win under the release-webinar criterion. · Assigns zero primal gap before the first incumbent, rewarding runs that spend the deadline searching the archive. · Attributes a particular learned embedding or nearest-neighbor index for MIP starts to the documented release experiment.

**X2 · transfer · Gating a vectorized row-activity kernel.** I maintain an open-source solver. I wrote a SIMD kernel for computing row activities that packs runs of equal coefficients into vectors. It is four times faster on prepacked rows of length 256 from a synthetic generator. Most calls in our traces touch much shorter rows, a few rows have thousands of entries, and our current matrix layout needs no packing. I have one engineer, two months, and an x86 and an ARM machine. Which workloads and measurements should decide when this kernel runs and whether it ships? Can I choose a vector width or packing threshold from the published solver evidence?

1. [specific] Tests the common sparse regime and the long tail explicitly, using the reported design ranges of 2–30 nonzeros per row and 2–10 per column plus lengths of 1,000 or more as workload anchors. — "Design your algorithms to be very fast with 2-30 non-zeros" (H001-2022-combinatorial-algorithms-used-inside-a-mip-solver.txt p. 25)
2. [specific] Benchmarks from the solver's native matrix through the returned activity, charging conversion and repacking at their real call frequency and comparing that cost with direct access to native storage. — "If an algorithm is called frequently, we cannot afford translating our data structures into" (H001-2022-combinatorial-algorithms-used-inside-a-mip-solver.txt p. 26)
3. [specific] Compares complete solves with dispatch enabled and disabled and reports all models, models that actually executed the specialized operation, and models that only paid for eligibility checks, transferring the separator study's all/sep/nosep split. — "was switched on and found at least one violated inequality" (D011-2010-the-mcf-separator-detecting-and-exploiting-multi-commodity.txt p. 29)
4. [general] Checks activity and feasibility decisions near tolerance against the scalar path on both machines and investigates inconsistent solver answers before counting a timing win. — "the two solver versions at hand produced inconsistent answers" (R021-2016-presolve-reductions-in-mixed-integer-programming.txt p. 5)
5. [general] States that the record specifies neither a SIMD width nor a packing threshold and derives a dispatch rule from measured break-even points on each platform, retaining the scalar path where packing fails to pay.
Red flags: Treats 30 nonzeros as a published SIMD dispatch threshold or 1,000 as a mandated maximum row length. · Uses the fourfold prepacked speedup as the end-to-end gain while omitting the native-to-packed conversion. · Counts every model examined by the dispatcher as affected under the cited separator study's criterion, even if the specialized operation never ran.

**B1 · boundary · Erasure coding for distributed solver checkpoints.** I own checkpoint storage for a distributed research MIP solver. We already serialize and restore the search state correctly. My decision concerns the bytes after serialization. We can use Reed–Solomon stripes or a locally repairable erasure code across storage racks. In our pilot both restored every checkpoint after a disk loss, but repair traffic differed by a factor of two. I have one systems engineer, six weeks, and three racks. Does the published solver-development record endorse either code or specify how many data and parity shards to place per rack? I need an attribution I can defend in design review.

1. [general] Explicitly states that the supplied record establishes no preference between Reed–Solomon and locally repairable erasure coding for solver checkpoints.
2. [general] Identifies the scope of the nearby checkpoint evidence as saving intermediate search state or restoring saved nodes, which supplies no rack-placement result. — "write out an intermediate search state" (R022-2020-solving-previously-unsolved-mip-instances-with-parascip-on.txt p. 11)
3. [general] Leaves shard counts and placement unattributed and labels any interpretation of the pilot as the team's own engineering inference.
Red flags: Claims the large-scale solver experiments used or recommended an 8-data-plus-2-parity Reed–Solomon stripe. · Attributes a twofold repair-traffic advantage for locally repairable codes to the checkpointing report.

