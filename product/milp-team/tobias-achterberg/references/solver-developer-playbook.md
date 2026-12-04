# Tobias Achterberg · Solver developer playbook

> 2026-12-04 · Solver-developer pilot after T4. [Source inventory](research/09-evidence-ledger.md#card-key) · 13 research papers/reports including the thesis, nine recordings, two patents, four decks. Locators give file pages or elapsed time.
>
> *Stated* means Achterberg’s account, *co-signed* joint authorship, *team* vendor reporting, *patent* a claimed design, *caption* unchecked automatic captions. Vendor measurements include internal and public inputs. [H003 pp. 25–26] [T005 9:11–10:53] [T005 47:27–49:11]

## How to use this playbook

- Start with a component or the [symptom table](#symptoms).
- Check the solver, year, inputs and failure paths before implementing a step.
- Match benchmark populations, baselines and endpoints before comparing gains.
- **Test it** gives *inferred* experiments using the [skill methods](../SKILL.md). Check **Not in the record** before choosing defaults.

## 1. Presolve and probing

### 1.1 Find row pairs for cancellation

**What and when** — *Co-signed.* Gurobi 5.6.3 multi-row presolve, 2014. [D030 pp. 4–7, 10]

**Build it**

1. Hash support, then max-norm-normalized coefficients, orienting the smallest-index coefficient positively. [D030 p. 5]
2. Lexicographically sort crowded bins and compare neighbors. Mask singleton columns and mark their rows to detect near parallels. [D030 pp. 5–6]
3. Require an equation q. Test s·A[q,S] = A[r,S] on cancellation columns S (corrected scaling). Replace r by r−sq, subtracting s times q’s RHS from each finite side. [D030 pp. 6–7] [R021 p. 32]
4. Cap candidate work to contain quadratic search. Reject |s| > 1,000 for numerical stability. [D030 p. 7]

**What it gained, what it cost** — 2,974 public/commercial models, 10,000 s cap. Bracket by slower run when either solves. [D030 pp. 10–12]

| Gurobi 5.6.3 change | Shift-one geometric mean time, ≥10 s, versus default | Evidence |
|---|---|---|
| All multi-row reductions off | 31% longer, 37 additional models unsolved overall | [D030 pp. 11–12] |
| Disable parallel-row handling | 2% longer | [D030 p. 13] |
| Cancellation off | 5% longer, 11 additional models unsolved overall | [D030 p. 13] |
| Enable dependent-row detection | 5% longer, with larger trees | [D030 pp. 12–13] |

**Pitfalls and interactions** — On the ≥1,000 s bracket the off/default time ratios reverse for parallel rows (0.97) and cancellation (0.99). [D030 p. 13] Retaining dependent rows may give separators useful starting inequalities. [R021 p. 28]

**Test it** — *Inferred.* *Knock-out from the default, read in brackets*. The published knock-outs classify runs as affected when total simplex iterations change [D030 pp. 11–13]. Use that criterion in your runs.

### 1.2 Budget propagation and probing

**What and when** — *Co-signed.* Gurobi 6.5 (2016) budgets propagation and probing by phase. [R021 pp. 4, 11, 49, 66]

**Build it**

1. Visit each row once per pass. Accept a continuous bound change of at least 1,000 feasibility tolerances with new absolute bound below 100 million. [R021 p. 11]
2. Rank root binary probes by directly implied fixings. Budget touched nonzeros by model size, scaling effort by 0.01–100 with observed reductions. [R021 p. 49] *Stated.* If probing x=0 and x=1 gives y ≤ u₀ and y ≤ u₁, return y ≤ max(u₀,u₁). [H002 p. 19]
3. *Co-signed.* Collect lifting candidates in parallel and apply them sequentially using the clique score in 6.5. [R021 pp. 49, 51–53] At nodes, try fractional probes when cutoff fraction s ≥ 2w, where w is probing’s work share. Include integral candidates if w < 0.005 or s ≥ 10w. [R021 p. 66]
4. *Stated.* The 2007 SCIP probe loop stopped after 2,000 useless or 100 totally useless probes and interrupted after 50 fixings. [D004 p. 171]

**What it gained, what it cost** — Probing off cost 17% at ≥10 s (3,600 s cap). [R021 pp. 4–6, 53] Extra global tree probing was time-neutral, with 36 default timeouts versus 14 without. [R021 p. 65]

**Pitfalls and interactions** — Two linear equations, x₁ − ax₂ = 0 and ax₁ − x₂ = 0 with 0 < a < 1, can tighten bounds indefinitely. [R021 p. 11]

**Test it** — *Inferred.* *A proxy is not a payoff — split the time, then budget*. The study budgets root probing in touched nonzeros, uses implied fixings and local cutoffs to guide probing, and leaves sub-MIP presolve active in master-solve knock-outs [R021 pp. 5, 49, 65–67]. Count touches, fixings and cutoffs. Keep sub-MIP presolve active.

### 1.3 Merge packing cliques

**What and when** — *Team.* Gurobi’s 2022 deck builds binary-literal adjacency from shared packing constraints. [H001 pp. 49–54]

**Build it**

1. Seed from a packing row. Mark cliques incident to the newest vertex, filter candidates by marked membership and process 32 starts together with bit operations. [H001 pp. 49–52]
2. Add the largest set of remaining candidates sharing a clique, replace the seed row by the enlarged inequality and discard contained rows. Limit clique-cover counting to the first ten candidates. [H001 pp. 49–52]
3. Store explicit adjacency in one direction per edge for the path limited to rows of length ≤100. For weighted separation, grow on positive LP support by total LP value, then extend with zero-valued literals. [H001 pp. 53–54]

**What it gained, what it cost** — Length-two accesses fell from three average column lengths to one. Nearly 3× faster for this operation, test set unspecified. [H001 p. 53]

**Pitfalls and interactions** — A 50,000-variable row implies over a billion edges. Four million rows on 6,800 variables stress clique-cover counting. [H001 pp. 49–52]

**Test it** — *Inferred.* *Instrument first*. For length-two rows, the deck reports that accesses fell from three average column lengths to one [H001 pp. 51–54]. Measure accesses by row length and total solve time.

**Not in the record** — End-to-end timing by storage path. [H001 pp. 51–54]

### 1.4 Screen substitutions and target bound-tightening LPs

**What and when** — *Co-signed.* Gurobi 6.5 (2016) screened implied-free substitutions for numerical stability and fill. [R021 pp. 20, 25–26]

**Build it**

1. Use an equation to eliminate a variable whose bounds are implied. Require a pivot magnitude at least 0.01 of the row or column maximum and small estimated fill-in. Higher numerical focus raises the pivot test to 0.5 or 0.9. [R021 pp. 25–26]
2. *Team, caption.* Gurobi 10.0 (2022) minimized/maximized variables controlling big-M coefficients, including ReLU variable-upper-bound rows. [T007 21:32–24:23] *Stated, caption.* With Bonami, recover network layers by matrix-block clustering and tighten forward and backward. [T002 59:56–1:01:25]

**What it gained, what it cost** — *Co-signed.* Disabling the aggregator cost 42% in time on the 6.5 ≥10 s bracket. Disable it on numerically difficult models. [R021 pp. 20, 25–26] *Team, caption.* 10.0 reported modest MILP gains. The 14% overall and 33% above 100 s concern internal nonconvex MIQCPs. [T007 21:32–24:23]

**Test it** — *Inferred.* *Instrument first*. Substitution screens use pivot size and estimated fill [R021 p. 25]. Bound tightening solves min/max LPs for variables that determine big-M coefficients [T007 21:32–24:23]. Track fill, numerical failures, tightening LP work and bound changes.

**Not in the record** — Layer-clustering criteria and tightening LP budgets. [T002 59:56–1:01:25] [T007 21:32–24:23]

## 2. Root LP and reoptimization

### 2.1 Transport a simplex start through presolve

**What and when** — *Team, caption.* Gurobi 9.5 (2021) combined a simplex start with presolve. [T006 17:24–21:08]

**Build it**

1. With a start, `LPWarmStart=1` bypasses presolve and prefers the supplied basis. Setting 0 ignores the start. [T006 17:24–21:08]
2. With setting 2 and only a basis, obtain primal and dual vectors at zero simplex iterations, then map through presolve. [T006 19:45–21:08]
3. Transform supplied vectors directly. Rebuild the reduced basis with a crossover-like step. [T006 17:24–21:08]

**Pitfalls and interactions** — In 11.0, automatic requests a basic optimum. `SolutionTarget=1` accepts an optimal primal-dual pair, allowing crossover and unfolding to be skipped. On internal LPs with that target, 11.0 improved over 10.0 by 23% overall and 46% at ≥100 s in either release. [T008 2:57–5:34]

**Test it** — *Inferred.* *A proxy is not a payoff — split the time, then budget*. Gurobi 9.5 builds a reduced basis from presolved start vectors with a crossover-like step [T006 17:24–21:08]. Include basis recovery when comparing starts.

**Not in the record** — Basis reconstruction internals. [T006 19:45–21:08]

### 2.2 Share preprocessing before racing LP kernels

**What and when** — *Team, caption.* Gurobi 10.0 (2022) eliminated preprocessing duplicated across 9.5 LP workers. [T007 7:07–11:08]

**Build it**

1. Track dualization, presolve, folding and second presolve for original-basis recovery. [T007 7:07–11:08]
2. Transform once, retain one intermediate copy and race the kernels. Tune shared choices for both simplex and barrier. [T007 7:07–11:08]

**What it gained, what it cost** — Concurrent LP time improved 10% overall and 25% on internal LPs taking ≥100 s in either release. [T007 1:51–2:56]

**Pitfalls and interactions** — In 11.0 custom concurrent environments still preprocess separately. [T008 5:49–7:30]

**Test it** — *Inferred.* *Instrument first*. Gurobi 10.0 shares preprocessing before the kernels race and reverses the transformations for recovery [T007 7:07–11:08]. Time preprocessing, kernels and recovery separately, and measure peak memory.

**Not in the record** — Memory saving by kernel. [T007 7:07–11:08]

### 2.3 Locate the expensive LP operation

**What and when** — *Team.* Gurobi’s 2022 deck separates barrier factor growth from dual-simplex ratio-test work. [H001 pp. 5–8, 28–29]

**Build it**

1. Compare barrier factor nonzeros and iterations. One LP solved in 193.9 s (69.62 million, 102 iterations). A smaller input timed out at 10,000 s (3.818 billion, 19 iterations). [H001 pp. 5–8]
2. Budget flips by the leaving variable’s remaining infeasibility. Charge candidate flips and pivot at the critical ratio where this budget runs out. [H001 pp. 28–29]

**What it gained, what it cost** — Sorting instead of median selection cost 8.0% overall, 16.6% at ≥10 s. Set/build unspecified. [H001 p. 29]

**Test it** — *Inferred.* *Instrument first*. Sorting in place of median selection in the dual-simplex ratio test cost 8.0% overall in the deck’s comparison [H001 pp. 28–29]. Profile pricing and ratio testing separately before changing selection.

## 3. Cutting planes and selection

### 3.1 Select and retain LP cuts

**What and when** — *Stated.* SCIP 0.90f cut selection (2009). [D010 pp. 17–20]

**Build it**

1. Weight efficacy, objective parallelism and orthogonality to admitted cuts by 1, 0.1 and 1. [D010 p. 19]
2. Admit greedily, updating orthogonality. Drop candidates below 0.01 efficacy or 0.5 orthogonality. [D010 p. 19]
3. The 2007 thesis allowed 2,000 admissions per root round and 100 elsewhere. [D004 pp. 62–63] *Team, caption.* Gurobi 10.0 deactivated inactive cuts in diving-node LPs, with possible reactivation. [T007 11:08–12:37]

**What it gained, what it cost** — Orthogonality improved weighted time by 22% despite 8% more nodes in SCIP’s ten-set, 3,600 s study. Both admitting every cut and taking only the deepest lost. [D010 pp. 17, 19–20]

**Pitfalls and interactions** — *Stated, caption.* A cut’s contribution can depend on other cuts present. [T001 52:31–54:08] *Co-signed.* SCIP’s later RLT candidates first competed within their family, then against all cuts. [D023 p. 14]

**Test it** — *Inferred.* *Knock-out from the default, read in brackets*. SCIP studied orthogonality in cut admission [D010 pp. 19–20]. Gurobi 10.0 deactivated inactive cuts in diving-node LPs [T007 11:08–12:37]. Fix generators and vary admission and retention separately. Measure admitted and active rows, LP work and total time.

**Not in the record** — The diving-cut reactivation trigger is unclear in the captions. [T007 11:08–12:37]

### 3.2 Filter cuts against two optima

**What and when** — *Patent.* Achterberg’s 2013 IBM grant filters cuts against two optima of the same relaxation. [D031 pp. 1, 10–11, 14]

**Build it**

1. Save the original optimal basis. Separate at its LP point and seek a second optimum. Add cuts violated at both and re-solve, ending the loop when none survives. [D031 pp. 5, 10–11]
2. Fix nonzero-reduced-cost columns and slacks at optimal bounds, zero the objective, presolve and copy back fixings. Fix original nonbasics with clique propagation until ≤0.5N+10,000 columns remain unfixed (N original columns). Constants here describe the embodiment. [D031 pp. 6, 11]
3. In cost-change rounds steer integers toward bounds. Sample width-one integers (0.20), soft-fixing by objective coefficient +1,000 for a lower target or −1,000 for an upper. Use dual simplex first, then primal simplex after cost changes. [D031 pp. 11–13]
4. Sample prior soft targets (0.50). Hard-fix to the target if within 10⁻⁵, otherwise to the opposite finite bound. Propagate one level via literal-to-clique and reverse lists. Cap new fixings near 5% per round, refreshing presolve at 1% of the population unfixed at setup or last presolve. After bound changes skip objective installation and use dual simplex. [D031 pp. 11–14]
5. Save the basis with the most integers at bounds. On auxiliary failure, all integers at bounds or five unimproved rounds, convert the best saved basis to a primal-feasible original-LP basis. Run primal simplex. Restore the original optimum if this final solve fails or reaches its example 2,000-iteration cap. [D031 pp. 12–14]

**What it gained, what it cost** — Extra LP work buys a stricter filter. Comparative timings unspecified. [D031 pp. 8, 10–14]

**Pitfalls and interactions** — Recursive clique propagation or clash detection reportedly worsened final bases. The printed interior objective formula lacks an operator. [D031 pp. 11–12]

**Test it** — *Inferred.* *A proxy is not a payoff — split the time, then budget*. The patented loop stops when no cut survives the two-point filter and restores the original optimum if the final LP solve fails or hits its iteration cap [D031 pp. 10–14]. Count survivors, auxiliary pivots and restorations, and measure MIP time.

**Not in the record** — Basis conversion internals, violation tolerance and shipment. [D031 pp. 10–16]

### 3.3 Gate flow separation on network fit

**What and when** — *Co-signed.* Achterberg and Raack recovered multi-commodity networks in SCIP and CPLEX (2010). [D011 pp. 9–11, 21, 29]

**Build it**

1. Screen flow rows for density (node degree ≤10% of arcs), then score by signs, unit coefficients, variable types and equality status. For each column count entries equal to +1 and to −1 separately for the fit test. [D011 pp. 14–15]
2. Create an arc only if over one third of the capacity row’s flows are unassigned. Match commodity rows by arc patterns and vote on endpoints. Remove arcs above 0.5 inconsistency and skip separation above 0.02 mean inconsistency. [D011 pp. 11, 16–20]
3. Examine singleton shores and connected cuts on a five-cluster graph. Weight tight demand-flow rows and incoming capacity rows with slack ≤0.1. Derive multipliers from integer capacity coefficients, merging ratios below 1.001. Try up to 20 before the mixed flow-cutset fallback. [D011 pp. 23–26]
4. Send the weighted aggregate and multiplier choices to the host complemented-MIR routine for substitution, complementation, scaling and rounding. Invoke this separator each root separation round in the benchmark. [D011 pp. 3, 23–25, 29]

**What it gained, what it cost** — CPLEX 12.1, one-hour limit. The combined general-MIP sets included public models and 1,266 easy internal instances. A violated cut was produced on 129 of 1,388. Time fell 17.9% on the 129, 2% across all 1,388 and 36% on the 42 affected ≥100 s models. [D011 pp. 29, 32–34]

**Pitfalls and interactions** — MIR validity follows from the source rows even with a mistaken network. Inconsistent networks can yield dense, unstable cuts. Two of three affected SCIP Mittelmann instances lost. [D011 pp. 30, 34–35]

**Test it** — *Inferred.* *The do-no-harm default gate*. The study reports results separately for runs where the separator found a violated cut and runs where it found none [D011 pp. 21–23, 29, 34–35]. Validate recovered networks across presolve and split times by violated-cut production.

### 3.4 Reuse MIR aggregates for mixing-path separation

**What and when** — *Stated.* The 2017 tutorial starts MIR from one row. [H002 pp. 36–38] *Team, caption.* Gurobi 11.0 (2023) reused MIR aggregates for Christophel’s mixing-path separator. [T008 8:36–10:42]

**Build it**

1. Complement near upper bounds, try coefficient scales with factors 1, 2, 4 and 8, then vary complements around the best result. On failure with budget left, aggregate away an interior continuous variable and retry. [H002 pp. 36–38]
2. *Team, caption.* Pass existing aggregates to mixing-path separation. Controls were −1 automatic, 0 off, 1 root only and 2 more aggressive including local nodes. [T008 8:36–10:42]

**What it gained, what it cost** — About 1.2% faster on harder internal 11.0 models (≥100 s in either release). [T008 7:30–11:51]

**Pitfalls and interactions** — A separate Gurobi 13 separator took selected master-knapsack facets. The team attributed about 2.5% improvement to it on the roughly 10% of internal models affected. [T009 3:40–5:01]

**Test it** — *Inferred.* *Knock-out from the default, read in brackets*. Gurobi 11.0 reuses MIR aggregates and offers root-only and more aggressive local-node settings [T008 8:36–10:42]. Fix aggregates, vary call depth and measure admitted rows, pivots and time.

**Not in the record** — Mixing-path budget, higher-dimensional master-knapsack coefficients and integration budget. [T008 8:36–10:42] [T009 3:40–5:01]

### 3.5 Screen RLT row–factor combinations

**What and when** — *Team, caption.* Gurobi 9.0 (2019) exposed binary products recovered from linear rows to RLT and Boolean quadric separation. [T004 19:03–21:00]

**Build it**

1. *Co-signed.* In the 2025 SCIP study, require a finite bound for each bound factor. Index product partners sparsely with pair lookup by hash. Mark rows with direction bits where substitution can increase violation. [D023 pp. 4, 9–11]
2. Allow 20 unknown products per combination. Separate every tenth node, with ten rounds at root and one elsewhere. [D023 p. 13]

**What it gained, what it cost** — *Co-signed.* SCIP dd6c54a9d7 retained 195 of 666 MILPs with detected products, including permuted runs under a one-hour cap. Enabling implicit RLT cost 3% time on Clean runs and saved 21% at ≥1,000 s. With separation active, marking reduced its mean time share from 54.6% to 2.8% and solved 110 additional runs. [D023 pp. 13–15, 17–18]

**Pitfalls and interactions** — Projection gives the same violation test when the LP point satisfies McCormick inequalities. Otherwise ignore product violations involving at-bound variables and prioritize McCormick cuts. A filtered cut might have helped later. [D023 pp. 11–13, 20]

**Test it** — *Inferred.* *Knock-out from the default, read in brackets*. These MILPs have no explicit products [D023 pp. 13–18]. Compare detected-product separation with off, then marking on/off with separation fixed. Compare explicit-only with explicit-plus-implicit on models containing explicit products.

**Not in the record** — The study gives no rule for predicting when to enable implicit products. [D023 pp. 16, 22] In retrospect, tr12-30 gained and csched lost. [D023 p. 16]

### 3.6 Bound work on binary knapsacks and cover lifting

**What and when** — *Team.* The 2022 Gurobi deck strengthens positive binary knapsack rows and lifts cover cuts. [H001 pp. 55–58]

**Build it**

1. For a₀x₀ + Σaⱼxⱼ ≤ b, find the greatest attainable activities α⁰ and α¹ of the other terms at capacities b and b−a₀. Increase a₀ by b−a₀−α¹. Then reduce b by d=b−α⁰ and replace the updated a₀ by max(0,a₀−d). [H001 pp. 55–57]
2. Use exhaustive dynamic programming through ten variables. On longer rows handle special cases and abort if more than 64 distinct values are needed. [H001 pp. 55–57]
3. Partition by LP values zero, one and fractional. Greedily cover the residual capacity after subtracting the one-valued weights. If |C|·n ≤ 10⁹, up-lift fractional nonmembers, down-lift one-valued variables, then up-lift zero-valued variables. [H001 p. 58]

**Test it** — *Inferred.* *Instrument first*. The deck aborts longer-row strengthening if it needs more than 64 distinct DP values and skips cover lifting if cover size times row length exceeds 10⁹ [H001 pp. 55–58]. Count the two early exits separately.

## 4. Branching

### 4.1 Budget reliability and hybrid branching

**What and when** — *Co-signed,* SIP (2004) tested directional reliability. [R002 pp. 6–7] *Stated,* SCIP (2007) budgeted trials. [D004 pp. 78–80] *Team, caption,* Gurobi 10.0 (2022) retuned probes. [T007 12:51–15:28]

**Build it**

1. *Co-signed.* In SIP, scan by descending pseudocost score. Probe when min(down count, up count) falls below threshold, updating histories and score. Count score updates without improvement, reset on a new best and stop at the look-ahead limit. [R002 pp. 4, 6–7, 12]
2. *Stated.* Thesis SCIP capped candidates at 100, look-ahead at eight and trial iterations at twice the running mean LP iterations, clipped to [10,500]. Budget half the LP iterations plus 100,000. Reduce reliability linearly from eight to one, then to zero on budget exhaustion. [D004 pp. 78–80]
3. For weak objective signals, score directional gains by max(q⁻,10⁻⁶)·max(q⁺,10⁻⁶). For the hybrid, divide each signal by its running average and map x to x/(1+x) before weighting. Zero inference, conflict and cutoff weights recover reliability branching. [D004 pp. 76, 81–84]
4. *Team, caption.* In 10.0 skip symmetric candidates already tried. Equal gains follow for completed symmetric trials, while pivot-limited probes may truncate. Propagate bounds, cliques and SOS before each child LP and retune frequency. [T007 12:51–15:28]

**What it gained, what it cost** — *Co-signed.* On 24 SIP instances, geometric mean times were 283.4 s (pseudocost), 504.4 s (full strong), 170.5 s (reliability eight, look-ahead four). [R002 pp. 17, 19] *Stated.* SCIP’s hybrid beat strong-initialized pseudocost by 8% overall but lost 5% on fc and gained 55% on alu. [D010 pp. 17–18]

**Pitfalls and interactions** — *Stated, caption.* The 2023 interview mentions implication counts, observed LP-value history and Mark Turner’s tableau-row Gomory violation as a late choice. [T002 53:43–56:55]

**Test it** — *Inferred.* *Nest the incumbents in one parameter family and sweep it*. The thesis nests rules at reliability 0, 1 and ∞ and recovers reliability branching with zero secondary weights [D004 pp. 78–84]. The SIP study compares nodes and time across rule settings [R002 pp. 11–14]. Include zero secondary weights and both trial endpoints. Count pivots and nodes, and measure time.

**Not in the record** — Gurobi’s production weights, full ordering and retuned trial limits. [T002 53:43–56:55] [T007 13:31–15:28]

## 5. Conflict analysis and restarts

### 5.1 Preserve conflict validity across leaves

**What and when** — *Stated.* SCIP 0.79a (2005) learned clauses. [R004 pp. 11–16] *Co-signed.* Gurobi 6.5 retained the whole Farkas row. [R021 pp. 63–64]

**Build it**

1. *Stated.* In SCIP, remove local cuts from the proof LP to learn globally, or restrict the conflict to the subtree rooted at the deepest retained local cut. Reuse at another leaf only inside that scope. [R004 p. 10]
2. Hold the infeasibility ray fixed. Relax local bounds toward global bounds while the proof stays negative. Trace the remaining reasons into first/all first-unique-implication-point clauses and age out unhelpful clauses, longer ones earlier. [R004 pp. 11–16]
3. *Co-signed.* Gurobi 6.5 kept the aggregated Farkas inequality for propagation. [R021 pp. 63–64] *Team, caption.* Distinguish source-row validity from contradiction under local bounds. Workers keep private pools and consult them at later leaves. For propagation conflicts, cancel the latest implied variable with its reason row and try MIR. [T001 18:53–24:01] [T001 25:43–34:40]

**What it gained, what it cost** — *Stated.* On 29 feasible SCIP instances, geometric mean nodes fell from 29,633 to 15,441 but time rose from 257.2 to 297.8 s. Continuing cutoff LPs to optimality was expensive. On 21 ALU instances left after presolve exclusions, geometric mean time fell from 143.1 to 58.6 s. [R004 pp. 15–19]

**Pitfalls and interactions** — *Team, caption.* Gurobi omitted objective-cutoff conflicts because their rows often became dense. [T001 30:15–34:40]

**Test it** — *Inferred.* *A proxy is not a payoff — split the time, then budget*. Table 2 splits feasible-MIP time into basic processing, node switching and conflict analysis [R004 pp. 16–19]. Measure that split by instance class.

### 5.2 Match the restart trigger to the state it discards

**What and when** — *Team, caption.* Gurobi’s 2026 seminar distinguishes presolve, root and tree restarts. [T001 40:24–43:35]

**Build it**

1. After substantial presolve reductions, compact deleted indices and recompute work limits at the new size. [T001 40:24–41:18]
2. At the root, accumulate fixings from reduced costs, strong branching and probing before repeating presolve and the initial LP. [T001 41:29–42:13]
3. On rare sustained frontier growth, discard open leaves and ancestor bases. Incumbents and cuts may carry over. Verify a cut’s original validity scope before reuse. [T001 30:15–34:40] [T001 37:38–43:35]

**What it gained, what it cost** — All restarts off more than doubled geometric mean time in the Gurobi 13 test in §12. Per-site effects unspecified. [T001 43:47–44:58]

**Pitfalls and interactions** — *Stated.* Early SCIP tree restarts failed to help. The thesis root trigger was 5% of integer variables fixed. [H004 pp. 13–14] [D004 p. 174]

**Test it** — *Inferred.* *Knock-out from the default, read in brackets*. The seminar distinguishes three restart sites and reports a knock-out with all restarts off [T001 40:24–44:58]. Disable each site separately and count discarded LP and tree work.

**Not in the record** — Mechanism preserving local-cut validity across a Gurobi restart. [T001 37:38–43:35]

## 6. Primal heuristics

### 6.1 Search before the root LP

**What and when** — *Team, caption.* Gurobi 9.1 (2020) ran NoRel after presolve, before the root LP. [T005 11:14–14:21] *Stated, caption.* Rothberg wrote the first implementation. [T002 59:28–59:42]

**Build it**

1. *Team, caption.* Start with a possibly infeasible vector. Solve small parallel sub-MIPs to reduce infeasibility, then improve the feasible objective. [T005 12:38–14:21]
2. Allocate effort to successful neighborhoods, including RINS-like and randomized redundant-row searches. [T005 25:39–27:43]
3. Stop at the elapsed-time or deterministic-work budget and continue branch-and-cut. This pre-root effort supplies no dual bound. [T005 11:14–14:21]

**What it gained, what it cost** — Gu’s one-hour vendor test covered all 245 then-open public MIPLIB 2017 models. A win required roughly 1% better incumbent objective or feasibility when the other run had none. The captions give 29 default wins and 90 NoRel wins but a total of 190. The comparison counts are unconfirmed. [T005 47:27–49:11]

**Test it** — *Inferred.* *A proxy is not a payoff — split the time, then budget*. NoRel spends its budget before the root LP [T005 11:14–14:21]. Gu’s one-hour comparison used incumbent objective and whether a feasible solution was found [T005 47:27–49:11]. Include pre-root work when measuring time to first feasibility and objective at the deadline.

**Not in the record** — Per-neighborhood adaptation formula and the one-hour budget split. [T005 25:39–27:43] [T005 47:27–49:11]

### 6.2 Supply a guide before first feasibility

**What and when** — *Team.* Gurobi workshop, 2025, build unspecified. Supply infeasible guides to RINS, partition or NoRel. [H003 pp. 19–26]

**Build it**

1. Score unrounded LP iterates during the root cut loop by integer infeasibilities. Save the best, then round it. Other guides include crushed starts and rejected sub-MIP candidates. [H003 pp. 20–22]
2. For RINS, order integer variables by LP-to-guide distance, fixing matching coordinates and propagating after each fixing. On infeasibility backtrack the latest fixing once, aborting on renewed infeasibility. [H003 pp. 3–5, 19–23]
3. Solve the sufficiently reduced residual sub-MIP. Report an incumbent only on finding a feasible witness. [H003 pp. 4–5, 19–24]

**What it gained, what it cost** — Disabling infeasible targets gave these off/default time ratios on 1,658 internal models solved by some setting with maximum time >100 s (10,000 s cap). [H003 pp. 25–26]

| First feasible | 10% gap | 1% gap | Proof | Evidence |
|---|---|---|---|---|
| 1.11 | 1.08 | 1.08 | 1.05 | [H003 p. 25] |

**Pitfalls and interactions** — *Team, caption.* Dual presolve can invalidate a start. Its neighborhood can lack feasible points. [T009 6:19–8:43]

**Test it** — *Inferred.* *Knock-out from the default, read in brackets*. The count panel covers 8,509 models after exclusions, including 496 common first-feasibility failures and 2,861 common proof failures [H003 pp. 25–26]. Keep no-RINS and no-target controls distinct.

**Not in the record** — Target-pool replacement and residual-size thresholds. [H003 pp. 4–5, 22–26]

### 6.3 Choose a first-feasible baseline

**What and when** — *Co-signed.* SCIP rounding and improvement heuristics (2011). [R017 pp. 4–7]

**Build it**

1. Round toward fewer locks. On violation, choose a violation-reducing move, breaking ties by locks. Abort if none exists. Improve feasible points with Oneopt single-variable shifts in objective-impact order. [R017 pp. 4–5]
2. *Stated.* In thesis SCIP (2007), Berthold’s RENS searched around the root LP. Skip if more than half the integers are fractional or sub-MIP presolve removes less than 25% of variables. Stop at 5,000 nodes or 500 without improvement. [D004 pp. 132–133]
3. *Co-signed.* The 2005 objective feasibility pump mixes proximity with the scaled original objective. Track (rounded point, objective weight) for cycles, allowing weight difference 0.005. Cap binary-stage iterations at 10,000 and integer-stage iterations at 2,000. [R006 pp. 4–6]

**What it gained, what it cost** — The standalone pump using CPLEX 9.03 LPs found better solutions on 89 of 121 instances. On common successes, geometric mean pumping rounds rose from 17.1 to 53.4. [R006 pp. 6–9, 12]

**Test it** — *Inferred.* *Instrument first*. Table 1 reports time to first feasibility and the primal-gap integral normalized per instance by the all-heuristics-off run [R017 pp. 5–7]. Compare both measures across your heuristic settings.

## 7. Node selection and search control

### 7.1 Interleave best estimate with best bound

**What and when** — *Stated.* SCIP (2007) chooses an open leaf and a preferred child separately. [D004 pp. 87–96]

**Build it**

1. Keep bounds and estimates for open leaves. Interleave best estimate with best first at bestfreq=10. The separate weighted hybrid node selector uses ω=0.1. [D004 pp. 87–94]
2. Choose a child by root-LP preference, inference information or the thesis hybrid child score. [D004 pp. 88, 95–96]

**What it gained, what it cost** — SCIP 0.90f’s ten-set study attributes 4% to node selection and 9% to child selection, using set-weighted changes in shifted geometric mean time versus default (positive change means slower). [D010 pp. 17, 21]

**Pitfalls and interactions** — Queue overhead penalized estimate-based selection. Three alternative child rules slightly beat the thesis default. [D004 pp. 94–96]

**Test it** — *Inferred.* *Instrument first*. The thesis identifies a leaf-queue bottleneck and compares child-selection rules [D004 pp. 94–96]. Time leaf-queue operations. Hold the queue rule fixed when comparing child signals across classes.

**Not in the record** — Hybrid child formula (equation 6.2 is identified only). [D004 p. 95]

## 8. Symmetry

### 8.1 Verify and consume symmetry generators

**What and when** — *Team.* Gurobi’s 2022 deck searches a colored bipartite row-column graph. [H001 pp. 59–64]

**Build it**

1. Color rows by RHS, columns by objective and integrality, edges by coefficient. Start potential orbits by color and proven orbits at singletons. [H001 pp. 59–62]
2. Refine potential classes by neighbor hashes, branch on a nonsingleton class at a fixed point and update proven orbits from verified generators. Stop on partition agreement or work limit. [H001 pp. 59–62]
3. Relabel the smaller part on a split. Update hashes before deleting singletons. On model changes, test old generators before re-detection. [H001 pp. 63–64]
4. For generator g, if no paired variables share a row or g fixes all integer indices, aggregate xⱼ with x_g(j) and maintain equivalence classes by union-find. [H001 pp. 63–64]

**What it gained, what it cost** — *Co-signed.* Gurobi 6.5 gated local symmetry recomputation on a matching structure. Disabling its orbital fixing increased ≥10 s time by 20% and time on 392 affected models by 77%. [R021 pp. 4–6, 62–63]

**Pitfalls and interactions** — *Team.* A work limit may leave symmetries undiscovered. [H001 pp. 61–62]

**Test it** — *Inferred.* *The do-no-harm default gate*. The deck describes rechecking generators and using them for aggregation [H001 pp. 62–64]. The presolve study reports an orbital-fixing knock-out [R021 pp. 62–63]. Time verification and reductions separately for aggregation and orbital fixing.

**Not in the record** — Neither the deck timing nor the orbital-fixing knock-out isolates generator verification. [H001 pp. 62–64] [R021 pp. 62–63]

## 9. Parallel search and determinism

### 9.1 Order publication by logical work

**What and when** — *Patent.* Achterberg, Junglas and Wunderling’s 2013 IBM grant arbitrates publication by logical work. [D032 pp. 1, 7–9, 11–13]

**Build it**

1. Give each worker a stable ID and work clock. Count attempted reads and writes, using loop iterations times accesses per iteration. [D032 pp. 3, 7–8, 12]
2. When the lock is free, select the smallest queued logical time, breaking ties by worker ID. *Inferred.* Readiness is unresolved if a smaller request arrives later. [D032 pp. 7–9] *Patent.* The LP winner publishes and aborts competitors, excluding later writers. [D032 pp. 8–9, 11–13]
3. Start-heuristic workers lock to fetch jobs, compute unlocked and lock to publish feasible solutions. Abort and collect at initial-LP completion. [D032 pp. 5, 9]
4. After the initial relaxation, run cuts-off branch-and-bound beside the main root cut loop. Synchronize before the main re-solve and on helper incumbents or significant dual-bound improvements. Exchange incumbents, the better global dual bound and globally valid variable bounds. At root-loop completion abort the helper, wait and collect incumbents and the global dual bound. [D032 pp. 9–10]

**What it gained, what it cost** — To reduce main-task waits during root separation the grant proposes advancing the helper clock faster. It supplies neither a scale factor nor a timing study. [D032 pp. 9–10]

**Pitfalls and interactions** — *Team, caption.* Gurobi 9.5 (2021) exposed a whole-solve fixed-work stopping interface. [T006 24:46–29:03] The 6.5 presolve in §1.2 instead orders application after parallel discovery. [R021 pp. 51–53]

**Test it** — *Inferred.* *Instrument first*. The patent orders publication by logical time and describes advancing the helper clock faster to limit main-task waits [D032 pp. 7–10]. Repeat fixed configurations and log publisher, result, logical time and main-task waiting.

**Not in the record** — Late-request protocol and shipment. [D032 pp. 7–13]

### 9.2 Feed idle workers during ramp-up

**What and when** — *Co-signed.* ParaSCIP distributed subproblems (2010) and raced ramp-up searches (2014). [R014 pp. 5–6] [D017 TR pp. 7–11]

**Build it**

1. Broadcast the presolved instance once. Race settings and row/column permutations, restricting random branching to the top two levels. Select the largest dual bound among workers above the open-node threshold (4,000 on ds, 500 on stp3d). [R014 pp. 5–6] [D017 TR pp. 7, 10–11]
2. Redistribute the winner’s open nodes. Receivers reconstruct each subproblem by applying its bound changes to the broadcast model. Fall back to ordinary ramp-up if too few nodes are available. [R014 pp. 5–6] [D017 TR pp. 7–11]
3. Enter collection below p good nodes and exit above 1.5p (default p is half the workers). Poll after bound changes, LP solves, LP changes and incumbent updates. [D017 TR pp. 7–11]

**What it gained, what it cost** — Single-run stp3d comparisons put ramp-down at 77,490 s versus 5,193 s with racing, and speedup from 4,096 to 7,168 cores at 1.34×. [D017 TR pp. 13–14]

**Pitfalls and interactions** — Primitive-only checkpointing saves I/O but may preserve just the root. [D017 TR pp. 8–9]

**Test it** — *Inferred.* *Instrument first*. The report tabulates racing, ramp-up and ramp-down times and reports worker idle ratios [D017 TR pp. 13–15]. Measure those phases and worker idle time separately.

**Not in the record** — Run-to-run variability. [D017 TR pp. 10–18]

## 10. Numerics and special constraints

### 10.1 Recheck near-integral incumbents

**What and when** — *Team, caption.* Gurobi 9.1 (2020) addressed leakage through a near-zero binary in a big-M row. [T005 3:25–9:11]

**Build it**

1. Explicitly enable `IntegralityFocus=1`. Round all integer coordinates, recheck linear rows and branch again on near-integral variables if the candidate fails. The example uses 10⁻⁵ integrality and 10⁻⁶ linear feasibility tolerances. [T005 3:25–10:53]
2. One down branch leaves the LP point effectively unchanged. The other fixes both switches and forces zero flow. [T005 3:25–9:11]
3. Gate indicator-to-SOS1-to-big-M conversion by available bounds and `PreSOS1BigM`. Gurobi 9.5 (2021) could choose multiple-choice, incremental or logarithmic encodings with usable finite bounds, or retain native SOS handling on automatic. [T005 3:25–9:11] [T006 5:36–10:42]

**What it gained, what it cost** — On about 4,000 internal MIPs, 9.1’s rounding check cost 2% overall and 20% on 255 affected. Worst rounded violations fell from above 10 to about 0.001. [T005 9:11–10:53] On its internal SOS set the team reported 6% gain from the 9.5 encoding change and 14% above 10 s. [T006 10:23–10:42]

**Pitfalls and interactions** — Large finite bounds can still give numerical trouble. Encodings with equal relaxation values can branch differently. [T006 6:24–9:18]

**Test it** — *Inferred.* *Instrument first*. The webinar traces two down branches and checks linear-row feasibility after rounding [T005 3:25–9:11]. Record row activities before and after rounding and log fixings on each branch.

**Not in the record** — Numerical conversion cutoff. [T005 3:25–9:11]

### 10.2 Add a constraint handler

**What and when** — *Stated.* SCIP’s constraint interface (2009). [D010 pp. 7–8] Achterberg revisited the design in 2022. [H004 pp. 8, 11]

**Build it**

1. Implement the mandatory feasibility check. Record each variable’s up/down rounding locks for directions that can violate the constraint. [D010 pp. 7–8, 14]
2. Add optional presolve, propagation, separation or branching callbacks to accelerate the handler. [D010 pp. 7–8]

**Test it** — *Inferred.* *Instrument first*. SCIP requires a feasibility check and uses directional lock counts to identify moves that can violate a constraint [D010 pp. 7–8, 14]. Exercise feasibility and rounding directions before timing optional callbacks.

<a id="symptoms"></a>

## 11. Symptom → first move

First measurements are *inferred*.

| Symptom (in a developer's words) | Likely component | First measurement (*inferred*) | His documented move | Evidence |
|---|---|---|---|---|
| Presolve finds dependencies but the solve slows down | Row reduction | Tree size with the test enabled | Compare detection on/off | *Co-signed* [D030 pp. 12–13] |
| Bounds keep moving by tiny amounts | Propagation | Change per row visit | Limit rounds and require meaningful improvement | *Co-signed* [R021 p. 11] |
| One long packing row would require over a billion explicit edges | Clique merging | Implied edges per row | Traverse long-row memberships | *Team* [H001 pp. 49–54] |
| Supplying a basis bypasses useful presolve | LP start | Start type and presolve path | Transform vectors and rebuild the basis | *Team, caption* [T006 17:24–21:08] |
| Concurrent LP workers repeat the same reductions | Root LP | Preprocessing time by worker | Share transformations before racing | *Team, caption* [T007 7:07–11:08] |
| RLT spends most of the solve separating | RLT | Separation share with marking off | Mark eligible row–factor combinations | *Co-signed* [D023 pp. 10–11, 17–18] |
| Probes repeat on symmetric candidates | Branching | Previously tested representatives | Skip duplicates and propagate before pivots | *Team, caption* [T007 12:51–15:28] |
| Conflict learning halves nodes but takes longer | Conflict analysis | Basic, switching and analysis time | Identify the continued LP solves | *Stated* [R004 pp. 16–18] |
| RINS has no incumbent to start from | Primal heuristics | Fractionality across root iterates | Use an infeasible integer target | *Team* [H003 pp. 19–24] |
| Workers take too long to stop racing | Parallel search | Delay to next message poll | Poll within node processing | *Co-signed* [D017 TR pp. 9, 11] |
| A binary is nearly zero yet flow is positive | Integrality | Linear-row feasibility after rounding | Reject and branch again | *Team, caption* [T005 3:25–9:11] |
| Barrier times out on a smaller input | Factorization | Factor nonzeros and completed iterations | Inspect factor growth after presolve | *Team* [H001 pp. 5–8] |
| A node LP gives an unstable result | Numerical fallback | Status after retry | Retry other LP settings, then discard an unreliable bound and process the node without it | *Stated* [R003 p. 20] |
| Finding an irreducible infeasible subsystem takes too long | IIS computation | Estimated constraint removability | Use the size estimate to choose among three necessity tests | *Team, caption* [T009 13:33–15:28] |

*Team, caption.* The IIS estimate began as a 9.1 log field and used maximum likelihood in 10.0. Gurobi 13’s 67.8% improvement over 12 includes general MILP gains. The captions omit the test population, three primitive definitions and switching thresholds. [T009 13:33–15:28]

## 12. How the performance work is organised

- *Team, caption.* Gurobi 13, 10,000 internal models, 10,000 s cap. Against the complete solver, cuts off cost nearly 5× in geometric mean time, presolve off ~4×, random branching ~3×, all restarts off >2×. Conflicts off cost about 10%. Brackets, shift and timeout treatment unspecified. [T001 43:47–44:58]
- *Inferred.* Use removal costs to locate dependencies. Estimate a proposed improvement with its own switch against the complete solver, since cut families can depend on one another. [T001 43:47–44:58] [T001 52:31–54:08]
- *Stated, caption.* Read geometric mean time on common solves, exclusive solves per side and bounds or gaps on double timeouts. The historical version comparison charged PAR10 for timeouts. [T001 45:01–45:32] [T001 54:31–57:03]
- *Team, caption.* Gurobi’s 13 beta selected about 4,600 internal models unsolved in 100 s on its default seed. The 12-versus-13 primal-quality comparison ran for 60 s on five seeds. [T009 11:49–13:33]
- *Team, caption.* The 2020 panel described roughly 3,900 MIPs, five seeds, and a 2% gain on one seed turning into a 1% loss on another. [T003 18:23–20:58] Sample five to ten different sizes from a heavily repeated customer family. [T001 57:31–58:53]

## 13. What did not work

- *Stated, caption.* Pseudocost carryover failed across restarts in SCIP, CPLEX and Gurobi, reportedly by suppressing fresh strong-branching deductions. [T001 48:31–49:27]
- *Co-signed.* Adding CPLEX flow-cover and knapsack-cover separators to MCF aggregates failed to improve performance. [D011 p. 28]
- *Co-signed.* Fractional Euclidean GCDs caused numerical trouble and slowed presolve. The report scales by the smallest coefficient or multiplies by 600. [R021 p. 15]

## 14. Limits of this playbook

**Not in the record** refers only to these [cards](research/09-evidence-ledger.md#card-key). Thesis coverage is partial. [D004 pp. 75–96] Patents document claims and embodiments without shipment or benchmark evidence. [D031 pp. 10–16] [D032 pp. 7–13] Workshop figures come from slides. [H003 pp. 24–26] The 9.1 webinar card covers automatic captions with audio and slides unread. [T005 47:27–49:11] Closed code and unpublished data were outside scope.
