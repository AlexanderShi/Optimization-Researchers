# Gerald Gamrath · Solver developer playbook

> 2026-12-06, after the deep-reading tier: building branching rules, presolve, start heuristics and branch-and-price in a MIP solver. It cites 22 cards (two theses, 12 papers, eight ZIB-Reports, six of them release reports); no talk, patent, deck or COPT work is carded. `[D004 p. 8]` is card D004, file page 8; `TR` marks a ZIB-Report read for a published paper (D002, D010, H009 cite report pages without it); the [card key](research/09-evidence-ledger.md#card-key) resolves ids.
>
> Voices: *stated* (sole-authored H001, D003, D004, H012; thesis chapters 2 and 4–7 joint), *co-signed*, *team* (release, tutorial or library report; *credited* where it names him), *inferred* (this playbook's). [SKILL.md](../SKILL.md) methods decide defaults; this playbook says what was built and what it did.

## How to use this playbook

- Find a component (sections 1–6, solve order) or a [symptom](#symptoms); **Test it** names the SKILL.md method to run before a default changes (*inferred*).
- Read **Not in the record** first; *withheld* marks sealed card material; limits: section 10.
- Set-level times and nodes are shifted geometric means (source's shifts); release-report figures as reported.

## 1. Presolve

### 1.1 Effort tiers

**What and when** — *Team, credited*: presolving levels, SCIP 3.2 (2015–16) [H005 pp. 6, 26]; FINAL level, SCIP 4.0 (2017). [H006 pp. 20, 74]

**Build it**

1. Tier each presolve callback FAST, MEDIUM or EXHAUSTIVE; a constraint handler may join several (linear rows: activity and coefficient tightening fast, pairwise redundancy exhaustive). [H005 p. 6]
2. Start each round fast; run costlier tiers only while reductions so far would not trigger another round, testing the reduction rate against `presolving/abortfac` after the fast tier, the medium tier and each exhaustive callback: reaching it restarts at FAST, exhausting all tiers ends presolving. [H005 p. 6]
3. FINAL runs once, for terminal reductions, after the others stop; log each round's highest level and the rounds per level. [H006 p. 20; H005 pp. 6–7]

**Pitfalls and interactions** — A FINAL presolver cannot assume it reduces last: cleanup after later reductions stays in PRESOLEXIT. [H006 p. 20]

**Test it** — *Pay for effort in tiers* (Hh2); *Isolate first, then integrate* (Method 5), restarts off.

**Not in the record** — The `abortfac` value; how the rate is computed; the tiers' effect alone.

### 1.2 Singleton stuffing and dominated columns

**What and when** — *Co-signed* (MPC 2015; alphabetical byline [H009 pp. 10, 22]) for SCIP 3.0, supply-chain models first [D006 TR pp. 3–4, 16]; *team, credited*: stuffing reworked in 4.0. [H006 pp. 18–19, 74]

**Build it**

1. Run complementary-slackness fixing (after Bixby) first where possible [D006 TR pp. 6, 20]. Stuffing takes continuous singleton columns with c_j/a_rj < 0 (dual fixing covers the rest), starting the row's activity bounds with them at lower bounds. [D006 TR p. 5]
2. For a_rj > 0, c_j < 0 scan c_j/a_rj upwards: upper bound if the consumption fits under the maximum activity, lower bound if the minimum activity already fills the row; update both; mirror for opposite signs. [D006 TR pp. 5–6]
3. Dominance: same-type columns with c_j ≤ c_i and a_rj ≤ a_ri in every row have an optimum with i at its lower or j at its upper bound; fix when a bound predicted from conditional row activities reaches an endpoint (infinite activity totals kept out of finite tests; objective signs checked); for binaries, earlier presolve conflicts fix the dominated one to zero (conflict at one) or the dominating one to one (at zero). [D006 TR pp. 6–13]
4. Search pairs from equality rows (Bixby and Wagner's parallel detection), then rows by support size, retiring processed columns; stop a row after ν fruitless comparisons, ν adapting to the yield. [D006 TR pp. 14, 20]
5. Stuffing shares the dominance presolver's data structures [D006 TR p. 16]; 4.0 moved it to the linear handler (no matrix overhead), allowed nonzero lower bounds and negative coefficients with nonpositive objective, and added single-variable stuffing on covering rows: raise an up-lock-free variable, cheapest per unit of coverage, to cover the row, fixing to zero alternatives whose only down-lock is this row (an integer x_k needs b/a_k ∈ ℤ or c_k ≤ (c_j/a_j)(b − ⌊b/a_k⌋a_k) for every alternative j). [H006 pp. 18–19]

**What it gained, what it cost** — *Co-signed*, basic vs advanced presolve (the three techniques together), SCIP 3.0.1, 2 h, restarts off, seeds not stated [D006 TR pp. 16, 23]: 41 supply-chain models, 15 → 17 solved, presolve 2.22 s (prose 2.12) → 3.18 s, time 1,000.8 → 527.0 s, the third technique (withheld) making most new fixings, dominance fixing 3.53% and stuffing 0.86% of the variables [D006 TR pp. 16, 18, 24]; 168 MMM, 124 → 125 solved, 334.9 → 317.1 s; its 129 with equal reductions 346.4 vs 346.6 s; its 39 with more, presolve 0.42 → 0.63 s, solve 299.4 → 235.9 s. [D006 TR p. 18]

**Pitfalls and interactions** — Both keep at least one optimum, not every feasible point [D006 TR pp. 10–13; H009 pp. 10–11]; fixings can cascade: on bley_xl1, 76 dominance fixings led to over 4,200 more variables and 135,000 more constraints removed. [D006 TR pp. 18, 25]

**Test it** — *A partner's models pick the problem* (Method 2): driver, affected and untouched sets, one-reduction-off reruns [D006 TR pp. 16–18, 23–24]; a debug solution the fixings keep (*State what each deduction certifies*, Hh10).

**Not in the record** — The starting ν [D006 TR p. 14]; each reduction's own solve-time effect.

### 1.3 Implication analysis of the clique table

**What and when** — *Team, credited*: SCIP 5.0 (2017). [H007 pp. 10, 37]

**Build it**

1. Read the clique table, already used by separation and propagation, as an implication graph on literals and complements; a size-k clique stands for k(k−1) arcs. [H007 p. 10]
2. Tarjan's SCCs: aggregate mutually reachable literals; a path to a literal's complement fixes it to zero; fixings depend on traversal order, so run a second pass from the last node of the contracted graph's topological order, entering each clique at most twice to keep arcs implicit (Achterberg's observation) [H007 p. 10]; 4.1 step 4 shows such a traversal (*inferred* from [D010 pp. 15–16]).

**What it gained, what it cost** — *Team*: 1.8% faster on the MIP test set, 5.7% in its [100,7200] s bracket, default in 5.0 [H007 p. 10]; integration tests may use interim builds, other sets or fewer seeds. [H007 p. 9]

**Test it** — *Wire in what the solver already knows* (Method 6); *Default by evidence* (Method 4), hard bracket first.

**Not in the record** — Traversal work limits; how many models it changed.

## 2. Node processing

### 2.1 Propagation loop and probing state

**What and when** — *Team, credited*: with Benjamin Müller, SCIP 4.0 (2017) [H006 pp. 13–14, 74]; probing extensions, 3.2. [H005 pp. 16, 26]

**Build it**

1. Buffer the constraints marked for propagation when probing starts; restore them when it ends. [H006 p. 13]
2. Propagate at each node before the first heuristic. Of SCIP's propagation timings, a successful DURINGLPLOOP call retriggers BEFORELP; AFTERLPLOOP reruns before BEFORELP if the LP solution changed since its last call. On a jump, coalesce bound events along the path to the new focus node's parent, one per bound; changes at the new focus all generate events. [H006 p. 13]
3. In probing (3.2) allow cut separation, attach objective changes to the probing node for rollback, and propagate against the original objective, as conflict analysis can make probing deductions global. [H005 p. 16]

**What it gained, what it cost** — *Team*, MMM, five seeds, 2 h, a model solved only if every seed finishes, times averaged per model: two more solved, time −2%, nodes −5% on common solves, fastest-to-slowest seed spread 7.6% → 5.5%. [H006 p. 14]

**Pitfalls and interactions** — A pre-root heuristic could change the later search without finding a solution. [H006 pp. 12–13]

**Test it** — *Instrument, parametrize, revert, assert, revalidate* (Hh3): pending marks after a failed call vs none (*inferred*); seed spread as an outcome (*Control variability*, Hh1).

**Not in the record** — How the gain divides between the changes; a measurement of the probing extensions.

## 3. Branching

### 3.1 Counters first: fair nodes

**What and when** — *Co-signed* with Schubert, OR 2017 report [D009 TR pp. 3–7]; *stated* in thesis chapter 2 (joint), Lemma 2.1, run on SCIP 4.0. [H012 pp. 60–68]

**Build it**

1. Define an oracle that, "given the current LP solution, does nothing else than returning a variable to branch on." [D009 TR p. 5]
2. Count nodes η, strong-branching cutoffs ν (both trial children infeasible or over the cutoff) and reductions ξ (exactly one) [D009 TR pp. 4–6]. Fair nodes: η + 2ν + 2ξ if the surviving bound is applied at the node (SCIP), η + 2ν + ξ if only the surviving child is created; no other side-effects assumed; scoring LPs are effort, not nodes. [H012 pp. 62–64]
3. Sandbox: optimum as cutoff, heuristics off, no conflicts from temporary children; nodes only where every rule solved, raw and fair in one row. [D009 TR pp. 4–6, 8–29]

**What it gained, what it cost** — *Co-signed*, 156 MMMC instances, 8 h, shift 10: vs pseudocost, full strong branching's decisions cut fair nodes 59% and its side-effects a further 84% of its fair count, at 80.86 vs 45.37 s; reliability had almost 5× full strong's raw nodes but about 34% more fair nodes; hybrid was fastest (34.20 s). [D009 TR pp. 6–7]

**Pitfalls and interactions** — The sandbox suppresses only some side-effects [H012 pp. 62–65]; time-outs fall outside the comparison. [D009 TR pp. 4, 6]

**Test it** — *Fair accounting before belief* (Method 1).

**Not in the record** — Counts for general-disjunction branching, suggested and untested [D009 TR pp. 4–6]; the report's build and seeds. [D009 TR pp. 6–7]

### 3.2 Strong branching with domain propagation

**What and when** — *Stated*: ZIB-Report 12-46 (CPAIOR 2013), EJCO 2014, thesis chapter 3; studied in SCIP 3.0, default from 3.1. [D003 TR p. 3; D004 pp. 1, 14; H012 pp. 69–84]

**Build it**

1. Before each trial LP, impose the branch bound and run the node's propagation in the MIP layer, which sees integrality [H012 pp. 75–76]; return +∞ without an LP if it proves infeasibility. [D003 TR pp. 4–5; D004 pp. 7–8]
2. Try the up child first (about 69% of infeasible children were up); if the first child is infeasible, skip the second and apply the second child's bound at the node, at once in full strong branching, collected with other reductions in reliability and hybrid branching; reoptimize and branch again. [D004 pp. 7–8; H012 p. 76]
3. With both children feasible, intersect the parent domain with the hull of their propagated intervals (probing as a by-product). [D003 TR pp. 6–7]
4. Round optimal trial LP solutions with simple rounding; use the variant inside hybrid branching. [D004 pp. 8, 11–12]

**What it gained, what it cost** — *Stated*. Shadow calls (147 MMM models, SCIP 3.0): propagation under 5% of trial time; per call 40.2 → 40.5 ms, 81.0 → 77.5 LP iterations; about 15% of cutoffs without an LP; aflow30a wrong predictions 47% → 17% of nodes. [D004 p. 6; D003 TR p. 6; H012 p. 74] Full strong, 168 MMM × 4 orderings: sandbox 98 → 105 solved, time −13%, nodes −25% (98 common); defaults 87 → 95, −5%, −12% (87). [D004 pp. 9–11] Thesis sandbox (SCIP 3.0.1, 401 jointly solved runs): raw −25.2%, fair −14.4%, about 43% side-effects (*inferred*). [H012 pp. 77–78] Default hybrid: 326.1 → 313.1 s, nodes about −7% (118 common) [D004 pp. 12–13]; thesis oneopt −5.8%, hard −9.8%. [H012 p. 82] Side tricks: about 1%; 30n20b8 under hybrid 392.3 → 1,226.2 s. [D004 pp. 10, 15]

**Pitfalls and interactions** — An iteration-limited trial predicts but need not bound; the propagated bound dominates only if both LPs are solved to optimality [D004 pp. 2, 4, 12]. Propagated bounds can impair the warm start or save pivots through fixings (net per call above). [D004 pp. 4, 6] The hybrid iteration cap was hit for 9.8% of children with propagation, 4.9% without; raising it did not help. [D004 p. 12]

**Test it** — *Isolate first, then integrate* (Method 5): shadow calls (same candidate, basis restored, nothing fed back) [D003 TR p. 5; D004 p. 5; H012 p. 73], then sandbox and defaults. [D004 pp. 9–13]

**Not in the record** — The trial propagation's work limits; the iteration cap's rule (*team*, 3.2 report: SCIP's existing target, twice the average dual simplex iterations per call [H005 p. 11]); tests of the uses he proposed (memory-limited, parallel) or expected to gain more (structured, CIP, MINLP). [D004 pp. 13–14]

### 3.3 Lookahead branching

**What and when** — *Team, credited*: added with Schubert in SCIP 6.0 (2018) [H008 p. 37], updated by him in 7.0 [H011 pp. 21, 40]; *stated*, thesis chapter 4 (joint), after Glankwamdee and Linderoth. [H012 pp. 85–86]

**Build it**

1. Solve children before grandchildren: a child's infeasibility averts deeper work, and its optimal basis warm-starts its grandchild LPs. [H012 pp. 91–92]
2. A child keeps the larger of its LP bound and, per grandchild split, the pair's smaller bound; combine children with the product score; stop at two levels, as LP counts grow exponentially. [H012 pp. 92–93; H008 p. 16]
3. Thesis score: per child, the square root of its best grandchild pair's product (a lone infeasible grandchild counts twice its sibling's gain), plus a relative cutoff term [H012 pp. 102–103]; 7.0's default multiplies the children's best-pair products and adds the relative number of infeasible grandchildren weighted by the mean pair score. [H011 p. 21]
4. Abbreviate: rank by strong branching and look deeper only for the best k candidates and k̄ pairs per child (values withheld) [H008 p. 17; H012 p. 107]; reuse evaluations when both branch orders impose the same bounds (sandbox time −5.5%) [H012 pp. 108–109, 113]; in 7.0 cache grandchild results and screen after the children. [H011 p. 21]
5. Pseudocost variant: pseudocosts where reliable (five observations per direction), strong branching elsewhere. [H012 pp. 111–112, 117–118]

**What it gained, what it cost** — *Stated* (joint chapter): sandbox (SCIP 6.0, 65 MMMC), full lookahead vs full strong: raw nodes −52.6%, fair −40.2%, 348.0 vs 59.0 s. [H012 pp. 103–105] Defaults (2,475 runs) vs full strong: abbreviated, allopt nodes −20.8%, oneopt time +18.8%; pseudocost variant, 42 more solved, oneopt −13.6%, allopt nodes −3.9%; hybrid faster on average. [H012 pp. 120, 123–125]

**Pitfalls and interactions** — A score built on proven bounds tends to defer the good split. [H012 pp. 99–100] Full lookahead is prohibitive; he doubted routine use inside hybrid branching. [H012 pp. 126–127]

**Test it** — *Show the ceiling* (Method 3) in fair nodes (*Fair accounting*, Method 1, with lookahead's charges: a cutoff adds 2, 4 or 6 nodes as both, one or neither child LP is infeasible, a bound change 2, or 4 via grandchildren [H012 pp. 96–97]); non-default in 7.0 (*Default by evidence*, Method 4). [H012 pp. 127, 231]

**Not in the record** — Tests of the memory-limited and parallel niche [H008 pp. 16–17; H012 p. 126]; a trigger beyond depth (near ties proved weak [H012 pp. 109–111]; selective triggering, learned imitation proposed). [H012 pp. 126–127, 232]

### 3.4 Branching on multi-aggregated variables

**What and when** — *Co-signed* with Melchiori, Berthold, Gleixner and Salvagnin (CPAIOR 2015) [D005 p. 1]; *team, credited*: SCIP 3.2. [H005 pp. 10, 26]

**Build it**

1. Collect presolve's integrality-preserving substitutions x′ = αᵀx + β of eliminated integers, flattened to active variables: a list linear in the model size. [D005 pp. 3, 5–6]
2. At a fractional LP point add substitutions with fractional value to the candidates (not fixed or simply aggregated variables); branch by αᵀx ≤ ⌊v⌋ − β and αᵀx ≥ ⌊v⌋ + 1 − β. [D005 pp. 5–7]
3. Strong-branch on variables first, then substitutions, with the same product score (gains floored at 10⁻⁶), replacing the leader only on strict improvement, so ties stay with variables; two cutoff children prune the node, one makes the other side valid locally for improving solutions. [D005 pp. 7–8]

**What it gained, what it cost** — *Co-signed*, against the full strong branching it extends, SCIP 3.1, 7,200 s [D005 pp. 8–10]. In scheduling, presolve often eliminates machine-assignment binaries (sums of start binaries) [D005 p. 9]; there multi-aggregations (5.7% of integer variables) made 39% of branching choices, the first at the root in 85% of cases; the best ordinary candidate averaged 22% of the chosen split's gain. [D005 p. 11] Scheduling, pure (276): 117 → 142 solved, on 115 common solves time −49%, nodes −58% [D005 pp. 9–11]; default (263): 126 → 135, on 122 time −17%, nodes −37%. [D005 pp. 9, 11] General sets, common solves: pure (32 of 76) time +25%, nodes −13%; default (49 of 107) time +26%, nodes +6%. [D005 p. 12] *Stated* (joint chapter), scheduling under defaults: 211 vs 200 runs solved, oneopt −12.9%, over 100 s −25.8%; sandbox fair nodes −58% [H012 pp. 192–194]; switching multi-aggregation off in presolve instead gave nodes −14%, time +2%. [H012 p. 193]

**Pitfalls and interactions** — Rows can force refactorization and weaken propagation, conflict analysis, primal heuristics and cut separation built around bound changes. [D005 pp. 4, 12–13]

**Test it** — *Default by evidence, option by niche* (Method 4): an option since 3.2, not a 7.0 default [H012 pp. 194, 231]; count choices, root choices and gain share as above; widening needs cheap detection, disjunction-aware propagation and conflict analysis, cheaper row updates. [H012 p. 194]

**Not in the record** — A run against default hybrid branching [D005 pp. 8–9]; the detector, proposed, not reported built. [H012 p. 194]

### 3.5 Cloud intervals and degeneracy-aware hybrid branching

**What and when** — *Co-signed* with Berthold and Salvagnin (ZIB-Report 19-17; EJCO 2020), SCIP 5.0.1 [H010 pp. 3, 6; D011 pp. 1, 4]; *team, credited*: his 7.0 implementation of the degeneracy-aware rule. [H011 pp. 18, 40]

**Build it**

1. Test the premise: 385 (derived) of 440 final root LPs were dual degenerate; the degeneracy rate averaged 45.8% at the root and 45.7% at depth 100, but "it can evolve significantly on individual instances, in both directions." [H010 pp. 7, 10; D011 p. 8]
2. Fix nonzero-reduced-cost variables to restrict the LP to its optimal face; sample optima, keeping each variable's minimum and maximum. [H010 pp. 7, 11]
3. An integer inside the interval certifies, by convexity, a child keeping the parent bound; prefer candidates whose interval holds none (F0), then those holding one and fractional at the original optimum (F1), else all; samples can miss an integer, so sampled F0 ranks, not certifies. [H010 pp. 14–15]
4. Skip strong-branching LPs on certified zero-gain sides; reliability branching keeps cloud pseudocosts, measured from the interval endpoint, apart. [H010 pp. 21–25]
5. Sample cheaply: OBBT-style LPs are the ceiling; random ±1 objectives over two groups cost at most four LPs per node; fast sampling stops at one integer per interval, medium at two; round each sample, pruning the node if a rounded sample attains the LP value. [H010 pp. 27–29, 31, 33]
6. Default rule (7.0): in hybrid branching's normalised score (weights 1 dual gain, 0.01 conflicts, 0.0001 inference and cutoffs) divide the dual-gain weight and multiply the others by a factor from the LP's degeneracy statistics (`SCIPgetLPDualDegeneracy`); at highly degenerate nodes skip strong branching, leaving it to a less degenerate node while pseudocosts are unreliable; factor and threshold withheld. [H010 pp. 35–36; H011 pp. 16–18]
7. Keep standard hybrid branching at the root, whose strong-branching bound changes can trigger a restart. [H011 p. 18]

**What it gained, what it cost** — *Co-signed*. Exact intervals as a filter: over 20% fewer nodes for random, most infeasible and pseudocost branching; full strong raw +13.0%, fair −3.3%. [H010 p. 16] Full strong cloud: strong LPs −34%, raw nodes +6.3%. [H010 p. 24] Medium sampling: random 3.9 LPs per call for 24.2% fewer candidates, OBBT 125 LPs for 26.2%. [H010 p. 30] Defaults: full strong cloud 35 more solved, hard −19%, both-solved −15.5% on Cor@l, −1.7% on MMM [H010 pp. 33–34]; degeneracy-aware hybrid 18 more solved, hard −13.3% (717 pairs), 521 affected pairs 113.0 → 91.1 s (−19.4%; thesis, *stated*, joint chapter: −15.3%), strong LPs −73.6%, nodes +14.9%. [H010 pp. 36–37] [H012 p. 173]

**Pitfalls and interactions** — A skipped LP can forgo an infeasible child or a reduction. [H010 pp. 23–24] Under defaults, incumbents from rounded cloud solutions and strong-branching results reused at a node (off in the isolated runs) explain part of full strong cloud's smaller trees; strong-branching propagation was off. [H010 pp. 33–34] Separate candidates' witnesses need not form one integral optimum. [D011 p. 18]

**Test it** — *Wire in what the solver already knows* (Method 6), premise first; *Show the ceiling* (Method 3): exact intervals, samples, then basis statistics.

**Not in the record** — Faster sampling; samples reused in diving or LNS [H012 pp. 174–175]; cloud rules with propagated trials (section 3.2), future work in 2014. [D004 p. 14]

## 4. Start heuristics

### 4.1 Fix-and-propagate on cliques, variable bounds and locks

**What and when** — *Co-signed* with Berthold, Heinz and Winkler (2015; MPC 2019) [H004 TR p. 3; D010 pp. 3–4]; *co-signed*, SAP account: early structure-based heuristics came with SCIP 2.1 [H009 p. 20]; *team, credited*: his 3.2 revision of the existing clique and variable-bound heuristics [H005 pp. 9, 26], their 5.0 rework and Locks (4.0), each default on arrival. [H006 pp. 26, 74; H007 pp. 22, 37; D010 p. 27]

**Build it**

1. Before the root LP, choose fixings that propagate well [D010 p. 10] from structures presolve holds [H004 TR pp. 4–5]: clique table, variable-bound graph (a node per bound, arcs from influencing to dependent bounds), locks. [H004 TR p. 6; D010 pp. 5–7]
2. Call each heuristic once at the start of root processing; propagate after every fixing. [H004 TR p. 11; H006 p. 25; H007 p. 22]
3. Clique (5.0): set the cheapest unfixed member of the clique with most unfixed members to one (if a member is at one, another to zero); propagation does the rest [H012 pp. 205–206]. This replaced an upfront partition [H007 p. 22], which alone could cost up to about half a second on some models. [H004 TR p. 14]
4. Variable bounds: break cycles, order topologically (with cliques from 5.0); the DFS enters each implicit clique at most twice (all peer arcs first, one return arc second; after Achterberg and Wunderling), skipping disconnected, continuous and fixed nodes and those reaching only continuous variables; fix to the represented bound or the opposite endpoint, forcing more downstream changes; five strategies by default, some objective-restricted. [H004 TR pp. 9, 11–12; H007 p. 22; D010 pp. 15–17, 20]
5. Locks: the unfixed binary with the most locks in still-violable rows goes towards fewer locks, a tie to one with probability 67%; redundant rows leave the counts. [D010 pp. 21–22; H006 p. 25]
6. Run clique, Locks, then variable bounds, so an earlier incumbent gives the costliest call a cutoff. [D010 p. 25]
7. *Withheld* (sealed): what follows the fixing choice, the effort limits and the variable-bound heuristic's activation gate [D010 p. 20]; the gains below include them.

**What it gained, what it cost** — *Co-signed*. 2015 (SCIP 3.1.1, 495 MMMC): isolated, a solution on 176 of 309 affected models (definition withheld) at 5.80% of presolve-plus-root time, 0.30% on the other 186; defaults (3,600 s): 305 vs 300 solved (six new, one lost), 340.4 → 328.9 s, first solution 11.3 → 10.6 s. [H004 TR pp. 13–14] 2017–19 (SCIP 4.0), root only: Locks found a solution on 240 instances at about 0.5% of root time, variable bounds on 172 at about 2.2% [D010 pp. 20–21, 24]; six seeds, 2,967 pairs, all on vs off: a first solution on 58.3%, 1,880 vs 1,863 solved, first-solution time −16.4%, primal integral −10.7%, time −2.4%; 874 hard pairs −21.2%, −13.8%, −8.3%. [D010 pp. 25–27] *Team*: the 5.0 rework (MIP test set, 2 h; an integration test [H007 p. 9]): time flat, four more solved, first solution −11%, primal integral −3%. [H007 p. 22]

**Pitfalls and interactions** — Calls that find nothing still change the search: on hard pairs without a heuristic solution time fell 3.1%; a rerun without their conflict generation lost about a third of their solve-time gain (set not named). [D010 p. 27; H012 pp. 227–228] *Team*: lock updates through LP rows can miscount a general constraint with several rows, affecting fixing decisions, not correctness. [H006 p. 25]

**Test it** — *Isolate first, then integrate* (Method 5): root-only, one-node runs without shared incumbents [D010 pp. 11, 18]; then seeds under defaults, primal measures, hard subset first, conflicts priced by a rerun. [D010 pp. 25–27]

**Not in the record** — Why ties go to one with probability 67%.

## 5. Numerics and the partner project

### 5.1 Safeguards for partner scaling

**What and when** — *Co-signed* 2016 SAP–ZIB–FAU account of project-team work in SCIP 3.0.0 [H009 pp. 18, 20]; typical coefficients spanned 10⁻³ to 10⁷. [H009 p. 7]

**Build it**

1. Raise infinity from 10²⁰ to 10³⁰, with a 10¹⁵ safety threshold for special handling such as no bound tightening on rows with huge values. [H009 p. 18]
2. Check incremental activities for reliability, recomputing unreliable ones at next use; for large stock balances with right-hand side zero, offer feasibility relative to the row's largest contribution. [H009 p. 18]

**Test it** — *Let partner models test the numerics* (Hh6); MIPLIB 2010 (team) tags numerically unstable models. [D002 p. 8]

**Not in the record** — Each safeguard's effect [H009 pp. 19–21]; the reliability test; the relative check's formula.

### 5.2 The SAP supply-network project

**What and when** — *Co-signed* account of a cooperation begun in 2010 [H009 pp. 3–4]; *stated*: SAP funded his ZIB position. [H012 p. 3]

**Build it** — *Co-signed*:

1. Take the partner's small, medium and large instances from real scenarios. [H009 p. 4]
2. Measure the best primal bound at each customer's limit (30–7,200 s), in quality classes and as primal gap over normalised time. [H009 pp. 19, 21, 29]
3. Proxy: binaries with no constraint-derived upper restriction stand for production start-ups in shift-and-propagate, made default in SCIP; non-delivery is penalised, so zero production can be feasible, and activated start-ups let the final LP reduce delivery penalties. [H009 pp. 13–14]
4. Settings: 2.1.0 cut costly low-yield probing and raised heuristic effort; later settings reduced unnecessary cutting and chose Devex, which beat steepest edge here through cheaper iterations. [H009 pp. 16, 20]

**What it gained, what it cost** — SCIP 1.2.0 to 3.1.0: better solutions earlier, as quality classes and trajectories (no counts on the card); one huge LP still missed its deadline; code and settings changed together. [H009 pp. 19–21]

**Test it** — *A partner's models pick the problem* (Method 2).

**Not in the record** — Per-component ablations on the partner set.

## 6. Generic branch-and-price (GCG)

### 6.1 Two solver instances and the pricing loop

**What and when** — *Stated*: diploma thesis, TU Berlin 2010, GCG 0.7.0 on SCIP 1.2.0.5 [H001 pp. 8, 33, 41]; *co-signed* with Lübbecke, SEA 2010. [D001 pp. 4–6]

**Build it**

1. Keep two SCIP instances, original and extended [D001 p. 4]: the original drives the search and delegates its node relaxation to the extended one, which solves the master by column generation; each pricing problem is its own SCIP instance. [H001 pp. 33, 39]
2. A structure file assigns blocks (single-block rows to pricing; linking and convexity rows to the master; without it, branch-and-cut) [H001 pp. 34–35, 40]; linked branch records pair the trees' nodes. [H001 pp. 36–39]
3. Put pricing solvers, his concept, behind one interface with SCIP as generic default; pricing problems must be bounded (point columns only). [H001 pp. 54–55]
4. Infeasible master: Farkas pricing, visiting problems by descending convexity-row Farkas multiplier and adding the successful columns of the first productive one (0.7.0 shipped one column; his tree runs motivated the change [H001 pp. 56–57, 67, 116]). Feasible: reduced-cost pricing by descending convexity dual, up to 100 improving columns per round, heuristic pricing off, root and non-root limits apart. [H001 pp. 49–53, 60, 71, 120–121]
5. Return the Lagrangian bound after complete pricing (Vanderbeck–Wolsey, for unit convexity rows); with integral objectives stop once its rounded-up value reaches the restricted master's LP value [H001 pp. 54, 62–63]. If the restricted master's LP stops at the incumbent cutoff, price at that dual before pruning: the full master may be better. [H001 p. 64]

**What it gained, what it cost** — *Stated*. Complete sets, defaults, 1 h, GCG vs SCIP solved: coloring 33 vs 12 of 39; p-median 124 vs 101 (derived), final gap 3.0% vs 2.8% (five cpmp200 runs without an incumbent count 100%); resource allocation 56 vs 5 of 70. [H001 pp. 43, 127–129] Root Farkas (5 min): the first productive problem's successful columns cut time 44%, rounds 25%; all columns of all problems added 602% [H001 pp. 66–67]; on the full tree the change saved 5–12% on small p-median sets, 4% on coloring, flat on resource allocation and bin packing. [H001 p. 116] Knapsack pricer (small p-median sets): 220.1 → 84.3 s, time-outs 9 → 1, nodes 461.8 → 515.1; he suggests its one solution per call slows column accumulation. [H001 p. 124] Ablations: no early stop, time +7%, nodes −9%; no proper-column enforcement, time +1%; all accelerations off, time +124% (time-outs blur nodes). [H001 pp. 125–126]

**Pitfalls and interactions** — *Co-signed*: the user supplied the structure; specialised codes were expected to win; stabilisation and a column pool were missing. [D001 pp. 8, 11] *Stated*: reduced-cost settings change rank over the tree (thousands of columns at the root, two to six per later node): a 10% block limit below the root helped resource allocation, hurt p-median; dropping the column cap did the reverse. [H001 pp. 115–122]

**Test it** — *Generic inside a maintained framework* (Hh4); *Isolate first, then integrate* (Method 5); *Keep comparisons clean* (Hh5): tune on small sets, compare on complete ones. [H001 p. 41]

**Not in the record** — Automatic structure detection, open in 2010 [H001 p. 134]; later GCG code of his (from 3.2 the reports credit GCG to others). [H005 p. 26; H006 p. 74; H008 p. 37]

### 6.2 Branching and cuts across the decomposition

**What and when** — *Stated*: diploma thesis, chapters 5–6 (2010). [H001 pp. 77–114]

**Build it**

1. Original-variable branching tightens bounds in pricing by default; a master row keeps pricing intact but needs its dual in the pricing objective and proper-column enforcement off. [H001 pp. 79–81, 95]
2. Select by pseudocosts fed by a callback after each master solve; no strong branching, as master solves are costly. [H001 pp. 94–95]
3. Ryan–Foster on identical set-partitioning blocks: two fractional columns in one partitioning row and a second row covering exactly one of them give SAME x_i^k = x_j^k and DIFFER x_i^k + x_j^k ≤ 1, created at first activation, toggled later, incompatible columns fixed locally. [H001 pp. 87, 96–97]
4. On node re-entry check only the columns created since the node's last deactivation. [H001 pp. 92, 97]
5. Cuts: run SCIP's basis-free separators (with a SEPASOL callback: clique, CMIR, flow cover, multi-commodity flow, lifted knapsack covers) on the mapped master solution, keeping each cut in both forms so new columns get coefficients and pricing the dual; Gomory and strong Chvátal–Gomory cuts need the original basis; skip this with aggregated identical blocks. [H001 pp. 108–110; D001 pp. 7–8]

**What it gained, what it cost** — *Stated*: p-median, pseudocosts vs most-fractional 220.1 vs 439.7 s [H001 p. 98]; bin packing, aggregated Ryan–Foster 6.8 s vs 17.9 s for convexification with original-variable branching [H001 p. 101]; coloring, 65.9 s vs 56.0 s for unaggregated original-variable branching, though Ryan–Foster closed a loose-root instance the other left at the limit [H001 p. 102]; root bounds at least as tight as SCIP's with the same separators, mean gaps better than SCIP's with all, p-median reversals aside. [H001 p. 112]

**Pitfalls and interactions** — Ryan–Foster rows enter the pricing problem: a stable-set pricer absorbs them (an edge for DIFFER, merged nodes for SAME); a knapsack pricer merges items for SAME but may need up to 2^n solves for n active DIFFER decisions; most experiments used the generic MIP pricer. [H001 pp. 55, 87–88]

**Test it** — *State what each deduction certifies* (Hh10); *Instrument, parametrize, revert, assert, revalidate* (Hh3) for re-entry.

**Not in the record** — Strong branching of his in GCG; the later hierarchy is Gaul's. [H013 pp. 72–73, 83]

<a id="symptoms"></a>

## 7. Symptom → first move

| Symptom (in a developer's words) | Likely component | First measurement | His documented move | Evidence |
|---|---|---|---|---|
| Children beat the predicted bound | Strong-branching trials | Predicted vs realised bound | Propagate in the trial | [D004 pp. 3, 6] |
| A rule cuts nodes, not time | Side-effects | ν, ξ; fair nodes, all-solved | Fair beside raw nodes | [D009 TR pp. 4–7] [H012 pp. 62–63] |
| A deeper look: smaller trees, far more time | Second-level evaluations | Fair nodes and time, sandbox | Shortlist, reuse, cache, pseudocosts; option | [H012 pp. 103–114] [H011 p. 21] |
| Scores depend on which LP optimum came back | Dual degeneracy | Degenerate final root LPs; rate by depth | Skip zero-gain LPs; reweight hybrid | [H010 pp. 3–7, 23–24, 35–36] |
| Presolve time goes to presolvers that find little | Presolve scheduling | Time and reductions per presolver | Tiers; less probing for the partner | [D006 TR pp. 23–24] [H005 p. 6] [H009 p. 20] |
| No incumbent before the root LP | Start heuristics | Time to first solution, primal integral | Clique, Locks, variable-bound fixing | [D010 pp. 25–27] |
| A heuristic finds nothing, yet the solve speeds up | Conflicts from failed calls | Time where it found nothing | Rerun without its conflicts | [D010 p. 27] |
| A balance row's feasibility changes with row scaling | Feasibility tolerance | One solution before and after scaling | Row-relative check | [H009 p. 18] |
| Branch-and-price time sits in pricing | Pricing solver | Pricing share of time | Specialised pricer behind the interface | [H001 pp. 117, 124] |
| The restricted master stays infeasible over many Farkas rounds | Farkas pricing | Rounds to feasibility | Order by Farkas multiplier; first productive problem's columns | [H001 pp. 56–57, 66–68] |
| Pricing settings tuned at the root misrank in the tree | Column generation | Columns per round, root vs later | Root and non-root controls; retest on the tree | [H001 pp. 115–122] |

## 8. How the performance work is organised

- *Stated* (joint chapter): MMM (168 instances), MMMC (496); instance–seed pairs as runs; nodes only on jointly solved runs; oneopt (solved by some variant), hard (oneopt, ≥ 100 s for one) [H012 pp. 54–58]; the immediate task first, then defaults. [H012 p. 230]
- *Team*: release protocols as in SKILL.md Hh8, with inconsistent pairs excluded, a 0.5 s time floor, brackets by the slower run [H007 pp. 6–8; H008 p. 12; H011 pp. 4–6]; release tables measure the whole release. [H011 pp. 5–6]
- *Team*: 4.0 reported the original encoding apart from permutations [H006 pp. 70–71]; `misc/permutationseed` (3.2, credited) [H005 pp. 17, 26]; buffer memory (3.2, credited with Hendel and Pfetsch): cleared buffers start and return zeroed, only tracked nonzeros reset, sizes overflow-checked [H005 pp. 16–17, 26]; debug builds with a known optimum, settings-based regression tests. [H002 pp. 18–19, 22]
- *Team*: MIPLIB 2010, his first PhD project [H012 p. 3]: 100 permutations of 67 models gave max/min time ratios up to 915 [D002 p. 14]; returned solutions checked outside the solver. [D002 p. 10] MIPLIB 2017's Table 1 counts 76 new instances from his submissions after cleanup. [D012 p. 8]
- *Co-signed*: faster or slower at a 10% threshold [D005 p. 10]; the cards give no numeric pass mark for a default. *Inferred*: work starts from a measured mismatch [D004 p. 3], a partner's shortfall [H009 p. 4] or a premise test. [H010 pp. 3–7]

## 9. What did not work

- *Stated*: a higher trial-LP iteration cap in hybrid branching. [D004 p. 12]
- *Co-signed*: multi-aggregated branching on general MIPs (3.4) [D005 p. 12]; *stated* (joint chapter): allopt +5.6% with five orderings; multi-aggregation off in presolve, time +2%. [H012 pp. 188–189, 193]
- *Stated* (joint chapter): full lookahead (3.3); a candidate filter, fair nodes +13.4% (7.0's post-child screening may differ; the cards do not say [H011 p. 21]); near-tie scores as a trigger. [H012 pp. 104, 109–111, 114]
- *Team, credited*: variable-bound cycle detection (4.0), composing DFS back-edge paths by sign-aware substitution into infeasibility proofs or bounds: only redundant bounds on standard sets, clique arcs too costly; shipped off (`propagating/vbounds/detectcycles`). [H006 pp. 7–9, 74]
- *Co-signed*: cloud sampling inside hybrid branching; fuller domain tightening before sampling. [H010 pp. 29, 34–35]
- *Co-signed*: the conservative, objective-free variable-bound strategy [D010 p. 20]; the 2015 heuristics lost one instance under defaults. [H004 TR p. 14]
- *Stated*: GCG's reused separators, no cuts on four classes [H001 pp. 110–111]; at the root, all columns of all problems, unsorted one-column Farkas pricing (95 of 198 at the limit), one best reduced-cost column (101 of 198 time-outs), one productive problem per round on p-median and resource allocation. [H001 pp. 67–68, 71–74]

## 10. Limits of this playbook

- **Not in the record** means not on the cards behind the [card key](research/09-evidence-ledger.md#card-key), which hold no COPT work (his 2023–24 COPT presolve talks are uncarded abstracts); entries are SCIP and GCG code of 2010–2020, not current defaults.
- Read in part: both theses, D003, D006, D009, H013; nine papers only as reports, preprints or manuscripts (card key).
- Only release reports' credit sections name his share by component [H005 p. 26; H011 pp. 39–40]; thesis chapters 2 and 4–7 report joint work. [H012 pp. 53, 85, 129–130, 177, 195]
- Left out: 4.0's enforcement of non-LP relaxations (with Gally and Müller; a relaxator declaring all LP rows, `RELAX_INCLUDESLP`, is enforced when its bound beats the LP's) [H006 pp. 14–15, 74] and the 3.2 bound heuristic (integers at lower or upper bounds, then an LP) [H005 pp. 8, 26], unmeasured; SoPlex 4.0's two-variable-equality presolver (with Miltenberger), LP-engine code (lp-team's) that pays only standalone, SCIP applying the reduction itself (sgpf5y6: 718 s → 22 s) [H008 pp. 21, 37]; reoptimization (mainly Witzig's), SCIP-Jack (Rehfeldt's) [H005 p. 26]; other authors' components. [H011 pp. 39–40; H013 pp. 82–83]
- Release reports credit SCIP's cut, conflict, symmetry, restart and parallel code to others [H006 p. 74; H008 p. 37; H011 p. 40; H013 pp. 82–83]; his cut-related code is integration (2.1, 6.2) [H005 pp. 16, 26; H001 pp. 109–110]; 5.1–5.2 record a partner project; SKILL.md's hand-offs apply.
- Four items of his record are sealed for a later validation; none of their points appear here, nor any design resting only on them (*withheld* marks where an entry stops).
