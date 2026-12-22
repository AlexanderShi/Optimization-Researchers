# Matteo Fischetti · Solver developer playbook

> 2026-12-12 · Solver development. Use this guide to build and diagnose MILP components. Use the methods in [SKILL.md](../SKILL.md) to decide which changes merit a default.
>
> Basis · 24 paper, manuscript and report cards from the existing [synthesis](research/08-deep-reading-synthesis.md), [ledger](research/09-evidence-ledger.md) and [technique catalog](technique-catalog.md). The facility-location report and paper count as two cards for one study. No talks, decks or patents. The [card key](research/09-evidence-ledger.md#card-key) identifies the version behind each file page.
>
> *Co-signed* marks joint work without assigning individual roles. *Stated* marks a sole-author account. *Practice* refers to the reported experiment. *Inferred* marks a transfer question or a proposed reading of the evidence.

## How to use this playbook

- Find the [symptom](#symptoms) or go straight to a component below.
- Read **Build it** with **Pitfalls and interactions**. Check that the same variables, solver access and termination conditions exist in your code.
- Match the denominator in **What it gained, what it cost** before setting a target. Keep a bound at the root, time to an incumbent and time to proof separate.
- Use **Test it** and the [performance checks](#performance) to design the comparison. Read **Not in the record** before choosing a production setting.

<a id="components"></a>

| Component | First decision |
|---|---|
| [Separation](#separation) | Is the attainable bound worth the separator, and which point should it see? |
| [Benders](#benders) | How many cost variables belong in the master, and when should the root give way to branching? |
| [Branching](#branching) | Which information survives a probe, a closed neighbourhood or an interrupted one? |
| [Primal heuristics](#heuristics) | Is the bottleneck finding a feasible point, rounding under a tight budget or improving the objective? |
| [Search control](#search) | Does the spread across runs justify the cost of selecting one? |

<a id="separation"></a>

## 1. Separation and LP reoptimization

### 1.1 Measure the first closure before building a fast separator

**What and when** · *Co-signed.* In the 2007 first Chvátal closure study, Fischetti and Lodi used a MIP over cut multipliers to investigate the bound obtainable from the family [S033 pp. 3–7, 9–10].

**Build it**

1. Use the fractional LP point as the separation target and the Chvátal–Gomory multipliers as the decisions in the auxiliary MIP [S033 pp. 3–7].
2. Restrict support, use complementing and put a light penalty on the multipliers in the separation model [S033 pp. 4–7].
3. Take a feasible solution to that separation MIP as a source of a cut and reserve the demand for optimality for the last round [S033 pp. 4–7].
4. Start the evaluation with a class where theory identifies the closure with the integer hull [S033 p. 8]. Record the fraction of the gap closed and the effect of the time limit on that measurement [S033 pp. 9–10].

**What it gained, what it cost** · The study measured the closure's potential and also used the exact separator to discover facets [S033 pp. 9–10, 12–13]. A separate 2007 survey describes moving expensive MIP separation to timed preprocessing ahead of a standard solver [S142 p. 10].

**Pitfalls and interactions** · *Inferred.* A limited separation run can leave the closure bound unresolved, so distinguish a partial gain at the limit from the attainable gain when deciding whether to invest [S033 pp. 9–10].

**Test it** · Use Method 6, *Ask the solver first*, for the closure experiment and its known-answer check [S033 pp. 8–10]. For a separate approximate split closure experiment, Fischetti and Salvagnin stopped after three consecutive bound gains below 10⁻³ of the initial integrality gap, with a cap of 100 iterations [D014 p. 15].

**Not in the record** · A per-node time allowance for your solver is not in his public record.

### 1.2 Test the query policy with a controlled separator

**What and when** · *Co-signed.* Fischetti and Salvagnin's 2009 yoyo manuscript separates the effect of the query point from the quality of the returned cut in an LP experiment [S174 pp. 1–8].

**Build it**

1. Hide the LP's own inequalities inside the separation routine and let it choose cuts by a fixed rule [S174 pp. 6–7].
2. Compare a query at the current LP optimum with one at the midpoint between that optimum and a core point, holding the oracle fixed within each comparison [S174 pp. 1–7].
3. Repeat for deepest, averaged and weakened cuts [S174 pp. 6–7]. Count iterations to close 90%, 95% and 99% of the gap so the last few percent remain visible [S174 pp. 7–9].
4. Repeat on real Benders cuts with the same separator in the competing loops [S174 pp. 7–8].

**What it gained, what it cost** · *Inferred.* The three gap checkpoints let you distinguish a reduction in early rounds from a shorter tail [S174 pp. 7–9].

**Pitfalls and interactions** · The 2010 disjunctive implementation used a real lift-and-project separator directly [S106 pp. 2–5]. In that implementation a heuristic feasible solution could seed the inner point, and more than three consecutive updates of the core point prompted separation of the vertex itself [S106 pp. 3–4]. The 2010 account credits Ben-Ameur and Neto for the in-out method [S106 p. 1].

**Test it** · Use Method 2, *Blame the loop, not the component*. Hold the rule for generating cuts fixed for each pair of query policies before changing the cut quality [S174 pp. 6–7].

**Not in the record** · A universal distance threshold for switching back to the LP optimum is not in his public record.

### 1.3 Reoptimize on the optimal face when Gomory rounds stall

**What and when** · *Co-signed.* In the 2010–2011 work with Balas and Zanette, the pure cutting-plane experiment kept the Gomory cut and changed the optimal vertex supplied by a black-box LP solver [S074 pp. 5–7].

**Build it**

1. Reproduce the stall in the pure loop before branching masks it [S074 p. 1]. On stein15 the plots against iteration include the bound, average cut coefficient, basis determinant, cut depth and distance between consecutive separated points [D009 pp. 7–11].
2. Inspect point motion alongside coefficient and determinant growth [D009 pp. 7–11]. On stein15 the authors link the exponential growth in basis determinant to new degenerate vertices created by the cuts themselves [S074 p. 14].
3. Keep the original optimum and select the lexicographically minimal optimal vertex [S074 pp. 5–7]. Fix nonbasic variables with nonzero reduced cost and optimize the next variable over the remaining optimal face, repeating the fixings and LP reoptimizations in lexicographic order [D009 pp. 4–5].
4. Generate the same Gomory cut at the resulting vertex [S074 pp. 5–7]. Tie the validity check to the solver's reduced-cost test with a conservative ε and integer arithmetic [S074 pp. 10–11].
5. Record maximum coefficient, condition number, determinant and the exit reason alongside the gap [S074 pp. 12–13]. The follow-up also tested dynamic ordering [D009 pp. 19–21]. In the integral-objective setting it writes the improving cutoff for incumbent value U as 2cᵀx ≤ 2U − 1, so no integer point lies on its boundary [D009 p. 15].

**What it gained, what it cost** · Pure cutting planes solved stein15, stein27 and bm23 where the textbook approach closed only a small fraction of the gap [D009 p. 3]. The lexicographic procedure can behave like enumeration [D009 p. 11]. The authors caution that it may be uncompetitive with branch-and-bound on most problems [S074 p. 2].

**Pitfalls and interactions** · Gomory mixed-integer cuts were harder to handle than Gomory fractional cuts in this work [S074 p. 25]. The authors describe an LP restart probe without reporting its results [S074 p. 16].

**Test it** · Use Method 2, *Blame the loop, not the component*. Compare the trajectories under ordinary and lexicographic reoptimization on the same example [D009 pp. 7–11]. A deliberately wrong rounding served as a diagnostic comparison in the lexicography study [S074 p. 8].

**Not in the record** · A general prescription for numerical tolerances across LP engines is not in his public record.

<a id="benders"></a>

## 2. Benders decomposition

### 2.1 Choose the master and measure the cost of rebuilding bounds

**What and when** · *Co-signed.* In the facility-location study with Ljubić and Sinnl, published in 2017, the first implementation added a separator to CPLEX 12.6 [S011 p. 11].

**Build it**

1. Project out customer allocations, keep the facility decisions y, and compare two representations of allocation cost [S011 pp. 5, 10–14]. The fat master has one cost variable per customer and the slim master has one aggregate cost variable [S011 pp. 10–14].
2. Use the structure of the customer problem to implement separation [S011 pp. 5–10]. For a continuous knapsack use the critical item to construct the cut, giving at most n distinct cuts per customer with n possible critical items [S011 pp. 6–7]. The quadratic problem has a separate exact routine justified by a monotonicity lemma and a check of the optimality conditions [S011 pp. 8–10].
3. Measure the root bound and the work that remains in the tree separately for linear and quadratic costs [S011 pp. 13–15]. In the tree the authors kept Kelley because implementing a better loop inside CPLEX was difficult and a tight root bound left few nodes in the favourable case [S011 p. 14].

**What it gained, what it cost** · The first CPLEX separator solved UFLLIB 2500-10 and 3000-100 in under 15 minutes each [S011 p. 11]. The 2015 report gives 824.76 s and 225.25 s respectively for the fuller algorithm with branching, stabilization and heuristic ingredients [S195 pp. 21–22].

**Pitfalls and interactions** · The slim LP did well on quadratic costs because the root bound was tight and little tree work remained [S011 p. 14]. On linear costs the weak root bound left many nodes, and with a single cut per Kelley call the slim model recomputed bounds poorly, favouring the fat master [S011 p. 14].

**Test it** · Use Method 1, *Thin the model out before strengthening it*. Keep each cost class visible when choosing between aggregate and per-customer costs [S011 pp. 13–15]. For a new split, the 2026 time-window assignment TSP study gives a screening order of monolithic CPLEX, built-in Benders and finally a problem-specific implementation in callbacks [S144 pp. 4–8, 12].

**Not in the record** · A cost-independent rule for how many customer groups to aggregate is not in his public record.

### 2.2 Stabilize the root, test validity and decide when to branch

**What and when** · *Co-signed.* The 2017 facility-location implementation compared Kelley, perturbed Kelley and in-out using the same separator on gs250a-1 [S011 pp. 12–14].

**Build it**

1. Keep a vector of facility values ỹ as the stabilizer, initialized to all ones [S011 p. 12]. *Inferred.* Check that initialization against your master because the binary bounds and Σ y ≥ 2 in this master permit all ones [S011 p. 5].
2. For a new LP optimum y⋆, move ỹ halfway toward y⋆ and separate at q = λy⋆ + (1 − λ)ỹ + δ𝟙, where 𝟙 is the vector of ones [S011 pp. 12–13]. Start with λ = 0.2 and δ = 2ε for the paper's internal ε = 10⁻⁵ [S011 pp. 12–13].
3. After five iterations without bound improvement set λ = 1, after five more without improvement set δ = 0, and after five further unsuccessful iterations stop [S011 pp. 12–13]. Drop slack cuts every fifth iteration [S011 pp. 12–13].
4. Retain the perturbed Kelley comparison at q = y⋆ + 2ε𝟙 because the perturbation alone helped ordinary Kelley [S011 pp. 12–13]. Skip the numerically risky strengthening near zero and one [S195 pp. 13–14].
5. Test cut validity after a run with the incumbent fixed [S011 p. 16]. Perturb 80% of its entries by amounts from 10⁻⁹ to 10⁻¹, separate, add the cuts and re-solve, repeating 10,000 times and saving the model if infeasibility occurs [S011 p. 16].

**What it gained, what it cost** · *Practice, one quadratic instance.* On gs250a-1 Kelley stopped at the root after 15,000 s [S011 pp. 13–14]. In-out on the fat master took 0.19 s at the root with 748 cuts and finished in 0.41 s [S011 pp. 13–14]. The slim case took 0.04 s at the root with four cuts and finished in 0.06 s [S011 pp. 13–14]. The validity test exposed tolerance problems in earlier code [S011 p. 16].

**Pitfalls and interactions** · In the 2026 time-window assignment TSP study the bound rose faster on branching, the preliminary benefit of stabilization was marginal and the authors restricted Benders separation to integer solutions [S144 p. 7].

**Test it** · Use Method 2, *Blame the loop, not the component*. Plot the bound against log time by query policy and count active cuts at the end of the root [S011 p. 13]. *Inferred.* Compare the progress after branching with the last root rounds before committing to additional stabilization work [S144 p. 7].

**Not in the record** · A production implementation of this stabilized loop inside the closed CPLEX tree is not in his public record.

<a id="branching"></a>

## 3. Branching and neighbourhood search

### 3.1 Reuse information from strong-branching LPs

**What and when** · *Co-signed.* In 2012 Fischetti and Monaci asked how much faster full strong branching would need to become in a published SCIP comparison [D012 p. 2].

**Build it**

1. Estimate the break-even speed-up from the competing rule's cost and the cost of full strong branching in the environment under study [D012 p. 2].
2. Keep the candidates together when processing a probe so that each strong-branching LP updates every candidate it informs [D012 pp. 3–4].
3. Vary one ingredient at a time and keep a pair of rules expected to produce identical trees as an implementation check [D012 pp. 3–5, 7].
4. Give the optimal value as cutoff to isolate branching from incumbent discovery and document which internal shortcuts the variants can use [D012 pp. 6–7].

**What it gained, what it cost** · A twofold speed-up would have made full strong branching the fastest option in the cited SCIP environment [D012 p. 2]. *Inferred.* Treat that as a target derived from the comparison when budgeting engineering effort, with the achieved speed-up still to be measured [D012 p. 2].

**Pitfalls and interactions** · The authors excluded the usual mixture of strong branching and pseudocosts to force an alternative [D012 p. 2]. Their report of CPLEX uptake rests on a private communication [D012 pp. 9, 13].

**Test it** · Use Method 4, *A comparison harness blind to which method is yours*. For the equivalent rules compare node counts before interpreting elapsed time [D012 p. 7].

**Not in the record** · Current commercial probe budgets and branching internals are not in his public record.

### 3.2 Keep the proof obligation separate from a local search limit

**What and when** · *Co-signed.* Fischetti and Lodi's 2003 local branching put a strategic branching decision around a tactical solver, CPLEX 7.0 [S001 pp. 3–5, 9–10].

**Build it**

1. Take an incumbent x̄ and split the binary indices into B₁ where x̄ is one and B₀ where it is zero [S001 pp. 3–5]. Use the linear Hamming distance Δ(x,x̄) = Σ_{j∈B₁}(1 − xⱼ) + Σ_{j∈B₀} xⱼ [S001 pp. 3–5].
2. Add the row Δ(x,x̄) ≤ k and let the tactical MIP solver choose which binaries change [S001 pp. 3–5]. For supports of constant cardinality an equivalent asymmetric row counts only the 1→0 flips, Σ_{j∈B₁}(1 − xⱼ) ≤ k/2 [S001 p. 4]; the repair work also uses an asymmetric neighbourhood: to its authors the form seems particularly suited to set-covering problems, where solutions of small binary support are sought, and they call that precisely the case of interest in their repair setting [S085 pp. 4–5].
3. Impose the complementary row Δ(x,x̄) ≥ k + 1 only after closing the left node [S001 p. 7]. *Inferred.* A time limit with that neighbourhood still open gives no basis for deleting it from an exact search [S001 p. 7].
4. Exclude the reference fixing only with a certificate that the reference is optimal for that fixing [S001 p. 10]. The paper's exactness argument uses a finite limit on diversification, dv_max [S001 p. 11].

**What it gained, what it cost** · In the 29-instance comparison the authors set k = 20 without fine tuning and placed first on 23 instances [S001 pp. 11–13]. The solver comparison included both emphasis settings and measured the gap to the best value found by any code [S001 p. 12]. The authors identify wasted effort on time-limited nodes [S001 p. 16].

**Pitfalls and interactions** · With hard fixings, the bound can stay quiet for several choices and jump only after a later fixing, obscuring the costly early decision [S001 p. 3]. The authors disabled REFINE on the general-integer instance arki001 [S001 pp. 10, 12].

**Test it** · Use Method 6, *Ask the solver first*. Inspect incumbent traces as in tr24-15 and B1C1S1 [S001 pp. 6, 11]. *Inferred.* Compare the value reached at the limit separately from how often the left node actually closes [S001 pp. 7, 12, 16].

**Not in the record** · A transferable radius or a guarantee of faster optimality proofs is not in his public record.

<a id="heuristics"></a>

## 4. Primal heuristics

### 4.1 Build a first-solution pump and a separate repair option

**What and when** · *Co-signed.* In 2005 Fischetti, Glover and Lodi targeted the missing first incumbent that prevented local branching and RINS from starting [S007 p. 2].

**Build it**

1. For the binary case let P be the LP relaxation, B the binary indices and x an LP-feasible point [S007 pp. 1–3]. Round the entries in B to a binary target r [S007 p. 3].
2. Project by solving min over x ∈ P of Σ_{j∈B} |xⱼ − rⱼ| [S007 p. 3]. This is the distance used in a neighbourhood, now in the LP objective [S007 p. 3].
3. Alternate the rounding and projection, stopping the basic pump when the LP point agrees with its own rounding [S007 pp. 1, 3, 6]. The later FP 2.0 study identifies random perturbations as a reason to evaluate several seeds [S041 p. 14].
4. For a different use of the last near-feasible point, the repair preprint of 2004, published in 2008, switches to enumeration by local branching and puts infeasibility in the objective [S085 pp. 1–2, 4–5].

**What it gained, what it cost** · On 44 MIPLIB 2003 instances plus 39 hard instances, the basic comparison reported three pump failures and 19 failures to find a solution at the CPLEX root in the selected setting [S007 pp. 5–7]. The other three CPLEX settings had 25, 41 and 33 failures [S007 pp. 5–7]. The authors identified better integration of two LPs as work still needed [S007 p. 9].

**Pitfalls and interactions** · The 2005 cutoff and recovery LP appeared in two approximate-LP variants tested on 26 instances [S007 pp. 10–13]. Keep that population separate from the 83-instance first-solution comparison [S007 pp. 5–7].

**Test it** · Use Method 4, *A comparison harness blind to which method is yours*. Compare against the strongest root setting found in a search over solver settings, retaining the failures under each [S007 p. 6]. The general-integer follow-up paired the pump with each solver using the same underlying engine [S026 p. 8].

**Not in the record** · A guarantee that a perturbed pump will find a first solution within your node budget is not in his public record.

### 4.2 Propagate each rounding and evaluate the embedded budget

**What and when** · *Co-signed.* Fischetti and Salvagnin's 2009 Feasibility Pump 2.0 uses propagation inside the rounding phase [S041 pp. 9–13].

**Build it**

1. Choose a variable, round it and propagate its consequences before choosing the next variable [S041 pp. 9–13]. Treat this as a dive without interleaved LP solves [S041 pp. 9–13].
2. Keep arbitrary variable orders as controls for the proposed ordering [S041 p. 20]. For difficulty experiments use the study's static cutoff z⋆(1 + β), with z⋆ the reference optimum and β in {0.1, 1, ∞} [S041 p. 14].
3. Run the heuristic on its own and then under the budget intended for branch-and-cut, with an iteration limit and the last-resort stage disabled in the latter test [S041 pp. 13–14].
4. Run ten seeds for each instance and variant, plot paired seed outcomes on one instance and classify an instance as solved only when more than six runs succeed [S041 pp. 14–15].

**What it gained, what it cost** · The authors reported relative improvements with 95% confidence intervals and compared variants by Cochran's Q followed by post hoc McNemar comparisons [S041 pp. 15, 17, 20].

**Pitfalls and interactions** · The static cutoff grades difficulty in this experiment [S041 p. 14]. The 2005 dynamic cutoff is reviewed in FP 2.0 [S041 pp. 5, 16]. *Stated, 2026.* The later manuscript places FP 2.0 among the works that did not carry forward cutoff and recovery together [S164 p. 2].

**Test it** · Use Method 3, *Placebo first*. Keep the arbitrary-order results alongside the proposed ordering [S041 p. 20]. *Inferred.* If success depends on the last-resort stage, check how much remains under the embedded iteration cap before changing the solver's rounding routine [S041 pp. 13–14].

**Not in the record** · A universal fraction of root work to allocate to propagation rounding is not in his public record.

### 4.3 Separate the objective cutoff from the feasibility certificate

**What and when** · *Stated.* In a 2026 manuscript Fischetti inspected a pinned SCIP implementation and tested additions to its weighted pump [S164 pp. 9, 13–14].

**Build it**

1. Identify which roundings an objective cutoff can lose [S164 pp. 3–6]. A weighted term discourages a point while a cutoff can remove it from the projection polyhedron [S164 p. 3].
2. Keep two LPs with separate warm-start bases [S164 p. 8]. Put the guidance cutoff only in the search LP and retain the original constraints and objective in the certificate LP [S164 p. 8].
3. Use the test and completion LP for the rounded candidate and base acceptance on the original model [S164 pp. 7–8]. Re-read each reported solution against the original, unpresolved model in a separate solver process and count a failed check as a failure [S164 pp. 11, 17].
4. Keep the weighted pump as a comparison arm and evaluate what adding cutoff plus recovery contributes [S164 pp. 13–14]. Use a baseline pilot to define analysis subsets in advance, then check the sign of the declared comparisons on the full test bed [S164 pp. 11, 13].

**What it gained, what it cost** · On MIPLIB 2017 the manuscript reports an added comparison on the 176 instances out of 424 where one pilot run of the plain weighted pump, at half the budget and on one seed, had found a solution [S164 p. 11]. There the pump with cutoff and recovery added has 116 better and nine worse outcomes and a median final gap falling from 59% to 30% [S164 p. 1]. This comparison came after the design was fixed, separate from the twelve declared comparisons with Holm correction [S164 pp. 13–14].

**Pitfalls and interactions** · *Co-signed, 2007.* The general-integer study reported the cutoff variants inferior to a pump followed by local branching or RINS [S026 p. 18]. *Stated, 2026.* The manuscript reports a harmful fallback as well as a null finding and the size of effects still compatible with it [S164 pp. 16–19].

**Test it** · Use Method 5, *Re-test your own old claim, and publish whichever way it falls*. Write down the criterion for where lost roundings should matter and label it heuristic [S164 pp. 3–4]. Read the predicted split first and mark further splits as exploratory [S164 pp. 14–15].

**Not in the record** · Independent confirmation that this addition improves a shipping SCIP default is not in his public record.

### 4.4 Keep the incumbent usable in proximity search

**What and when** · *Co-signed.* In the 2014 proximity study Fischetti and Monaci used a proximity objective to guide a black-box solver from an incumbent [S052 pp. 5, 11].

**Build it**

1. Use distance to the incumbent as the search objective and express improvement in the original objective as a cutoff [S052 pp. 5, 11].
2. Give the cutoff a slack variable with a heavy objective penalty so the old incumbent can still warm-start the solver and RINS can operate [S052 pp. 11, 15].
3. Compare alternatives on a common frozen trajectory before reading the full runs [S052 pp. 21–22]. Measure the primal integral at several time horizons and show pairwise curves [S052 pp. 14, 17–19].

**What it gained, what it cost** · The authors found that even weak big-M formulations could be effective inside proximity search [S052 p. 24].

**Pitfalls and interactions** · The paper reports implementations in CBC and GLPK [S052 p. 23]. A 2014 paper co-signed with Martina Fischetti describes a callback version that never updated the solver's incumbent [S154 pp. 4–5].

**Test it** · Use Method 4, *A comparison harness blind to which method is yours*. *Inferred.* Check that the warm start and incumbent-dependent heuristics are available before attributing a difference in primal progress to the objective [S052 pp. 11, 15].

**Not in the record** · A penalty value certified across objective scales is not in his public record.

### 4.5 Build a repair heuristic when sub-MIPs are ruled out

**What and when** · *Co-signed.* The 2025 fix-propagate-repair study excluded sub-MIPs from the design [S126 pp. 3, 8]. The authors report moving the method into a commercial solver [S126 pp. 24, 26].

**Build it**

1. Put the variants in one search engine with independent switches and obtain violations from the activities maintained by propagation [S126 pp. 6–8, 14].
2. Treat the point at which repair runs as a choice in the search loop [S126 pp. 13–14]. Limit the engine by deterministic work [S126 pp. 14, 19].
3. Include a purely random alternative so the effect of a selection policy can be judged against noise [S126 p. 20]. Compare paired successes and failures by examining the discordant cells of a two-by-two table with McNemar's test [S126 p. 25].

**What it gained, what it cost** · Preliminary tests reduced the 63 combinations of a variable and a value strategy to 14 [S126 p. 12]. The portfolio's members were then picked by hand from the detailed preliminary results, and stopping the portfolio after each stage showed what that stage adds [S126 pp. 24–25]. The purely random alternative ranked among the worst methods [S126 p. 20].

**Pitfalls and interactions** · The study used the same 240 instances to choose and evaluate portfolio members [S126 pp. 19, 24–25].

**Test it** · Use Method 1, *Thin the model out before strengthening it*, for the removal experiment [S126 pp. 24–25]. *Inferred.* Check the retained portfolio on a separate evaluation set before treating the selection as a default [S126 pp. 19, 24–25].

**Not in the record** · The current commercial implementation and its work accounting are not in his public record.

<a id="search"></a>

## 5. Search control

### 5.1 Decide whether short randomized starts can pay

**What and when** · *Co-signed.* In 2014 Fischetti and Monaci measured variability on CPLEX 12.3 before designing a sequential bet-and-run procedure [S055 pp. 1–5].

**Build it**

1. Measure a best-of-k curve before writing the selection rule [S055 p. 3]. The study used 100 seeds on each of 58 medium instances and reported unsolved counts and nodes, with LP iterations alongside nodes because workstation load varied [S055 pp. 3–4].
2. For the optimal-face diversification variant, copy the first LP, assign random costs to nonbasic variables with zero reduced cost and cap the reoptimization [S055 pp. 4–5].
3. Keep an unperturbed clone among C = 5 clones and run each for N = 5 nodes [S055 pp. 5–7]. Rank them by eight indicators in priority order, beginning with open nodes, bound improvement over the root and the number of integer-infeasible variables [S055 pp. 5–6].
4. Skip indicators that fail the discrimination test with θ = 0.2, break remaining ties in favour of the unperturbed clone and finish the selected run [S055 pp. 5–6].
5. Compare with two hindsight choices, the better of the default and the method per instance and the best of all clones [S055 pp. 6–7]. Classify difficulty by the larger of the two competing node counts [S055 p. 7].

**What it gained, what it cost** · In the initial variability study, selecting the better of two runs reduced geometric mean nodes by about 40%, and the best of 100 cut them by a factor of seven [S055 pp. 3–4]. The actual comparison with the default solved three more instances but carried the following time changes [S055 pp. 8–9].

| Compared classes | Time change for bet-and-run | Evidence |
|---|---|---|
| Three successive classes spanning 10 to 10,000 nodes | +140.3%, +83.5%, +53.0% | [S055 pp. 8–9] |
| Two largest classes | −28.5%, −17.9% | [S055 pp. 8–9] |

**Pitfalls and interactions** · The method comparison used one run per instance per arm, unlike the initial seed study [S055 pp. 6–9]. The authors considered a hybrid that runs the default first [S055 pp. 8–10].

**Test it** · Use Method 3, *Placebo first*. Check whether the short-run indicators correlate positively with the runs that finish above average [S055 p. 2]. *Inferred.* Compare the selected run with the hindsight choices by class to distinguish a weak selection rule from little room for improvement [S055 pp. 6–9].

**Not in the record** · A solver-independent threshold for enabling clones is not in his public record.

<a id="symptoms"></a>

## 6. Symptom → first move

*Practice.* Each row points to a documented experiment. The symptom is phrased as a developer's question. Use the section number for the controls and qualifications.

| Symptom (in a developer's words) | Likely component | First measurement | His documented move | Evidence |
|---|---|---|---|---|
| Is there enough gap left for a better rank-one separator? | 1.1 Closure | Fraction closed by MIP separation | Measure the family before optimizing separation speed | [S033 pp. 4–10] |
| Why do the last few percent take so many rounds? | 1.2 Query | Iterations to 90%, 95% and 99% | Change the query with cut quality controlled | [S174 pp. 6–9] |
| Why do coefficients grow while the bound barely changes? | 1.3 Gomory | Determinant and motion of LP points | Reoptimize lexicographically on the optimal face | [D009 pp. 4–5, 7–11] |
| Why is a smaller master slower in the tree? | 2.1 Cost variables | Root bound and remaining nodes by cost type | Try a cost variable per customer on linear costs | [S011 p. 14] |
| Does moving just off the LP optimum help? | 2.2 Root loop | Bound against log time | Compare Kelley with the perturbed query under one separator | [S011 pp. 12–13] |
| Could our cuts exclude a known incumbent? | 2.2 Validity | Feasibility after adding cuts | Fix the incumbent and separate perturbed points repeatedly | [S011 p. 16] |
| Why spend more time at the root when branching moves the bound? | 2.2 Exit | Bound progress after branching | In the TSP case, separate at integer solutions only | [S144 p. 7] |
| Can a strong-branching probe inform other candidates? | 3.1 Probes | Candidates informed by one LP | Update every candidate it informs | [D012 pp. 3–4] |
| Which early fixing made the bound jump so late? | 3.2 Neighbourhood | Bound after successive fixings | Limit the number of changes with one distance row | [S001 pp. 3–5] |
| May I exclude a neighbourhood after a limited run? | 3.2 Closure | Whether its left node closed | Wait for closure before imposing the complement | [S001 p. 7] |
| We have no incumbent for a neighbourhood search. Where do we start? | 4.1 Pump | Root failures by solver setting | Alternate rounding and projection | [S007 pp. 2–3, 5–7] |
| Will the standalone pump survive our node budget? | 4.2 Rounding | Success with the iteration cap | Disable the last-resort stage for the embedded test | [S041 pp. 13–14] |
| Did we just get lucky with the rounding order? | 4.2 Ordering | Per-seed outcomes | Include arbitrary orders and ten seeds | [S041 pp. 14–15, 20] |
| Is the cutoff removing useful targets? | 4.3 Recovery | Lost roundings | Check candidates against the original model separately | [S164 pp. 3–8] |
| How can the old incumbent warm-start a search for improvement? | 4.4 Proximity | Availability of incumbent heuristics | Price a slack on the cutoff | [S052 pp. 11, 15] |
| Can we repair without solving another MIP? | 4.5 Repair | Violations available from propagation | Reuse activities and cap deterministic work | [S126 pp. 6–8, 14, 19] |
| Can several starts beat the cost of picking one? | 5.1 Clones | Best-of-k nodes and unsolved counts | Compare a short selection run with hindsight oracles | [S055 pp. 3–7] |

<a id="performance"></a>

## 7. How the performance work is organised

- **Estimate what can be won.** *Co-signed.* Use the first closure to price separator work in gap closed [S033 pp. 9–10]. For strong branching derive the speed-up needed to overtake the competitor [D012 p. 2]. For randomized search measure the best attainable outcome across seeds first [S055 p. 3].
- **Check that the comparison exercises the same solver.** *Co-signed.* In the CPLEX bet-and-run experiment even the baseline used a possibly dummy callback, disabling dynamic search across arms [S055 p. 6]. For a claim of a pure implementation speed-up, a separate 2022 study checked trajectory identity [S130 p. 16].
- **Measure a control on the same problem.** *Co-signed.* In a disjunctive separation study multiplying every cut by 1,000 changed average gap closed from 56.9% to 46.8% [S068 p. 8]. *Inferred.* If changing only the representation moves the result as much as a new cut rule, investigate that sensitivity before crediting the rule [S068 p. 8].
- **Check the population.** *Co-signed.* Keep cases easy for a rival and apply a difficulty rule that treats the competitors alike [S079 pp. 14, 16]. *Stated, 2026.* Separate tuning from testing [S164 p. 17]. For the pump the author defined subsets by an earlier baseline run and checked the direction of results on the full set [S164 pp. 11, 13].
- **Remove a component before committing to it.** *Co-signed.* In the 2020 bilinear code the authors built, measured and removed three ingredients [S079 pp. 9, 12–13]. *Inferred.* Use Workflow C's swap test and variability checkpoint in [SKILL.md](../SKILL.md) before recommending a default, especially when a result relies on a single run per arm [S055 pp. 6–9].

## 8. What did not work

- *Co-signed.* The split-closure study retained a class where the authors' aggregation closed more than 70% of the gap [D014 pp. 18, 21–22]. *Inferred.* The classification could change if the methods traded places, so it cannot serve as a symmetric test of their relative performance [D014 pp. 18, 21–22].
- *Co-signed.* A positive result on difficult problems did not extend to every large tree in bet-and-run, with a 53.0% time increase even in the third losing class [S055 pp. 8–9].
- *Co-signed.* The encouraging pure Gomory examples did not imply competitiveness with branch-and-bound on most instances [S074 p. 2].

## 9. Limits of this playbook

- This guide uses the existing full-text evidence summaries and their file pages. It adds no new paper readings, solver runs or independent reproductions. The [ledger](research/09-evidence-ledger.md#card-key) distinguishes author files, reports and publication versions.
- Treat the 2026 SCIP results as provisional. The [research record](../SKILL.md) identifies the manuscript as unreviewed and AI-assisted. The author marks the headline comparison as added after the declared design [S164 pp. 1, 13–14].
- Closed code stays outside the guide. *Co-signed.* Code availability for the fix-propagate-repair study was by request [S126 p. 27]. No release settings were checked for this guide.
- No caption, patent or vendor webinar supplies a result here. For exact arithmetic, LP internals, presolve and conflict analysis use the field boundary in [SKILL.md](../SKILL.md).
