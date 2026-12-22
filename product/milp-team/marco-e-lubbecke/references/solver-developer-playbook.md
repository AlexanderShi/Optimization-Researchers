# Marco E. Lübbecke · Solver developer playbook

> 2026-12-12 · First developer edition for engineers building and diagnosing branch-and-price. The evidence covers 36 paper, report, manuscript and thesis cards plus 6 chapters of one book, with no talk, patent or product deck citations.
> Each bracket gives a card and file page in the [card key](research/09-evidence-ledger.md#card-key). A version word identifies the copy read. Chapter page numbers restart at one.
> *Stated* marks a sole author, *co-signed* a joint text and *practice* a reported implementation or measurement. *Inferred* marks a test or implication drawn here. The [skill](../SKILL.md) decides whether to build and ship a component. This guide describes how to build and check it.

## How to use this playbook

- For a new solver, start with [reformulation](#reformulation) and [the two SCIP instances](#master). For a regression, find the closest line in the [symptom table](#symptoms).
- If a node is about to close, distinguish [feasibility pricing](#feasibility), [improving columns](#pricing) and [the bound](#bounds) before tuning speed.
- Read **Build it** in order. Check the reported cost and the interactions before adopting a setting.
- Use **Test it** to choose a comparison in the named skill method. These test suggestions are *inferred* unless an experiment is explicitly reported.
- Read **Not in the record** before interpreting an example as a default. The limits refer to the public evidence covered here.

<a id="reformulation"></a>

## 1. Reformulation and structure detection

### 1.1 Decide which bound the new formulation must beat

**What and when** · *Co-signed.* The 2011 partial convexification study put the Dantzig–Wolfe bound beside the compact LP and the CPLEX root after cuts [S032 manuscript p. 8]. The 2023 SCIP account describes GCG as a way to assess a decomposition on an existing compact MILP [S014 arXiv p. 14].

**Build it**

1. Derive the master and the pricing problem from the compact LP [S086 pp. 3, 46]. If the only model available is a column model, work backwards by reverse Dantzig–Wolfe to recover the compact variables [S084 pp. 52–58].
2. Pick the object represented by one column together with its pricing algorithm, such as a graph cut priced by a minimum cut [S065 pp. 3–4]. Check this grouping for the integrality property, since a pricing LP relaxation that already gives the integer hull leaves no gain in the compact LP bound from convexifying that part [S084 pp. 27, 39].
3. Compare the compact LP, compact root with cuts and decomposition bound on the same instance [S032 manuscript p. 8]. In the 2015 resource-leveling study the gain shrank and sometimes reversed when measured against the root after cuts [S026 p. 7].
4. Where there is no master code, a subgradient run on the Lagrangian dual gives a lower approximation to the master's value without producing the master primal solution [S088 pp. 17, 31, 33–34, 83].

**What it gained, what it cost** · *Practice.* With ten blocks the 2011 code solved all six dynamic knapsacks within 362 seconds while CPLEX 12.2 reached the one-hour limit on four of the six [S032 manuscript pp. 6–7]. On selected MIPLIB 2003 instances the reformulation beat the CPLEX root after cuts on seven of eight, with one tie, and on 13 of 24 in the appendix [S032 manuscript pp. 8, 12].

**Pitfalls and interactions** · *Co-signed.* A much smaller master or removal of symmetry can justify reformulation even with equal bounds [S084 pp. 92–95]. An engineering application reduced memory use at the expense of solution time [S078 p. 8].

**Test it** · In [Compact model first](../SKILL.md#method-1-compact-model-first-decomposition-as-a-measured-bet), compare time to a common bound as in the later automatic reformulation study [S015 preprint pp. 25, 28]. For a memory claim, compare memory and time together [S078 p. 8].

**Not in the record** · A universal minimum bound improvement that pays for pricing is not in his public record.

### 1.2 Separate the choice of blocks from the ranking rule

**What and when** · *Practice.* The 2011 partitioning study varied the decomposition itself [S032 manuscript pp. 3–6]. The 2015 study evaluated six quality measures for candidate decompositions [S015 preprint pp. 12–21].

**Build it**

1. Give each matrix nonzero a hypergraph vertex and each row and column a costed hyperedge joining its nonzeros, then partition. Where a variable links blocks, use local copies and equality rows tying the copies together to obtain the bordered form [S032 manuscript pp. 3–5].
2. Vary partitioning penalties and the dummy share in the partitioner, beginning with many blocks and decreasing their number while the computations stay manageable [S032 manuscript pp. 6, 8–9]. The SCIP 6.0 report describes using constraint classes and votes for block counts in detection [S005 pp. 32–33].
3. For a small model with row index set I, compute the bound by column generation for each of the `2^|I|` choices of rows to convexify [S058 pp. 2–3]. Disable cuts and presolve for this experiment, compare gap closed and check whether the cheap proxy tracks the enumeration [S058 pp. 3, 5, 7–8, 10].
4. At larger scale, compare the selected candidate with the best observed candidate on the same instance [S015 preprint p. 22]. Where a bad choice can be expensive, the 2017 selector accepts more missed opportunities to reduce false positives and retain the default solver as the fallback [S009 pp. 2–3, 6].

**What it gained, what it cost** · The 2011 study retained block count and average block integrality gap [S032 manuscript p. 8]. The 2015 study ranked candidates by relative border area [S015 preprint pp. 12–21]. Against the compact root after cuts, its automatic choice improved the bound on 12 of 23 cases and the best observed candidate improved it on 16 [S015 preprint pp. 24, 30].

**Pitfalls and interactions** · The 2018 enumeration covered over a million relaxations on models with at most 18 constraints, with difficult cases excluded [S058 pp. 2–3]. Only level zero was tested on MIPLIB, with a positive gain on 12 of 38 cases [S058 pp. 7–8].

**Test it** · In [Enumerate small, then explain or automate](../SKILL.md#method-2-enumerate-small-then-explain-or-automate), include the application designer's partition among the alternatives, since the natural split by planning stage ranked last among 75 decompositions in one integrated transport example [S042 pp. 10, 12, 17–18].

**Not in the record** · A ranking guaranteed to work across objectives and instance sizes is not in his public record.

<a id="master"></a>

## 2. The master and its pricing interface

### 2.1 Keep the search in original variables

**What and when** · *Practice.* GCG 0.7 used two synchronized SCIP instances in 2010, with the original problem coordinating the search [S011 pp. 4–5].

**Build it**

1. Keep the original model as the primary SCIP instance and run the extended master in a second instance controlled by a relaxation handler in the first [S011 pp. 4–5].
2. Give both user-supplied and detected structures a file representation with blocks, linking rows and linking columns [S013 p. 60]. The later GCG design includes nested blocks and symmetry information in its JSON representation [S019 pp. 28–31].
3. Keep branching and cutting on the original variables while the extended formulation supplies the relaxation [S011 pp. 4–8]. Check how each new master row affects the specialized pricing algorithm before enabling it [S019 pp. 27–28].
4. For a pricing MIP with internal structure, try a second decomposition, as in the 2012 tanker code with labelling for routes and inner column generation for quantities [S029 pp. 3–6, 12]. The 2025 suite report describes recursive pricing in GCG 4.0 [S019 pp. 29–31].

**What it gained, what it cost** · GCG 0.7 solved 56 of 70 temporal knapsacks against five for SCIP 1.2.0.5, using CPLEX 12.1 for LPs [S011 pp. 8–12]. The experiment used supplied structure and lacked stabilization and a column pool [S011 pp. 4, 8, 13].

**Pitfalls and interactions** · In the tanker application the authors disabled SCIP preprocessing, cut generation and propagation during branch-and-price to protect the dual bound [S029 p. 10]. *Inferred.* Treat this as a check on which transformations the chosen pricing implementation can support [S029 p. 10].

**Test it** · In [Compact model first](../SKILL.md#method-1-compact-model-first-decomposition-as-a-measured-bet), run plain SCIP against the same instances with the supplied decomposition as in the original GCG comparison [S011 pp. 8–12].

**Not in the record** · A portable callback sequence for arbitrary host solvers is not in his public record.

<a id="feasibility"></a>

### 2.2 Start an infeasible restricted master and check every returned column

**What and when** · *Stated.* The 2010 column generation manuscript treats an infeasible restricted master problem (RMP) by Farkas pricing [S008 manuscript pp. 6–7]. *Co-signed.* The 2026 book gives numerical checks at the master–pricing interface [S060 pp. 23–24].

**Build it**

1. Where the model permits a trivial start, supply one feasible column per demand, as in the 2008 Swiss rail application [S023 p. 10].
2. If the RMP is infeasible, obtain its dual ray and price with objective costs set to zero against that ray [S060 pp. 10–11]. Seek a column that invalidates the infeasibility certificate and re-solve the RMP after adding it [S008 manuscript pp. 6–7].
3. Check what the feasibility routine guarantees. In the unreviewed 2026 station-location study a heuristic served as the Farkas pricer because it was exact for feasibility [S115 p. 15].
4. *Stated.* Specify tolerances for a negative reduced cost, a bound match and perturbations, typically in the range 10⁻³ to 10⁻⁶ [S008 manuscript p. 13]. A comparison of reduced cost against 0.0 can cause looping [S008 manuscript p. 13].
5. *Co-signed.* Use the same reduced-cost tolerance in the master and pricing problem [S060 pp. 23–24]. Round integral entries of a new column at the pricing solver's integrality tolerance and recompute its reduced cost before admission [S060 pp. 23–24].

**Pitfalls and interactions** · *Inferred.* If a feasibility heuristic stops without a column, check that it has proved the current ray valid over the full pricing domain before declaring the node infeasible [S060 pp. 10–11].

**Test it** · In [Adversarial, identical-conditions evaluation](../SKILL.md#method-3-adversarial-identical-conditions-evaluation-with-the-claim-sized-to-the-measurement), distinguish a return against the infeasibility ray from ordinary pricing at a feasible master [S008 manuscript pp. 6–7]. Compare reduced costs before and after rounding [S060 pp. 23–24].

**Not in the record** · A calibrated tolerance for each solver and model scale is not in his public record.

<a id="pricing"></a>

## 3. Pricing and the bound passed to the tree

### 3.1 Spend early calls finding complementary columns

**What and when** · *Stated.* The 2001 engine-scheduling implementation staged the work of its dynamic program (DP) according to the columns already available [S027 pp. 133–135].

**Build it**

1. Search the column pool, then use a greedy heuristic driven by the duals [S027 pp. 133–135]. If needed, start the exact DP, interrupt it at the k-th negative reduced-cost column and complete it when a proof is needed [S027 pp. 133–135].
2. *Practice.* For multiple pricing jobs, organize a priority queue with heuristic retries, as in the 2018 SCIP suite report [S005 p. 35]. In the hypergraph vertex separator implementation, exact pricers take over when heuristics fail [S050 preprint pp. 8–9].
3. *Co-signed.* Select several complementary improving columns per round, looking beyond the most negative reduced costs [S060 pp. 15–18, 41–42].
4. *Stated.* For the documented DP let b be the best complete pricing cost so far, c the current label cost and P the indices of positive duals still collectible. Discard the label if `c − Σ(i ∈ P) πᵢ ≥ min(0, b)`, since even collecting all those duals cannot improve the target [S033 report pp. 2–4].

**What it gained, what it cost** · *Practice.* In the 2016 graph cut packing ablation, the combinatorial dual bound mattered more than the specialized pricer, whose effect on runtime fell short of expectations [S073 p. 13].

**Pitfalls and interactions** · *Stated.* Scaling the fathoming test by a factor γ gives a pricing heuristic with a proved relative error [S033 report p. 4]. *Co-signed.* A heuristic return alone supplies no exact pricing value for a master bound [S060 p. 20].

**Test it** · In [Adversarial, identical-conditions evaluation](../SKILL.md#method-3-adversarial-identical-conditions-evaluation-with-the-claim-sized-to-the-measurement), compare the pricer and the dual bound separately, as in the cut packing ablations [S073 pp. 13–14]. Measure master time, pricing time, iterations and columns [S077 pp. 52–53].

**Not in the record** · A transferable k or an optimal queue policy for every block distribution is not in his public record.

<a id="bounds"></a>

### 3.2 Decide what the node can claim after an interrupted pricing round

**What and when** · *Stated.* The 2010 manuscript gives a minimization bound and two ways to cut short column generation [S008 manuscript pp. 3, 6].

**Build it**

1. Write z̄ for the optimal RMP value, v(MP) for the full master LP optimum, and v(PP) for the minimum reduced cost at the RMP duals [S008 manuscript p. 3]. *Co-signed.* For a lower bound use the exact pricing optimum or a valid lower estimate from a pricing relaxation [S060 p. 20].
2. The pricing bound uses a multiplier κ [S008 manuscript p. 3]. *Derived check.* Require λ ≥ 0 and a proven upper bound κ on Σλ at a master optimum. Each reduced cost is at least the pricing minimum, so for a nonpositive minimum their λ-weighted sum is at least κ times that minimum. A single convexity equation over all the columns gives κ = 1. See the [worked replay](../../milp-roundtable/references/replay.md#can-this-pricer-close-a-node).
3. For a nonpositive pricing optimum compute `LB = z̄ + κ · v(PP) ≤ v(MP)` [S008 manuscript p. 3]. *Inferred.* A pool hit, an early exit with an improving column or a search of only some blocks leaves the pricing minimum unproved unless there is separate evidence covering the full domain [S060 p. 20].
4. *Co-signed.* For the full master LP optimality proof, finish pricing to establish that no improving column remains [S060 pp. 17–18]. *Stated.* With integer costs, stop generating columns for the rounded bound when `⌈LB⌉ = ⌈z̄⌉` [S008 manuscript pp. 3, 6].
5. If progress tails off, branch early and give the children the parent's valid lower bound [S008 manuscript p. 6].

**Pitfalls and interactions** · *Inferred.* When pricing times out without a valid lower estimate for the full pricing problem, keep the previously certified bound and mark the current pricing proof incomplete [S008 manuscript pp. 3, 6].

*Co-signed.* Robust branching on original variables allows the tailored pricer to handle child restrictions [S019 pp. 27–28]. *Practice.* Active cut duals can change the pricing objective, as in the minimum-cut formulation with hyperedge costs [S065 p. 5]. *Inferred.* Recheck both the pricing domain and the objective at the node whose bound you intend to use [S077 pp. 17, 57–58].

**Test it** · In [Certify what you deliver](../SKILL.md#method-5-certify-what-you-deliver-an-exact-relaxation-bounds-the-heuristic), compare an interrupted round against completed pricing at the same RMP duals and identify which call supplied the value used in LB [S060 pp. 17–18, 20]. Check the κ condition separately from the integer-cost stopping test [S008 manuscript pp. 3, 6]. Use the proposed [pricing replay](../../milp-roundtable/references/replay.md#can-this-pricer-close-a-node) for a small test of improving and feasibility-restoring columns.

**Not in the record** · A universal early-branch gap or a bound based solely on unchecked blocks is not in his public record.

<a id="stabilization"></a>

## 4. Dual stabilization and slow master solves

### 4.1 Use the time split to choose between pricing work and dual work

**What and when** · *Co-signed.* The 2026 dual chapter compares remedies for unstable duals and for a master that takes a large share of total time [S088 pp. 41, 52, 55–58].

**Build it**

1. Measure master time, pricing time, iteration count and the number of generated columns [S077 pp. 52–53]. When pricing dominates, begin with [the pricing cascade](#pricing) and balance the effort spent on the two solves [S060 pp. 17–18].
2. If the RMP dominates, try initial dual estimates from an aggregated single-depot problem or from removal and insertion savings, or set artificial penalties using dual estimates [S088 pp. 52, 57–58]. For a degenerate RMP, the book also suggests a few subgradient iterations in place of immediate reoptimization [S088 p. 58].
3. For a penalized box, update the center on each new best dual bound [S088 pp. 39, 51–52]. *Practice.* The IPCO implementation narrowed the box to a share of the gap when the bound improved [S032 manuscript p. 5].
4. *Co-signed.* Inspect the extra box variables at the stabilized optimum. Accept its λ component as optimal for the original master only when the box variables are zero [S088 pp. 39, 43].
5. For Wentges smoothing, use the stability center π̂ and current RMP dual πₜ to price at `α π̂ + (1 − α) πₜ` [S088 pp. 55–56]. *Implementation check.* Keep `0 ≤ α < 1` so the current dual retains positive weight. Reprice the candidate at πₜ and admit it only if it improves there [S088 pp. 55–56].

**What it gained, what it cost** · In the book's example the RMP accounted for 75% of the time and stabilization reduced total time by 89% [S088 p. 52]. The chapter draws on earlier studies by the book's coauthors [S088 pp. 40–41].

**Pitfalls and interactions** · *Stated.* Static stabilization gave no significant gain in the 2001 engine-scheduling work [S027 pp. 140, 142]. *Inferred.* A column profitable only at the smoothed vector is a misprice to check at the RMP, and gives no reason to stop ordinary pricing [S088 pp. 55–56].

**Test it** · In [Adversarial, identical-conditions evaluation](../SKILL.md#method-3-adversarial-identical-conditions-evaluation-with-the-claim-sized-to-the-measurement), compare the master share before and after stabilization and include total time [S088 pp. 41, 52]. For successive changes, recompute the split after each addition as in the 2026 Benders experiments [S075 p. 23].

**Not in the record** · A cross-problem value of α or an RMP time threshold for enabling stabilization is not in his public record.

<a id="branching"></a>

## 5. Branching and separation

### 5.1 Choose branches that the pricer can enforce

**What and when** · *Co-signed.* The 2010 branch-price-and-cut manuscript describes enforcing a branch in the subproblem or as a master row [S007 manuscript p. 11]. The 2025 SCIP report relates robust branching in GCG to reuse of specialized pricing [S019 pp. 27–28].

**Build it**

1. Write candidate decisions in the original variables x and the master column weights λ [S077 pp. 23–24, 41–42]. For each child, check how the branch changes the pricing problem before choosing a rule [S115 pp. 17, 19].
2. Impose original-variable bounds inside pricing when the algorithm can absorb them, or examine a master row and its effect on pricing [S007 manuscript p. 11]. *Practice.* The 2016 graph cut packing code uses branches that preserve nonnegative pricing duals and resorts to binary programming where needed [S073 pp. 4–7].
3. In the unreviewed 2026 k-vertex cut study the authors put natural binary variables into the cluster-column model and proved the existence of an integral optimum with the extended variables declared continuous [S089 pp. 7–11, 34–35]. They encoded branch decisions by infinite-capacity arcs so pricing remained a minimum cut [S089 p. 19].
4. *Co-signed.* Aggregate identical pricing blocks with a multiplicity to remove symmetry [S084 pp. 36, 50]. If aggregate x is integral while λ is fractional, consider branching on sums of λ or on auxiliary variables [S077 pp. 22, 27–28, 49–50].
5. *Practice.* The 2020 hypergraph separator approach branches on aggregated originals, checks that an integral aggregate disaggregates and keeps Ryan–Foster branching as the fallback [S050 preprint pp. 4–6, 22–23].

**What it gained, what it cost** · The complete 2026 k-vertex cut method closed 73 previously open instances within the one-hour budget [S089 pp. 22–23, 29]. The compact competitor still won at k = 5 [S089 pp. 22, 28].

**Pitfalls and interactions** · *Co-signed.* Disaggregating identical blocks can restore the symmetry that aggregation removed [S077 pp. 22, 27–28]. A relaxed dominance test in path pricing can depend on retaining every arc that can occur on a feasible path [S085 pp. 18–19, 38].

**Test it** · In [Compact model first](../SKILL.md#method-1-compact-model-first-decomposition-as-a-measured-bet), compare the formulation with its compact competitor by problem parameter [S050 preprint pp. 11, 13–14, 28]. In [Adversarial, identical-conditions evaluation](../SKILL.md#method-3-adversarial-identical-conditions-evaluation-with-the-claim-sized-to-the-measurement), isolate a single component with a variant matching the competitor's choice [S089 p. 24].

**Not in the record** · A general certificate that every integral aggregate disaggregates is not in his public record.

### 5.2 Limit the work per strong branching candidate

**What and when** · *Co-signed.* The SCIP 8.0 report describes a staged branching evaluation for branch-and-price in 2021 [S006 pp. 72–74].

**Build it**

1. Screen candidates by reoptimizing the restricted master only [S006 pp. 72–74]. In GCG 3.5 this is phase 1, after a phase 0 that filters by a cheap score such as pseudocosts [S006 p. 72].
2. Spend column generation only on the shortlist. GCG 3.5 scores the remaining candidates by strong branching with column generation (phase 2), and its report leaves partial or heuristic pricing there out of scope [S006 p. 72]. The 2026 book reports another second phase, from Pecin et al. (2017b): column and cut generation with heuristic pricing only [S077 p. 58].
3. Track the phase 2 score of the phase 0 heuristic's choice. Stop strong branching after that score reaches the required fraction of the selected score for the prescribed number of consecutive nodes [S006 pp. 72–74].
4. Keep rule variants in one implementation and expose the choices as parameter settings [S006 pp. 73, 113–114].

**What it gained, what it cost** · The report compares ten selection heuristics as settings on 73 instances [S006 pp. 70, 73, 113–114].

**Pitfalls and interactions** · *Inferred.* A candidate score after heuristic pricing should stay separate from the dual bound used to close a child, because heuristic pricing does not certify the pricing minimum [S060 p. 20].

**Test it** · In [Enumerate small, then explain or automate](../SKILL.md#method-2-enumerate-small-then-explain-or-automate), compare the cheaper rule and the staged variants as different settings of one implementation on the same instances [S006 pp. 72–74, 113–114].

**Not in the record** · A universally profitable shortlist length or agreement window is not in his public record.

<a id="cuts"></a>

### 5.3 Decide what a cut costs the pricing algorithm

**What and when** · *Co-signed.* The 2014 cut packing study carries clique-cut duals on hyperedges of the minimum-cut problem [S065 p. 5]. The 2026 book describes staged cut strengthening and rollback [S077 pp. 57–58, 83].

**Build it**

1. Check whether the reformulated relaxation contains a point that could violate the proposed inequality [S077 pp. 11–12].
2. In the cut-packing example, represent the dual contributions of clique cuts by hyperedges [S065 p. 5]. Check any change in resources or dominance for a path pricer [S085 p. 38].
3. When strengthening would make the cut non-robust, separate the weak robust form first and lift only for a remaining violation [S077 pp. 57–58, 83]. Roll back cuts when pricing exceeds the label-count threshold [S077 pp. 57–58, 83].
4. For the reverse direction, use a pricing optimum to form a reduced-cost inequality valid for the convexified set [S068 pp. 7–8]. Also consider cuts separated at the root node of a branch-and-cut pricer, valid for the same set, and the original objective cut at the master LP optimum [S068 pp. 7–8]. *Inferred.* A cut from deeper in the pricing tree may hold only in its subtree, so carry it over only with a proof that it is valid for the whole set.

**What it gained, what it cost** · *Practice.* Problem-specific clique inequalities had the largest ablation effect in the 2016 graph cut packing study [S073 p. 13].

**Pitfalls and interactions** · Classical Benders cuts directed at redundant columns gave limited benefit on classical problems in the 2021 study, including null results on textbook classes [S074 manuscript pp. 2, 23–25]. *Practice.* Under temporal decompositions of lot sizing and unit commitment they closed more of the root gap than GCG's default on all four test sets, on average by 3 to 6 percentage points on three but by only 0.07 on the fourth (unit commitment with 12-period horizons), and shortened the mean solution time on the same three; the root LP took longer on all four, and the fourth set became slower [S074 manuscript pp. 28–30]. The means of the two unit-commitment sets rest on few of the 42 instances in each: 10 at the root, and 6 and 8 for the full solve [S074 manuscript pp. 27–28, 30]. The authors find these cuts most useful with many subproblems, where fixing one block makes others infeasible [S074 manuscript p. 29].

**Test it** · In [Adversarial, identical-conditions evaluation](../SKILL.md#method-3-adversarial-identical-conditions-evaluation-with-the-claim-sized-to-the-measurement), vary the number of subproblems on the same instances. Check the proposed mechanism by asking whether fewer subproblems produce fewer cuts and a smaller gain [S074 manuscript pp. 24–26, 29].

**Not in the record** · A portable label-count limit for reversing cut additions is not in his public record.

<a id="certificates"></a>

## 6. A separate bound for a delivered heuristic

### 6.1 Build a certificate under the operator's rules

**What and when** · *Practice.* In the 2011 coil-coating study, a branch-and-price relaxation in SCIP provided a bound for the schedule produced by a genetic algorithm [S035 pp. 11–15].

**Build it**

1. Match the plant's objective, makespan, and distinguish the 180-second planning requirement from the work of computing a bound [S035 pp. 1–3, 11, 15].
2. For the 2009 formulation, cost each block of consecutive items exactly, keep local costs across blocks and state the first-in, first-out (FIFO) tank rule as a condition on the lower bound [D002 pp. 21–23].
3. In the 2011 formulation restrict how far back costs depend on the sequence, initialize the master with columns from the heuristic and use enumeration for pricing in the relaxation [S035 pp. 13–14].
4. Put the bound, the feasible value and any proved optimum on the same instance row, as in the earlier geometric optimization experiments [S030 arXiv pp. 10–11].

**What it gained, what it cost** · The 2009 work reported gaps of about 4–15% on nine instances [D002 pp. 25–26]. The 2011 study reported over 13% average makespan reduction against the planners and a guarantee within 10% of the FIFO-restricted optimum on short-term instances [S035 pp. 15–17].

**Pitfalls and interactions** · The lower-bound implementation was expensive and its computation times were omitted [S035 p. 15]. *Inferred.* The production schedule's turnaround cannot establish that the bound was available within the same deadline [S035 pp. 11, 15].

**Test it** · In [Certify what you deliver](../SKILL.md#method-5-certify-what-you-deliver-an-exact-relaxation-bounds-the-heuristic), check the comparison again with the exact FIFO condition and the short-term horizon attached to each gap [S035 pp. 13–14, 16–17].

**Not in the record** · A bound for unrestricted tank policies from this FIFO experiment is not in his public record.

<a id="symptoms"></a>

## 7. Symptom → first move

The symptoms are paraphrases. Measurements are *inferred* checks on the mechanism in the last two columns. The moves are *co-signed* or *practice* unless marked *stated*.

| Symptom (in a developer's words) | Likely component | First measurement | His documented move | Evidence |
|---|---|---|---|---|
| We beat the compact LP yet lose at the root | Reformulation | Compact bound after solver cuts | Compare the reformulation directly with that root | [S026 p. 7] |
| The obvious planning split performs poorly | Detection | Its rank against alternative decompositions | Test the supplied partition alongside the others | [S042 pp. 10, 12, 17–18] |
| Automatic selection misses a strong candidate | Ranking | Chosen versus best observed bound | Report both choices on the same instances | [S015 preprint pp. 22, 24, 30] |
| Decomposition saves memory but runs longer | Model size | Memory and elapsed time together | Report the trade-off explicitly | [S078 p. 8] |
| My pricing model is another large MIP | Nested pricing | Route and quantity decisions in the pricing model | Separate route labelling from inner column generation for quantities | [S029 pp. 3–6, 12] |
| My starting RMP is infeasible | Feasibility | Ray from the infeasible master | Run Farkas pricing at zero objective costs | [S060 pp. 10–11] |
| Tiny negative costs keep the loop alive | Tolerances | Reduced-cost comparison against zero | *Stated.* Use an explicit tolerance | [S008 manuscript p. 13] |
| Pricing returns many similar columns | Selection | Complementarity among returned columns | Select for diversity as well as reduced cost | [S060 pp. 15–16, 41–42] |
| The DP spends time on unpromising labels | Pricing DP | Label cost less all positive duals still collectible | *Stated.* Fathom against the better of zero and the incumbent pricing cost | [S033 report pp. 2–4] |
| The last pricing calls barely move the bound | Stopping | Rounded upper and lower bounds under integer costs | *Stated.* Check rounded equality or branch early with the parent's valid bound | [S008 manuscript pp. 3, 6] |
| The boxed optimum still uses auxiliary variables | Stabilization | Nonzero auxiliary box variables | Check that these variables vanish before accepting λ | [S088 pp. 39, 43] |
| The smoothed dual finds a useless column | Smoothing | Reduced cost at the actual RMP dual | Recheck profitability before insertion | [S088 pp. 55–56] |
| Aggregate x is integral but λ is fractional | Aggregation | Whether the solution disaggregates | Branch on aggregates with a certificate and Ryan–Foster fallback | [S050 preprint pp. 4–6, 22–23] |
| The cheap choice repeatedly scores close to the selected one | Branch selection | Consecutive nodes meeting the phase 2 score fraction | Stop strong branching at the configured count | [S006 pp. 72–74] |
| New cuts make the label count explode | Separation | Label count after strengthening | Roll back cuts when the limit is exceeded | [S077 pp. 57–58, 83] |
| A reported optimum changed on rerun | Numerics | Solver optimality tolerance | Identify the tolerance effect and publish the correction | [S041 manuscript p. 14] |

<a id="performance"></a>

## 8. How the performance work is organised

- **Pick the next component from a measured cost.** *Co-signed.* Record iterations, nodes, master time and pricing time [S077 pp. 52–53]. *Practice.* In the unreviewed 2026 Benders work the team reported the time split after each change, assigned each variant a predecessor and charged failures [S075 pp. 22–23].
- **Name the failure case.** *Stated.* The 2012 status report counts failure to outperform the general solver on the targeted decomposable instances as a failure of the approach [S070 pp. 5, 7]. *Practice.* The cut packing work paired real graphs with edited and random graphs of matching size [S065 pp. 7–8].
- **Make the alternative competitive.** *Practice.* In the station-location study the compact arc model in Gurobi received the tailored method's heuristic and cuts [S115 pp. 17, 22]. In the 2026 k-vertex cut preprint the authors reran competitors with one thread and an hour, explained discrepancies with published counts and listed instances lost to other methods [S089 pp. 22–23, 27–29, 42].
- **Expose interactions.** *Practice.* For a pair of features compare each switched off separately, both off and both on, alongside the best observed setting per instance [S016 p. 4]. Keep a comparison without the acceleration in every table when attributing a gain to a subproblem solver [S076 pp. 28, 30].
- **Give the comparison its denominator.** *Practice.* The 2015 resource-leveling study used a 5% noise threshold on shared machines and reported means with counts on commonly solved cases [S026 pp. 6, 8–9]. The earlier scheduling study used shifts of 10 for time and 100 for nodes to reduce the weight of very easy cases [S016 p. 4].
- **Separate selection from evaluation.** *Practice.* The 2026 grid study used 31 instances for tuning and 130 for benchmarking [S075 p. 22]. *Co-signed.* The SCIP suite reports include protocols requiring success across seeds or permutations [S013 pp. 14, 70–71]. *Inferred.* Treat a promising result on a selected class as a reason to run the broader comparison before making the feature a default [S019 pp. 4–7, 13, 19–21]. *Co-signed.* The SCIP 6.0 and 8.0 reports count repeated runs in another way: every instance–seed pair is one observation, and success across all seeds is not asked for [S005 p. 13; S006 p. 4]. The 2023 SCIP account counts the same way [S014 arXiv p. 4].

## 9. What did not work

- *Practice.* Uniform random sampling of reformulations was rejected in the 2018 study because the required sample without structural information would be too large [S058 p. 6].
- *Practice.* Counting linking variables or coupling constraints, integers per block and the gradient angle did not give consistent quality measures in the 2011 investigation [S032 manuscript p. 8].
- *Co-signed.* The 2021 suite report records a decomposition heuristic without a general gain on MIPLIB 2017 [S006 pp. 15, 82].
- *Practice.* In the 2016 MINLP study the available dual bounds were too weak to give useful information about the heuristic's quality [S025 preprint p. 21].
- *Practice.* In the 2012 timetabling study, four small tests ended within 6%, while five ITC2007 competition instances with extensions retained gaps of 70–99% after an hour [S010 p. 14].

## 10. Limits of this playbook

- The [card key](research/09-evidence-ledger.md#card-key) identifies the versions used. Page references to the encyclopedia entries and the IPCO study refer to manuscripts. Journal versions of the cited automatic reformulation, hypergraph separator and redundant-column studies were not compared here.
- *Co-signed.* The SCIP suite report credits the GCG developers individually [S019 pp. 39–40]. This playbook makes no attribution of group implementation details to Lübbecke personally.
- The 2026 k-vertex cut, station-location and Benders studies are treated as unreviewed preprints. Numerical examples belong to the reported experiments and versions. No new solver benchmarks were run for this guide.
- Closed solver internals, current proprietary defaults and commercial test sets are outside the evidence. No patent claims, vendor webinar results or automatic captions are used here.
