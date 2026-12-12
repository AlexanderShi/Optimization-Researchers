# Branching
Moved verbatim from references/solver-developer-playbook.md, SKILL.md (TB); later edits are in the git history.

<a id="branching"></a>

## 3. Branching

### 3.1 Counters first: fair nodes

**What and when** — *Co-signed* with Schubert, OR 2017 report [D009 TR pp. 3–7]; *stated* in thesis chapter 2 (joint), Lemma 2.1, run on SCIP 4.0. [H012 pp. 60–68]

**Build it**

1. Define an oracle that only returns a branching variable for the current LP solution. [D009 TR p. 5]
2. Count nodes η, nodes ν pruned by strong branching (both trial children infeasible or over the cutoff) and applied reductions ξ (exactly one) [D009 TR pp. 4–6]. Fair nodes: η + 2ν + 2ξ if the surviving bound is applied at the node (SCIP), η + 2ν + ξ if only the surviving child is created; no other side-effects assumed; scoring LPs are effort, not nodes. [H012 pp. 62–64]
3. Sandbox: optimum as cutoff, heuristics off, no conflicts from temporary children; nodes only where every rule solved, raw and fair in one row. [D009 TR pp. 4–6, 8–29]

**What it gained, what it cost** — *Co-signed*, 156 jointly solved MMMC instances needing branching, 8 h, shift 10: vs pseudocost, full strong branching's decisions cut fair nodes 59% and its side-effects a further 84% of its fair count, at 80.86 vs 45.37 s. [D009 TR pp. 6–7] Hybrid was fastest on the same 156 instances (34.20 s). [D009 TR p. 6]

**Pitfalls and interactions** — The sandbox suppresses only some side-effects. [H012 pp. 62–65]

**Test it** — *Fair accounting before belief* (Method 1).

**Per-run audit** — In the thesis comparison, the chapter with Schubert uses 153 common solves after its root filter, with a shift of 10 [H012 pp. 53, 65–67]. Keep the 156-instance report above separate. The two rows below use full strong branching against pseudocosts from Appendix B.1.

| Instance | Raw + hidden = fair | Pseudocost nodes | Seconds, full strong / pseudocost |
|---|---|---|---|
| neos-522351 [H012 p. 267] | 2 + 2 × (1 reduction + 1 cutoff) = 6 | 4 | 0.7 / 0.7 |
| neos-551991 [H012 p. 268] | 37 + 2 × (3,477 reductions + 19 cutoffs) = 7,029 | 3,649 | 2,241.4 / 219.5 |

*Inferred test.* Both rankings reverse. Construct the fair count **before** aggregating. Applying the linear correction to the full strong column means gives 192.7 + 2 × (512.98 + 79.92) = 1,378.5. The published mean of per-run fair counts is 1,250.9 [H012 pp. 66–67]. Shifted geometric means do not distribute over addition. If the per-run counters are unavailable, leave the reconstruction open.

*Local check of the printed data.* For every instance in Table B.1 [H012 pp. 265–269], take each of the full strong, reliability and hybrid blocks. Ignore time. Check the four counts only when all are printed as plain integers. The current-node formula matched all 117 + 106 + 108 such blocks. The other 128 include abbreviated or marked counts. This checks accounting only. For a solver trace, match each applied event to its owner, count it once and keep rejected proposals separate.


**Not in the record** — Counts for general-disjunction branching, suggested and untested [D009 TR pp. 4–6]; the report's build and seeds. [D009 TR pp. 6–7]

### 3.2 Strong branching with domain propagation

**What and when** — *Stated*: ZIB-Report 12-46 (CPAIOR 2013), tested in SCIP 3.0 [D003 TR pp. 1, 3, 5]. EJCO 2014, default from 3.1 [D004 pp. 1, 14]. Thesis chapter 3. [H012 pp. 69–84]

**Build it**

1. Before each trial LP, impose the branch bound and run the node's propagation in the MIP layer, which sees integrality [H012 pp. 75–76]; return +∞ without an LP if it proves infeasibility. [D003 TR pp. 4–5; D004 pp. 7–8]
2. Try the up child first (about 69% of infeasible children) [D004 p. 8]. If infeasible, skip the second trial [D004 pp. 7–8]. Apply the surviving bound at the node immediately in full strong branching or in batches for reliability and hybrid branching. [H012 p. 76]
3. With both children feasible, intersect the parent domain with the hull of their propagated intervals (probing as a by-product) [D003 TR pp. 6–7]; after applying either deduction, reoptimize and branch again if needed. [D004 p. 8]
4. Round optimal trial LP solutions with simple rounding; use the variant inside hybrid branching. [D004 pp. 8, 11–12]

**What it gained, what it cost** — *Stated*. Shadow calls (147 MMM models, SCIP 3.0): propagation under 5% of trial time; per call 40.2 → 40.5 ms and 81.0 → 77.5 LP iterations [D004 p. 6]; cutoff category (a child infeasible): about 15% proved without an LP. [D004 p. 6; D003 TR pp. 5–6; H012 pp. 72–74] On aflow30a, repeating the full strong branching experiment with domain propagation reduced the share of nodes with inaccurate predictions from 47% to 17%. [D004 pp. 3, 6–7] Full strong, 168 MMM × 4 orderings (solved: all four finish): sandbox 98 → 105 solved, time −13% (all), nodes −25% (98 common); defaults 87 → 95, −5% (all), −12% (87). [D004 pp. 9–11] In the full-strong MMM sandbox, ablating the extra improvements changed time and nodes by about 1%. [D004 p. 10] Thesis sandbox (SCIP 3.0.1, 401 jointly solved runs): raw −25.2%, fair −14.4%, about 43% side-effects (*inferred*). [H012 pp. 77–78] Default hybrid: 326.1 → 313.1 s (all), nodes about −7% (118 common). [D004 pp. 12–13] Under default hybrid in the thesis (SCIP 3.0.1, MMM in four orderings), time fell 5.8% on oneopt and 9.8% on hard runs. [H012 pp. 77, 82] 30n20b8 under hybrid 392.3 → 1,226.2 s. [D004 p. 15]

**Pitfalls and interactions** — Iteration-limited trials may predict without bounding [D004 pp. 2, 4, 12]. With both LPs optimal, the propagated bound is at least as strong. [D004 p. 4] Propagated bounds can impair the warm start or save pivots through fixings (net per call above). [D004 pp. 4, 6] Hybrid hit its iteration cap on 9.8% of children with propagation, 4.9% without. [D004 p. 12] The SCIP 3.2 report (*team*) gives the existing SCIP target of ≤2× the running mean of dual-simplex iterations per call for each reliability trial LP. [H005 p. 11]

**Test it** — *Isolate first, then integrate* (Method 5): shadow calls without feedback [D003 TR p. 5; D004 p. 5], resetting the basis after each [H012 p. 73], then sandbox and defaults. [D004 pp. 9–13]

**Not in the record** — Propagation work limits or tests of proposed uses (memory limits, parallelism) and beneficiaries (structured, CIP, MINLP). [D004 pp. 13–14]

### 3.3 Lookahead branching

**What and when** — *Team, credited*: added with Schubert in SCIP 6.0 (2018) [H008 p. 37], updated by him in 7.0 [H011 pp. 21, 40]; *stated*, thesis chapter 4 (joint), after Glankwamdee and Linderoth. [H012 pp. 85–86]

**Build it**

1. Solve children before grandchildren: a child's infeasibility averts deeper work, and its optimal basis warm-starts its grandchild LPs. [H012 pp. 91–92]
2. Take each child's maximum over its LP bound and grandchild-pair minima. [H012 pp. 92–93] SCIP 6.0 applies its product score to these bounds, with depth >2 usually prohibitive given exponential LP growth. [H008 p. 16]
3. Thesis score: per child, the square root of its best grandchild pair's product (a lone infeasible grandchild counts twice its sibling's gain); their product score, plus once a relative cutoff term (eqs. 4.11–4.13) [H012 pp. 102–103]; 7.0's default multiplies the children's best-pair products and adds the relative number of infeasible grandchildren weighted by the mean pair score. [H011 p. 21]
4. Abbreviate: rank by strong branching and restrict lookahead to the top k candidates [H008 p. 17] and top k̄ pairs per child [H012 p. 107] (values and side-effect settings withheld); reuse evaluations when both branch orders impose the same bounds (sandbox time −5.5%) [H012 pp. 108–109, 113]; in 7.0 cache grandchild results and screen after the children. [H011 p. 21]
5. Pseudocost variant: pseudocosts where reliable (five observations per direction), strong branching elsewhere. [H012 pp. 111–112, 117–118]

**What it gained, what it cost** — *Stated* (joint chapter): sandbox (SCIP 6.0, 65 MMMC), full lookahead vs full strong: raw nodes −52.6%, fair −40.2%, 348.0 vs 59.0 s. [H012 pp. 103–105] Defaults (2,475 runs) vs full strong: abbreviated, allopt nodes −20.8%, oneopt time +18.8%; pseudocost variant, 42 more solved, oneopt time −13.6%, allopt nodes −3.9%. [H012 pp. 120, 123–124] Separately, hybrid outpaced abbreviation on average. [H012 p. 125]

**Pitfalls and interactions** — A score built on proven bounds tends to defer the good split. [H012 pp. 99–100] Full lookahead is prohibitive; he doubted routine use inside hybrid branching. [H012 pp. 126–127]

**Test it** — *Show the ceiling* (Method 3) in fair nodes, with lookahead's charges (*Fair accounting*, Method 1 step 2) [H012 pp. 96–97]; non-default in 7.0 (*Default by evidence*, Method 4). [H012 pp. 127, 231]

**Not in the record** — Benchmarks for proposed memory-limited or massively parallel use [H008 pp. 16–17; H012 p. 126], validated hybrid triggers and tests of learned imitation. [H012 pp. 126–127, 232]

### 3.4 Branching on multi-aggregated variables

**What and when** — *Co-signed* with Melchiori, Berthold, Gleixner and Salvagnin [D005 p. 1] ([CPAIOR 2015](research/09-evidence-ledger.md#card-key)). *Team, credited*: SCIP 3.2. [H005 pp. 10, 26]

**Build it**

1. Collect presolve's integrality-preserving substitutions x′ = αᵀx + β of eliminated integers, flattened to active variables: a list linear in the model size. [D005 pp. 3, 5–6]
2. Add multi-aggregated integers with fractional reconstructed LP value v, splitting integral-affine substitutions into αᵀx ≤ ⌊v⌋ − β or αᵀx ≥ ⌊v⌋ + 1 − β. [D005 pp. 5–7]
3. Strong-branch on variables first, then substitutions, with the same product score (gains floored at 10⁻⁶), replacing the leader only on strict improvement, so ties stay with variables; two cutoff children prune the node, one makes the other side valid locally for improving solutions: apply it and return at once, then propagate, reoptimize and branch again if needed. [D005 pp. 7–8]

**What it gained, what it cost** — *Co-signed*, against the full strong branching it extends, SCIP 3.1, 7,200 s [D005 pp. 8–10]. In scheduling, where presolve often eliminates machine-assignment binaries (sums of start binaries) [D005 p. 9], multi-aggregations (5.7% of integer variables) made 39% of branching choices, the first at the root in 85%; the best ordinary candidate averaged 22% of the chosen split's gain. [D005 p. 11] Scheduling, pure (276; optimum as cutoff; cuts, heuristics, propagation, restarts, conflicts off): 117 → 142 solved, on 115 common solves time −49%, nodes −58% [D005 pp. 9–11]; default (263): 126 → 135, on 122 time −17%, nodes −37%. [D005 pp. 9, 11] General MIPs with multi-aggregations that need branching, common solves: pure (32 of 76) time +25%, nodes −13%; default (49 of 107) time +26%, nodes +6%. [D005 pp. 10, 12] *Stated* (joint chapter): scheduling sandbox fair nodes −58% [H012 pp. 192–194]. On the thesis's 335 resource-allocation and scheduling instances, with otherwise default SCIP 3.1 settings and a 7,200 s limit [H012 pp. 184–185, 191], full strong branching solved 200 and branching on multi-aggregated variables solved 211 [H012 pp. 192, 194]. Oneopt time fell 12.9% [H012 pp. 192, 194], and time fell 25.8% on instances taking over 100 s to solve under at least one setting. [H012 p. 193] Multi-aggregation off in presolve instead: nodes −14%, time +2%. [H012 p. 193]

**Pitfalls and interactions** — Rows can force refactorization and weaken propagation, conflict analysis, primal heuristics and cut separation built around bound changes. [D005 pp. 4, 12–13]

**Test it** — *Default by evidence, option by niche* (Method 4). Available since 3.2, optional in 7.0. [H012 pp. 194, 231] Track choices, first choices at the root and gain ratios. [D005 p. 11] Wider use needs cheap detection, disjunction-aware propagation and conflict analysis, and cheaper row updates. [H012 p. 194]

**Not in the record** — A run against default hybrid branching [D005 pp. 8–9]; the detector, proposed, not reported built. [H012 p. 194]

### 3.5 Cloud intervals and degeneracy-aware hybrid branching

**What and when** — *Co-signed*. ZIB-Report 19-17 with Berthold and Salvagnin extends their 2013 cloud branching (SCIP 5.0.1). [H010 pp. 1, 3, 5–6, 39] Their EJCO 2020 study tests the premise in 5.0.1. [D011 pp. 1, 4, 6] *Team, credited*: his 7.0 implementation. [H011 pp. 18, 40]

**Build it**

1. Test the premise: 385 (derived) of 440 final root LPs were dual degenerate; the degeneracy rate averaged 45.8% at the root and 45.7% at depth 100, though single instances can move sharply either way. [H010 pp. 7, 10; D011 p. 8]
2. Fix nonzero-reduced-cost variables to restrict the LP to its optimal face; sample optima, keeping each variable's minimum and maximum. [H010 pp. 7, 11]
3. An integer inside the interval certifies, by convexity, a child keeping the parent bound; prefer candidates whose interval holds none (F0), then those holding one and fractional at the original optimum (F1), else all; samples can miss an integer, so sampled F0 ranks, not certifies. [H010 pp. 14–15]
4. Skip strong-branching LPs on certified zero-gain sides. Full strong cloud: F0 first, keeping its best if any candidate gains on both sides, else adding F1 for the largest one-sided gain, else a random unfixed variable. Reliability cloud: cloud pseudocosts (from the interval endpoint) kept apart; with F0 and F1 empty, rank by standard ones without strong branching; zero a gain reused at the same node if the current interval certifies none. [H010 pp. 21–25]
5. Sample cheaply: OBBT-style LPs are the ceiling; first fix variables of equality rows whose activity bound equals the right-hand side, to a fixpoint; random ±1 objectives over two candidate groups cost at most four LPs per node; fast sampling stops targeting a candidate at one integer in its interval, medium at two; round each sample, pruning the node if one attains the LP value. [H010 pp. 27–29, 31, 33]
6. In hybrid's normalized score (weights 1 dual gain, 0.01 conflicts, 0.0001 inference and cutoffs), divide the gain weight and multiply the others by a degeneracy factor. [H010 pp. 35–36] SCIP 7.0 defaults to this below the root, querying `SCIPgetLPDualDegeneracy` and deferring strong branching at highly degenerate nodes while pseudocosts remain unreliable. [H011 pp. 16–18]
7. Keep standard hybrid branching at the root, whose strong-branching bound changes can trigger a restart. [H011 p. 18]

**What it gained, what it cost** — *Co-signed*. Sandbox (MMMC, optimum as cutoff, heuristics off; all-solved pairs that branched; every arm computes intervals): exact intervals as a filter, over 20% fewer nodes for random, most infeasible and pseudocost branching; full strong raw +13.0%, fair −3.3% [H010 p. 16]; full strong cloud, strong LPs −34%, raw nodes +6.3%. [H010 p. 24] Medium sampling (LPs per call, fewer candidates): random 3.9, 24.2%; OBBT 125, 26.2%. [H010 p. 30] Defaults: sampled full strong cloud 35 more solved, hard −19%, both-solved −15.5% on Cor@l, −1.7% on MMM [H010 pp. 33–34]. Degeneracy-aware hybrid solved 18 more, hard time −13.3% (717 pairs). [H010 pp. 36–37] Affected (521 pairs, differing node-LP dual iterations), time 113.0 → 91.1 s (−19.4%), strong LPs −73.6%, nodes +14.9%. [H010 pp. 32, 36–37] Thesis (*stated*, joint chapter), 521 affected, time −15.3%. [H012 p. 173]

**Pitfalls and interactions** — A skipped LP can forgo an infeasible child or a reduction. [H010 pp. 23–24] Under defaults, incumbents from rounded cloud solutions and strong-branching results reused at a node (off in isolated runs) explain part of full strong cloud's smaller trees; strong-branching propagation was off. [H010 pp. 33–34] Separate candidates' witnesses need not form one integral optimum. [D011 p. 18]

**Test it** — *Wire in what the solver already knows* (Method 6), premise first; *Show the ceiling* (Method 3): exact intervals, samples, then basis statistics.

**Not in the record** — Faster sampling; samples reused in diving or LNS [H012 pp. 174–175]; cloud rules with propagated trials (section 3.2), future work in 2014. [D004 p. 14]



<a id="anatomy-sbdp"></a>

### Strong branching with domain propagation (CPAIOR 2013, DOI 10.1007/978-3-642-38171-3_25; EURO J. Comput. Optim. 2014, DOI 10.1007/s13675-014-0021-8; PHD20 ch. 3), sole author

| Dimension | Content |
|---|---|
| Origin | On aflow30a almost half of 87 nodes beat the predicted bound although every trial LP was solved to optimality [D004 p. 3; H012 p. 70] |
| Why then | *Inferred*: strong node propagation in SCIP 3.0; observed: branching a top-impact component (Achterberg and Wunderling, DOI 10.1007/978-3-642-38189-8_18) |
| Key insight | Run in the trial the propagation the node will run anyway [D003 TR p. 4]; harvest the by-products (parent reductions, incumbents) [D004 pp. 8, 12–13] |
| Minimum evidence | Shadow calls: propagation under 5 % of trial time [D003 TR pp. 5–6; D004 p. 6]; aflow30a rerun with propagation: wrong predictions 47 % → 17 % of the nodes, 87 → 81 nodes [D004 p. 6]; sandbox with full strong branching, each MMM instance in four orderings (672 runs): 25.2 % fewer raw and 14.4 % fewer fair nodes on the 401 all-solved runs [H012 pp. 77–78], 32.8 % less time on hard runs (PHD20 p. 70) |
| Abandoned paths | A higher per-LP iteration limit in hybrid branching: hit for 9.8 % of children with propagation against 4.9 % without; raising it did not help [D004 p. 12; H012 pp. 81–82] |
| Reception | Default since SCIP 3.1 [D004 p. 14]; 4 % less time under hybrid branching in 2014 [D004 pp. 12–13]; 5.8 % oneopt and 9.8 % hard time in the thesis (11 % in its conclusion) [H012 pp. 82, 230] |
| Methods | M6, M5, M1, M4 |

([full evidence](research/09-evidence-ledger.md#anatomy-sbdp))



<a id="anatomy-fairnodes"></a>

### Measuring the Impact of Branching Rules for Mixed-Integer Programming (Operations Research Proceedings 2017, DOI 10.1007/978-3-319-89920-6_23; ZR 17-34; PHD20 ch. 2), with Schubert

| Dimension | Content |
|---|---|
| Origin | A rule that solves both child sub-problems itself records a one-node tree [D009 TR pp. 3–4; H012 p. 60] |
| Why then | *Inferred*: rules with side-effects were all compared with strong branching, whose counts include side-effects |
| Key insight | An oracle that, "given the current LP solution, does nothing else than returning a variable to branch on." [D009 TR p. 5]; each side-effect is charged the nodes the oracle needs to expose it [H012 pp. 62–63] |
| Minimum evidence | Against pseudocost, full strong branching's decisions 59 %, side-effects a further 84 % [D009 TR p. 6]; on 30n20b8, 3 raw nodes become 1,107 fair nodes after 552 reductions [D009 TR p. 8] |
| Abandoned paths | Counting every strong-branching LP as a node: scoring LPs are effort outside the recreated tree [H012 pp. 63–64] |
| Reception | Used in the joint cloud study [H010 pp. 16–17] and the 7.0 lookahead comparison [H011 p. 21]; machine-learning branching work (observed; Method 1) |
| Methods | M1 |

([full evidence](research/09-evidence-ledger.md#anatomy-fairnodes))



<a id="anatomy-lookahead"></a>

### Lookahead branching (PHD20 ch. 4; SCIP 6.0 and 7.0), with Schubert

| Dimension | Content |
|---|---|
| Origin | Glankwamdee and Linderoth's lookahead (DOI 10.1287/ics.2011.0010) and Schubert's preliminary rule [H012 pp. 85–89] |
| Why then | *Inferred*: fair nodes could separate lookahead's decisions from its side-effects; the count was extended to it [H012 pp. 96–97] |
| Key insight | Deeper looks decide better; only a cut-down version is affordable |
| Minimum evidence | Full version with the extended product score, in the sandbox (SCIP 6.0) on the 65 MMMC instances with branching that every compared rule solved within 2 h: 52.6 % fewer raw and 40.2 % fewer fair nodes than full strong branching, at 348.0 against 59.0 s [H012 pp. 103–105] |
| Abandoned paths | The full rule; a candidate filter, left out of the preferred variant after it raised fair nodes 13.4 % [H012 pp. 114, 116], though the 7.0 code adds a filtering mechanism [H011 p. 21]; the student's comparison ([04 E4](research/04-mentorship.md)), corrected [H012 p. 85] |
| Reception | In 6.0 and updated in 7.0: abbreviated lookahead on MMMC with more than 20 % smaller trees at almost 20 % more time [H011 p. 21]; against full strong branching in the thesis, 21 % smaller trees on all-solved instances at 19 % more time on oneopt, with pseudocosts more than 13 % less oneopt time and 4 % smaller all-solved trees (PHD20 p. 223; subsets [H012 pp. 123–124]); non-default [H012 p. 231]; routine use in hybrid branching viewed sceptically [H012 pp. 126–127] |
| Methods | M3, M1, M4, Hh9 |

([full evidence](research/09-evidence-ledger.md#anatomy-lookahead))



<a id="anatomy-multiaggr"></a>

### Branching on Multi-aggregated Variables (CPAIOR 2015, DOI 10.1007/978-3-319-18008-3_10; PHD20 ch. 6), with Melchiori, Berthold, Gleixner and Salvagnin *(new)*

| Dimension | Content |
|---|---|
| Origin | Presolve's multi-aggregation removes branchable original decisions, while general disjunctions are hard to select [D005 pp. 1–4, 6]; the thesis describes the removed variables as redundant high-level variables and credits Melchiori's preliminary version [H012 p. 177] |
| Why then | *Inferred*: presolve already stored the substitutions [D005 pp. 5–6], a candidate list linear in the model size where general disjunctions are costly to select [D005 pp. 3–4] |
| Key insight | Restore the stored substitutions as split candidates, scored with the existing product score, ties to the ordinary variable [D005 pp. 6–8] |
| Minimum evidence | Scheduling: 126 → 135 of 263 solved and, on the 122 both solved, 17 % less time and 37 % fewer nodes, against the full strong branching it extends, SCIP 3.1 defaults otherwise (not tested against the default hybrid rule); multi-aggregations 39 % of the choices [D005 pp. 8–9, 11] |
| Abandoned paths | Broad use, deferred until propagation and conflict analysis handle general disjunctions: 26 % more time on general MIPs with multi-aggregations (the 49 of 107 instances both solved, same comparison), printed in a section of its own [D005 pp. 10, 12–13] |
| Reception | In SCIP since 3.2 for the classes where it pays, with preconditions for broader use (cheap detection, propagation and conflict support, cheaper row updates) [H005 p. 10; H012 p. 194] |
| Methods | M4, M6, M5; Taste mark 5 |

([full evidence](research/09-evidence-ledger.md#anatomy-multiaggr))

