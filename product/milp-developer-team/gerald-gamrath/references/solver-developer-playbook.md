# Gerald Gamrath · Solver developer playbook

> 2026-12-06, deep-reading tier. Build branching rules, presolve, start heuristics and branch-and-price in a MIP solver from 22 cited works (two theses, 12 papers, eight ZIB-Reports) ([card key](research/09-evidence-ledger.md#card-key)). `[D004 p. 8]` names card D004 and file page 8. `TR` marks report versions (D002, D010, H009 omit it).
>
> *Stated* marks sole-authored work [H001 p. 1; D003 TR p. 3; D004 p. 1; H012 p. 1]. Thesis chapters 2 and 4–7 credit joint work [H012 pp. 53, 85, 129–130, 177, 195]. Other voices are *co-signed*, *team* (release, tutorial or library report, *credited* where it names him), and *inferred* (this playbook's). [SKILL.md](../SKILL.md) methods decide defaults. This playbook describes implementations and results.

## How to use this playbook

- Find a component (sections 1–6, solve order) or a [symptom](#symptoms); **Test it** names the SKILL.md method to run before a default changes (*inferred*).
- Read **Not in the record** first; *withheld* marks sealed card material; limits: section 10.
- Set-level times and nodes are shifted geometric means (source's shifts); release-report figures as reported.

## 1. Presolve

### 1.1 Effort tiers

**What and when** — *Team, credited*: SCIP 3.2 tiers (2015–16) [H005 pp. 2, 6, 26]. FINAL in 4.0 (2017). [H006 pp. 3, 20, 74]

**Build it**

1. Tier presolve callbacks FAST, MEDIUM or EXHAUSTIVE; a constraint handler may join several (linear rows: activity and coefficient tightening fast, pairwise redundancy exhaustive). [H005 p. 6]
2. Start each round fast; run costlier tiers only while reductions so far would not trigger another round, testing the reduction rate against `presolving/abortfac` after the fast and medium tiers and each exhaustive callback: reaching it restarts at FAST, exhausting all tiers ends presolving. [H005 p. 6]
3. Run FINAL's terminal reductions once after earlier tiers stop. [H006 p. 20] Log printed rounds' highest tiers and total rounds per tier. [H005 pp. 6–7]

**Pitfalls and interactions** — A FINAL presolver cannot assume it reduces last: cleanup after later reductions stays in PRESOLEXIT. [H006 p. 20]

**Test it** — *Pay for effort in tiers* (Hh2); *Isolate first, then integrate* (Method 5), restarts off.

**Not in the record** — The `abortfac` value; how the rate is computed; the tiers' effect alone.

### 1.2 Singleton stuffing and dominated columns

**What and when** — *Co-signed* (MPC 2015; alphabetical byline [H009 pp. 10, 22]) for SCIP 3.0, supply-chain models first [D006 TR pp. 3–4, 16]; *team, credited*: stuffing reworked in 4.0. [H006 pp. 18–19, 74]

**Build it**

1. Run complementary-slackness fixing (after Bixby) first where possible [D006 TR pp. 6, 20]. Stuffing takes continuous singleton columns with c_j/a_rj < 0 (dual fixing covers the rest), starting the row's activity bounds with them at lower bounds. [D006 TR p. 5]
2. For a_rj > 0, c_j < 0 scan c_j/a_rj upwards: upper bound if a_rj(u_j − ℓ_j) ≤ b_r minus the maximum activity, lower bound if the minimum activity already fills the row; then add a_rj(u_j − ℓ_j) to both, fixed or not; for a_rj < 0, c_j > 0 scan downwards, activities swapped, tests reversed. [D006 TR pp. 5–6]
3. Dominance: same-type columns with c_j ≤ c_i and a_rj ≤ a_ri in every row of Ax ≤ b (a_rj = a_ri in two-sided rows, *inferred*) have an optimum with i at its lower or j at its upper bound; fix when a bound predicted from conditional activities of rows where both coefficients share a sign reaches an endpoint (Corollaries 1–2's finite tests; c_j ≤ 0 for j, c_i ≥ 0 for i on maximal-activity ones); for binaries, earlier presolve conflicts fix the dominated one to zero (conflict at one) or the dominating one to one (at zero). [D006 TR pp. 4, 6–13]
4. Search pairs from equality rows (Bixby and Wagner's parallel detection), then rows by support size, retiring processed columns; stop a row after ν fruitless comparisons, ν adapting to yield. [D006 TR pp. 14, 20]
5. Stuffing shares the dominance presolver's data structures [D006 TR p. 16]; 4.0 moved it to the linear handler (no matrix overhead) and added single-variable stuffing on covering rows (a_j, b > 0; c_j, x_j ≥ 0): if x_k, cheapest per unit of coverage, has b/a_k ≤ u_k and no up-locks, every alternative's only down-lock is this row, and an integer x_k has b/a_k ∈ ℤ or c_k ≤ (c_j/a_j)(b − ⌊b/a_k⌋a_k) for every alternative j, raise x_k's lower bound to b/a_k and fix all alternatives to zero (generalised to nonzero lower bounds and negative coefficients with nonpositive objective). [H006 pp. 18–19]

**What it gained, what it cost** — *Co-signed*, basic vs advanced presolve (all three techniques), SCIP 3.0.1.2/SoPlex 1.7.0.4, 2 h, restarts off, seeds not stated [D006 TR pp. 16, 23]: 41 supply-chain models, 15 → 17 solved, tabulated presolve 2.22 → 3.18 s, time 1,000.8 → 527.0 s, most new fixings by the third technique (withheld) [D006 TR pp. 16, 18, 24]; 168 MMM, 334.9 → 317.1 s; its 129 with equal reductions 346.4 vs 346.6 s; its 39 with more, presolve 0.42 → 0.63 s, solve 299.4 → 235.9 s. [D006 TR p. 18]

**Pitfalls and interactions** — Stuffing preserves an optimum [H009 pp. 10–11]. Dominance fixes do too [D006 TR pp. 10–13]. Fixings can cascade, as on bley_xl1. [D006 TR pp. 18, 25]

**Test it** — *A partner's models pick the problem* (Method 2): driver, affected and untouched sets [D006 TR pp. 16–18, 23–24], one-reduction-off reruns (*inferred*); a debug solution the fixings keep (*State what each deduction certifies*, Hh10).

**Not in the record** — The starting ν [D006 TR p. 14]; each reduction's own solve-time effect.

### 1.3 Implication analysis of the clique table

**What and when** — *Team, credited*: SCIP 5.0 (2017). [H007 pp. 10, 37]

**Build it**

1. Read the clique table as an implication graph on literals and complements; a size-k clique stands for k(k−1) arcs u → v̄ (members u ≠ v). [H007 p. 10]
2. Tarjan's SCCs: aggregate mutually reachable literals; a path to a literal's complement fixes it to zero; fixings depend on traversal order, so run a second pass from the last node in topological order, entering each clique at most twice to keep arcs implicit (Achterberg's observation). [H007 p. 10]

**What it gained, what it cost** — *Team*, an integration test (setups vary) [H007 p. 9]: 1.8% faster on the MIP test set, 5.7% in its [100,7200] s bracket, default in 5.0. [H007 p. 10]

**Test it** — *Wire in what the solver already knows* (Method 6); *Default by evidence* (Method 4), hard bracket first.

**Not in the record** — Traversal work limits; how many models it changed.

## 2. Node processing

### 2.1 Propagation loop and probing state

**What and when** — *Team, credited*: with Benjamin Müller, SCIP 4.0 (2017) [H006 pp. 13–14, 74]; probing extensions, 3.2. [H005 pp. 16, 26]

**Build it**

1. Schedule constraint propagation with solver-level marks (`SCIPmarkConsPropagate`/`SCIPunmarkConsPropagate`), not plugin-internal flags; buffer the marks when probing starts, restore them when it ends. [H006 p. 13]
2. Propagate before each node's first heuristic. [H006 p. 13] DURINGLPLOOP success retriggers BEFORELP, and AFTERLPLOOP reruns before BEFORELP if the LP solution changed since its last call. [H006 p. 13] On jumps, coalesce bound events through the new focus node's parent, at most one per bound and none for identical fixings, then emit every change at the new focus. [H006 p. 13]
3. In probing (3.2) allow cut separation, attach objective changes to the probing node for rollback, and propagate against the original objective, as conflict analysis can make probing deductions global. [H005 p. 16]

**What it gained, what it cost** — *Team*, MMM, five seeds, 2 h, a model solved only if all seeds finish, times averaged per model: two more solved, time −2%, nodes −5% on common solves, fastest-to-slowest seed spread 7.6% → 5.5%. [H006 p. 14]

**Pitfalls and interactions** — A pre-root heuristic could change the later search without finding a solution. [H006 pp. 12–13]

**Test it** — *Instrument, parametrize, revert, assert, revalidate* (Hh3); seed spread as an outcome (*Control variability*, Hh1).

**Not in the record** — How the gain splits among the changes; the probing extensions' effect.

## 3. Branching

### 3.1 Counters first: fair nodes

**What and when** — *Co-signed* with Schubert, OR 2017 report [D009 TR pp. 3–7]; *stated* in thesis chapter 2 (joint), Lemma 2.1, run on SCIP 4.0. [H012 pp. 60–68]

**Build it**

1. Define an oracle that only returns a branching variable for the current LP solution. [D009 TR p. 5]
2. Count nodes η, nodes ν pruned by strong branching (both trial children infeasible or over the cutoff) and applied reductions ξ (exactly one) [D009 TR pp. 4–6]. Fair nodes: η + 2ν + 2ξ if the surviving bound is applied at the node (SCIP), η + 2ν + ξ if only the surviving child is created; no other side-effects assumed; scoring LPs are effort, not nodes. [H012 pp. 62–64]
3. Sandbox: optimum as cutoff, heuristics off, no conflicts from temporary children; nodes only where every rule solved, raw and fair in one row. [D009 TR pp. 4–6, 8–29]

**What it gained, what it cost** — *Co-signed*, 156 jointly solved MMMC instances needing branching, 8 h, shift 10: vs pseudocost, full strong branching's decisions cut fair nodes 59% and its side-effects a further 84% of its fair count, at 80.86 vs 45.37 s. [D009 TR pp. 6–7]

**Pitfalls and interactions** — The sandbox suppresses only some side-effects. [H012 pp. 62–65]

**Test it** — *Fair accounting before belief* (Method 1).

**Not in the record** — Counts for general-disjunction branching, suggested and untested [D009 TR pp. 4–6]; the report's build and seeds. [D009 TR pp. 6–7]

### 3.2 Strong branching with domain propagation

**What and when** — *Stated*: ZIB-Report 12-46 (CPAIOR 2013), tested in SCIP 3.0 [D003 TR pp. 1, 3, 5]. EJCO 2014, default from 3.1 [D004 pp. 1, 14]. Thesis chapter 3. [H012 pp. 69–84]

**Build it**

1. Before each trial LP, impose the branch bound and run the node's propagation in the MIP layer, which sees integrality [H012 pp. 75–76]; return +∞ without an LP if it proves infeasibility. [D003 TR pp. 4–5; D004 pp. 7–8]
2. Try the up child first (about 69% of infeasible children) [D004 p. 8]. If infeasible, skip the second trial [D004 pp. 7–8]. Apply the surviving bound at the node immediately in full strong branching or in batches for reliability and hybrid branching. [H012 p. 76]
3. With both children feasible, intersect the parent domain with the hull of their propagated intervals (probing as a by-product) [D003 TR pp. 6–7]; after applying either deduction, reoptimize and branch again if needed. [D004 p. 8]
4. Round optimal trial LP solutions with simple rounding; use the variant inside hybrid branching. [D004 pp. 8, 11–12]

**What it gained, what it cost** — *Stated*. Shadow calls (147 MMM models, SCIP 3.0): propagation under 5% of trial time; per call 40.2 → 40.5 ms; cutoff category (a child infeasible): about 15% proved without an LP. [D004 p. 6; D003 TR pp. 5–6; H012 pp. 72–74] Full strong, 168 MMM × 4 orderings (solved: all four finish): sandbox 98 → 105 solved, time −13% (all), nodes −25% (98 common); defaults 87 → 95, −5% (all), −12% (87). [D004 pp. 9–11] Thesis sandbox (SCIP 3.0.1, 401 jointly solved runs): raw −25.2%, fair −14.4%, about 43% side-effects (*inferred*). [H012 pp. 77–78] Default hybrid: 326.1 → 313.1 s (all), nodes about −7% (118 common). [D004 pp. 12–13] 30n20b8 under hybrid 392.3 → 1,226.2 s. [D004 p. 15]

**Pitfalls and interactions** — Iteration-limited trials may predict without bounding [D004 pp. 2, 4, 12]. With both LPs optimal, the propagated bound is at least as strong. [D004 p. 4] Propagated bounds can impair the warm start or save pivots through fixings (net per call above). [D004 pp. 4, 6] Hybrid hit its iteration cap on 9.8% of children with propagation, 4.9% without. [D004 p. 12] The 3.2 *team* targets ≤2× the running mean of dual-simplex iterations per call for each reliability trial LP. [H005 p. 11]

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
3. Strong-branch on variables first, then substitutions, with the same product score (gains floored at 10⁻⁶), replacing the leader only on strict improvement; two cutoff children prune the node, one makes the other side valid locally for improving solutions: apply it and return at once, then propagate, reoptimize and branch again if needed. [D005 pp. 7–8]

**What it gained, what it cost** — *Co-signed*, against the full strong branching it extends, SCIP 3.1, 7,200 s [D005 pp. 8–10]. In scheduling, where presolve often eliminates machine-assignment binaries (sums of start binaries) [D005 p. 9], multi-aggregations (5.7% of integer variables) made 39% of branching choices, the first at the root in 85%; the best ordinary candidate averaged 22% of the chosen split's gain. [D005 p. 11] Scheduling, pure (276; optimum as cutoff; cuts, heuristics, propagation, restarts, conflicts off): 117 → 142 solved, on 115 common solves time −49%, nodes −58% [D005 pp. 9–11]; default (263): 126 → 135, on 122 time −17%, nodes −37%. [D005 pp. 9, 11] General MIPs with multi-aggregations that need branching, common solves: pure (32 of 76) time +25%, nodes −13%; default (49 of 107) time +26%, nodes +6%. [D005 pp. 10, 12] *Stated* (joint chapter): scheduling sandbox fair nodes −58% [H012 pp. 192–194]; multi-aggregation off in presolve instead: nodes −14%, time +2%. [H012 p. 193]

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

## 4. Start heuristics

### 4.1 Fix-and-propagate on cliques, variable bounds and locks

**What and when** — *Co-signed* with Berthold, Heinz and Winkler (2015 [H004 TR pp. 1, 3], [MPC 2019](research/09-evidence-ledger.md#card-key) [D010 pp. 3–4]). *Team, credited*. He revised both heuristics in 3.2 [H005 pp. 9, 26], added default Locks in 4.0 [H006 pp. 26, 74], and reworked both in 5.0 [H007 pp. 22, 37], which enabled all three by default. [D010 p. 27]

**Build it**

1. Choose pre-root fixings for propagation [D010 pp. 10–11] using presolve's clique table or variable-bound graph (one node per bound, arcs toward dependent bounds) [H004 TR pp. 4–6], or matrix locks. [D010 pp. 5–7]
2. Experiments called each plugin once at root start. [H004 TR p. 11; D010 pp. 11, 18, 21] Propagate after each fixing. [H007 p. 22; H006 p. 25]
3. Clique (5.0): choose the clique with most unfixed members, fix the cheapest to one and propagate, replacing upfront partitioning. [H007 p. 22] With a member already at one, fix another to zero and propagate. [H012 pp. 205–206] Partitioning cost up to half a second. [H004 TR p. 14]
4. Variable bounds: break cycles for topological order and fix to the represented bound or its opposite, propagating further with the latter. [H004 TR pp. 9, 11–12] SCIP 5.0 added clique arcs and objective-restricted variants. [H007 p. 22] DFS visits each implicit clique at most twice (peer arcs, then one return arc, after Achterberg and Wunderling). [D010 pp. 15–16] Skip disconnected, continuous or fixed nodes, or nodes reaching only continuous variables. [D010 pp. 16–17] Five variants run by default. [D010 p. 20]
5. Locks: 4.0 sorts binaries by total locks. [H006 p. 25] The later algorithm picks the unfixed binary with most locks in still-violable rows, fixes toward fewer locks and chooses one on 67% of ties. [D010 pp. 21–22]
6. Run clique, Locks, then variable bounds, so an earlier incumbent gives the costliest call a cutoff. [D010 p. 25]
7. *Withheld* (sealed): post-choice steps and effort limits [D010 pp. 8–10] and the variable-bound activation gate. [D010 p. 20]

**What it gained, what it cost** — *Co-signed*. 2015, SCIP 3.1.1, 495 MMMC, 3,600 s. [H004 TR p. 11] Isolated, solutions on 176/309 affected models, 5.80% of presolve-plus-root time vs 0.30% on 186 others. [H004 TR p. 13] Defaults, 305 vs 300 solved (six gained, one lost). [H004 TR p. 14] 2019 report [D010 p. 1], root-only SCIP 4.0 [D010 p. 11]. Locks found 240 solutions at about 0.5% of root time and variable bounds 172 at about 2.2%. [D010 pp. 20–21, 24] Six seeds, 2,967 pairs, all on vs off: the heuristics found a solution on 58.3%, 1,880 vs 1,863 solved, first-solution time −16.4%, primal integral −10.7%, time −2.4%; 874 hard pairs (some setting solved, one over 100 s) −21.2%, −13.8%, −8.3%. [D010 pp. 25–27] *Team*, 5.0 development test [H007 p. 9]. MIP test set (2 h), time flat, four more solved, first solution −11%, primal integral −3%. [H007 p. 22]

**Pitfalls and interactions** — Calls that find nothing still change the search: on hard pairs without a heuristic solution time fell 3.1%; a rerun without their conflict generation lost about a third of their solve-time gain (set not named). [D010 p. 27; H012 pp. 227–228] *Team*: lock updates through LP rows can miscount a general constraint with several rows, affecting fixing decisions, not correctness. [H006 p. 25]

**Test it** — *Isolate first, then integrate* (Method 5): root-only, one-node runs without shared incumbents [D010 pp. 11, 18], then seeded defaults with primal measures, a hard subset and a conflict ablation. [D010 pp. 25–27]

**Not in the record** — The follow-up mentions the 67% tie experiment without reporting results. [D010 p. 21]

## 5. Numerics and the partner project

### 5.1 Safeguards for partner scaling

**What and when** — *Co-signed* 2016 SAP–ZIB–FAU account of project-team work in SCIP 3.0.0 [H009 pp. 18, 20]; typical coefficients spanned 10⁻³ to 10⁷. [H009 p. 7]

**Build it**

1. Raise infinity from 10²⁰ to 10³⁰, with a 10¹⁵ safety threshold for special handling such as no bound tightening on rows with huge values. [H009 p. 18]
2. Check incremental minimal and maximal activities for reliability (error-prone when an update shrinks the absolute value by orders of magnitude), recomputing unreliable ones at next use; for large stock balances with right-hand side zero, offer feasibility relative to the row's largest |a_j x_j|. [H009 p. 18]

**Test it** — *Let partner models test the numerics* (Hh6): (1, 100000.05) violates 10⁵x − y = 0 by 0.05, its 10⁻⁵-scaled copy by 5·10⁻⁷, inside 10⁻⁶; the relative check accepts both. [H009 p. 18]

**Not in the record** — Each safeguard's effect [H009 pp. 19–21]; the reliability test; the relative check's exact formula.

### 5.2 The SAP supply-network project

**What and when** — *Co-signed* account of a cooperation begun in 2010 [H009 pp. 3–4]; *stated*: SAP funded his ZIB position. [H012 p. 3]

**Build it** — *Co-signed*:

1. Take the partner's small, medium and large real-scenario instances [H009 p. 4]; measure the best primal bound at each customer's limit (30–7,200 s), in quality classes and as primal gap over normalised time. [H009 pp. 19, 21, 29]
2. Proxy: the project extended the shifting-value rule of Berthold and Hendel's pre-root shift-and-propagate to shift binaries with no constraint-derived upper restriction, proxies for production start-ups, to one: it need not repair a shifting-phase row, but lets the final LP run production and cut non-delivery penalties. It can enlarge that LP and slow the heuristic; default in SCIP, general MIPs gaining too. [H009 pp. 13–14]
3. Settings: 2.1.0 cut costly low-yield probing and raised heuristic effort; later settings reduced unnecessary cutting and chose Devex, which beat steepest edge here through cheaper iterations. [H009 pp. 16, 20]

**What it gained, what it cost** — SCIP 1.2.0 to 3.1.0: better solutions earlier, as quality classes and trajectories; one huge LP still missed its deadline; code and settings changed together. [H009 pp. 19–21]

**Test it** — *A partner's models pick the problem* (Method 2).

**Not in the record** — Gain counts; per-component ablations on the partner set.

## 6. Generic branch-and-price (GCG)

### 6.1 Two solver instances and the pricing loop

**What and when** — *Stated*. TU Berlin diploma thesis (2010), GCG 0.7.0/SCIP 1.2.0.5. [H001 pp. 1, 8, 33, 41] *Co-signed* prototype (Lübbecke, [SEA 2010](research/09-evidence-ledger.md#card-key)). [D001 pp. 1, 4–6]

**Build it**

1. Keep two SCIP instances, original and extended [D001 p. 4]: the original drives the search and delegates its node relaxation to the extended one, which solves the master by column generation; each pricing problem is its own SCIP instance. [H001 pp. 33, 39]
2. A structure file assigns blocks (single-block rows to pricing; linking and convexity rows to the master; without it, branch-and-cut) [H001 pp. 34–35, 40]; linked branch records pair the trees' nodes. [H001 pp. 36–39]
3. Use the pricing interface Gamrath added to GCG, with SCIP as generic default and bounded subproblems (point columns only). [H001 pp. 54–55]
4. Infeasible master: Farkas pricing, visiting problems by descending convexity-row Farkas multiplier, rounds never capped; 0.7.0 adds one column, the first productive problem's optimum; adding all its successful columns tested better and was announced as the next release's default [H001 pp. 56–57, 62, 67–68, 116]. Feasible: reduced-cost pricing by descending convexity dual, a round ending at 100 improving columns, heuristic pricing off, rounds per node unlimited by default. [H001 pp. 49–53, 59–60, 63, 71]
5. Farkas pricing uses Farkas multipliers with zero costs [H001 pp. 49–54]. Within-round caps stop only after finding a column [H001 pp. 56, 59–60]. Exhaustive exact pricing yields the unit-convexity Vanderbeck–Wolsey Lagrangian bound over an optimal RMP and certifies infeasibility or optimality if it finds none [H001 pp. 49–54, 56, 59–60, 62, 122]. With integral objectives stop once the node's dual bound (parent's or best Lagrangian), rounded up, reaches the restricted master's LP value [H001 p. 63]. If the restricted master's LP stops at the incumbent cutoff, price at that dual before pruning: the full master may be better. [H001 p. 64]

**What it gained, what it cost** — *Stated*. Complete sets, defaults, 1 h, GCG vs SCIP solved: coloring 33 vs 12 of 39; p-median 124 vs 101 (derived), final gap 3.0% vs 2.8%; resource allocation 56 vs 5 of 70. [H001 pp. 43, 127–129] Root Farkas (5 min): the first productive problem's successful columns cut time 44%, rounds 25% [H001 pp. 66–67]; on the full tree the variant saved 5–12% on small p-median sets, 4% on coloring, flat on the rest. [H001 p. 116] Knapsack pricer (small p-median sets): 220.1 → 84.3 s, time-outs 9 → 1, nodes 461.8 → 515.1 (he suggests one solution per call slows column accumulation). [H001 p. 124] Ablations: no early stop, time +7%, nodes −9%; all accelerations off, time +124%. [H001 pp. 125–126]

**Pitfalls and interactions** — *Co-signed*: user-supplied structure, specialised codes expected to win, stabilisation and column pool missing. [D001 pp. 8, 11] *Stated*: below-root 10% block cap sped up resource allocation and slowed p-median, while dropping the column cap at 10% slowed resource allocation and sped up most small p-median sets. [H001 pp. 115–122]

**Test it** — *Generic inside a maintained framework* (Hh4). *Isolate first, then integrate* (Method 5) [H001 pp. 64–65, 115–116]. *Keep comparisons clean* (Hh5): tune on small sets, compare on complete ones. [H001 p. 41]

**Not in the record** — Automatic structure detection, open in 2010 [H001 p. 134]. GCG credits identify others for 3.2's basis-cut separator and column pool [H005 p. 26], 4.0's changes [H006 p. 74], and 6.0 detection, Benders interface and pricing [H008 p. 37].

### 6.2 Branching and cuts across the decomposition

**What and when** — *Stated*: diploma thesis, chapters 5–6 (2010). [H001 pp. 77–114]

**Build it**

1. Original-variable branching tightens bounds in pricing by default (set on node activation, restored on deactivation; incompatible columns fixed to zero locally); a master row keeps pricing intact but needs its dual in the pricing objective and proper-column enforcement off. [H001 pp. 79–81, 95]
2. Select by pseudocosts fed by a callback after a node's optimal master solve: the parent-to-node dual-bound change updates the branched variable's pseudocost; no strong branching, as master solves are costly. [H001 pp. 94–95]
3. Ryan–Foster when all blocks are identical, aggregated and binary, with set-partitioning master rows and no duplicate columns: two fractional columns in one row and a second row covering exactly one of them select rows i, j, whose pricing variables give SAME x_i^k = x_j^k and DIFFER x_i^k + x_j^k ≤ 1, created at first activation, toggled later, incompatible columns fixed locally. [H001 pp. 85–87, 96–97]
4. On node re-entry check only the columns created since the node's last deactivation. [H001 pp. 92, 97]
5. An extended-instance separator runs SCIP's basis-free SEPASOL callbacks on the mapped optimal master solution, retains both cut forms for future column coefficients and pricing duals, and lets SCIP select stored cuts by strength and numerical stability before repricing, with the adapter off for aggregated blocks [H001 pp. 108–110]. Gomory mixed-integer and strong Chvátal–Gomory cuts need the original basis [H001 p. 109; D001 pp. 7–8].

**What it gained, what it cost** — *Stated*: p-median, pseudocosts vs most-fractional 220.1 vs 439.7 s [H001 p. 98]; bin packing, aggregated Ryan–Foster 6.8 s vs 17.9 s for convexification with original-variable branching [H001 p. 101]; coloring, 65.9 s vs 56.0 s for unaggregated original-variable branching, though Ryan–Foster closed a loose-root instance the other left at the limit [H001 p. 102]; root bounds at least as tight as SCIP's with the same separators, mean gaps better than SCIP's with all, p-median reversals aside. [H001 p. 112]

**Pitfalls and interactions** — Ryan–Foster rows enter the pricing problem: a stable-set pricer absorbs them (an edge for DIFFER, merged nodes for SAME); a knapsack pricer merges items for SAME but may need up to 2^n solves for n active DIFFER decisions; most experiments used the generic MIP pricer. [H001 pp. 55, 87–88]

**Test it** — *State what each deduction certifies* (Hh10); *Instrument, parametrize, revert, assert, revalidate* (Hh3) for re-entry.

**Not in the record** — Strong branching of his in GCG; the later hierarchy is Gaul's. [H013 pp. 72–73, 83]

<a id="symptoms"></a>

## 7. Symptom → first move

| Symptom (in a developer's words) | Likely component | First measurement | His documented move | Evidence |
|---|---|---|---|---|
| Children beat the predicted bound | Strong-branching trials | Predicted vs realised bound | Propagate in the trial | [D004 pp. 3, 6] |
| A rule cuts nodes, not time | Branching trials | ν, ξ; fair nodes, all-solved | Fair beside raw nodes | [D009 TR pp. 4–7] [H012 pp. 62–63] |
| Full lookahead shrinks trees at high cost | Second-level evaluations | Sandbox time, fair nodes [H012 pp. 103–114] | Shortlist, reuse, pseudocosts, 7.0 option [H012 pp. 107–114, 127]. Grandchild cache | [H011 p. 21] |
| Scores depend on which LP optimum came back | Dual degeneracy | Degenerate final root LPs; rate by depth | Skip zero-gain LPs; reweight hybrid | [H010 pp. 3–7, 23–24, 35–36] |
| Costly low-yield presolve | Presolve scheduling | Time and reductions per presolver [D006 TR pp. 23–24] | Tiers [H005 p. 6]. Less SAP probing | [H009 p. 20] |
| No incumbent before the root LP, or a heuristic that finds nothing still speeds the solve | Start heuristics; their conflicts | Time to first solution, primal integral; time where it found nothing | Clique, Locks, variable-bound fixing; a rerun without its conflicts | [D010 pp. 25–27] |
| A balance row's feasibility changes with row scaling | Feasibility tolerance | One solution before and after scaling | Row-relative check | [H009 p. 18] |
| Branch-and-price time sits in pricing | Pricing solver | Pricing share of time | Specialised pricer behind the interface | [H001 pp. 117, 124] |
| Restricted master infeasible over many Farkas rounds | Farkas pricing | Rounds to feasibility | Order by Farkas multiplier; first productive problem's columns | [H001 pp. 56–57, 66–68] |
| Pricing settings tuned at the root misrank in the tree | Column generation | Columns per round, root vs later | Separate root controls; retest on the tree | [H001 pp. 115–122] |

## 8. How the performance work is organised

- *Stated* (joint chapter): MMM (168), MMMC (496); instance–seed pairs as runs; nodes only on jointly solved runs; oneopt (solved by some variant), hard (oneopt, ≥ 100 s for one) [H012 pp. 54–58]; the immediate task first, then defaults. [H012 p. 230]
- *Team*: Release comparisons exclude inconsistent pairs and bracket slower runs when either solved [H007 pp. 6–8; H008 p. 12; H011 pp. 4–6]. SCIP 5.0 floored times at 0.5 s [H007 p. 7]. Tables measure whole releases. [H011 pp. 5–6]
- *Team*: 4.0 reported the original encoding apart from permutations [H006 pp. 70–71]; `misc/permutationseed` (3.2, credited) [H005 pp. 17, 26]; debug builds with a known optimum, settings-based regression tests. [H002 pp. 18–19, 22]
- *Team*: MIPLIB 2010, his first PhD project [H012 p. 3]: 100 permutations of 67 models, max/min time ratios up to 915 [D002 p. 14]; returned solutions checked outside the solver [D002 p. 10]; MIPLIB 2017's Table 1: 76 new instances from his submissions after cleanup. [D012 p. 8]
- *Co-signed*: faster or slower at a 10% threshold [D005 p. 10]; the cards give no numeric pass mark for a default.

## 9. What did not work

- *Stated*: a higher trial-LP iteration cap in hybrid branching (entry 3.2). [D004 p. 12]
- *Co-signed*: multi-aggregated branching on general MIPs (3.4) [D005 p. 12]; *stated* (joint chapter): allopt +5.6% with five orderings. [H012 pp. 188–189]
- *Stated* (joint chapter): full lookahead (3.3), near-tie triggers, and a candidate filter (+13.4% fair nodes versus reuse alone). [H012 pp. 104, 109–111, 114]
- *Team, credited*: variable-bound cycle detection (4.0; [catalog PD6](technique-catalog.md)): only redundant bounds on standard sets, clique arcs too costly; shipped off (`propagating/vbounds/detectcycles`). [H006 pp. 7–9, 74]
- *Co-signed*: cloud sampling inside hybrid branching; fuller domain tightening before sampling. [H010 pp. 29, 34–35]
- *Co-signed*: the conservative, objective-free variable-bound strategy. [D010 p. 20]
- *Stated*: GCG's reused separators, no cuts on four classes [H001 pp. 110–111]; at the root, all columns of all problems (time +602%), unsorted one-column Farkas pricing, one best reduced-cost column, one productive problem per round on p-median and resource allocation. [H001 pp. 67–68, 71–74]

## 10. Limits of this playbook

- **Not in the record** means not on the cards behind the [card key](research/09-evidence-ledger.md#card-key) (his 2023–24 COPT presolve talks are uncarded abstracts); entries are SCIP and GCG code of 2010–2020, not current defaults.
- Read in part: both theses, D003, D006, D009, H013; nine papers only as reports, preprints or manuscripts (card key).
- SCIP 3.2 and 7.0 name Gamrath's contributions by component. [H005 p. 26; H011 pp. 39–40]
- Left out: 4.0's enforcement of non-LP relaxations (with Gally and Müller; [catalog DM16](technique-catalog.md)) [H006 pp. 14–15, 74] and the 3.2 bound heuristic (integers at lower or upper bounds, then an LP) [H005 pp. 8, 26], unmeasured. SoPlex 4.0's two-variable-equality presolver (with Miltenberger) helps standalone solves because SCIP already implements the reduction [H008 pp. 21, 37]. Reoptimization (mainly Witzig's) and SCIP-Jack (mainly Rehfeldt's) [H005 p. 26].
- Credits to others: 4.0 conflict experiments and parallelization [H006 p. 74], 6.0 separation and symmetry [H008 p. 37], 7.0 clairvoyant restarts [H011 p. 40], 8.0 cut selection and UG [H013 pp. 82–83]. Gamrath's integrations: probing cuts (2.1) [H005 pp. 16, 26] and GCG's separator adapter (6.2) [H001 pp. 109–110]. SKILL.md's hand-offs apply.
- Four items of his record are sealed; none of their points appear here, nor designs resting only on them (*withheld* marks where an entry stops).
