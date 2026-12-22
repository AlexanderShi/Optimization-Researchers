# Ambros M. Gleixner · Solver developer playbook

> 2026-12-12 · Developer edition, corrected 2026-12-22. This guide covers implementation and diagnosis using 29 paper, report and thesis cards, with no talks, patents or decks. Page numbers refer to the files listed in the [card key](research/09-evidence-ledger.md#card-key). The label TR marks a technical report.
>
> *Co-signed* identifies a joint publication, *stated* a sole-authored finding and *practice* a procedure described in the work. *Inferred* marks a suggested check based on the cited procedure. Use [SKILL.md](../SKILL.md#core-research-methods) to decide what to test, accept or ship.

## How to use this playbook

- Start with the [symptom table](#symptoms) if the cause is unclear. Otherwise jump to [presolve](#1-presolve-and-postsolve), [LP solves](#2-lp-solves), [node bounds and cuts](#3-node-bounds-and-cuts), [solutions](#4-primal-solutions) or [proofs and diagnosis](#5-proofs-and-diagnosis).
- Identify the first operation that could invalidate the result. Read **Build it** and **Pitfalls and interactions** together before changing that operation.
- Use **What it gained, what it cost** to select the comparison. Follow **Test it** for the control run and [performance work](#7-how-the-performance-work-is-organised) for the decision.
- Read **Not in the record** before porting a constant. The limits refer to the public evidence indexed here.

## 1. Presolve and postsolve

### 1.1 Choose reductions by what must survive postsolve

**What and when** · *Co-signed, practice.* PaPILO in the SCIP 8.0 report of 2021 addresses recovery of LP duals and bases [S004 pp. 62–63]. The 2023 exact SCIP study uses rational presolving for changes to the model [S022 pp. 5, 13].

**Build it**

1. Identify which consumers need duals or a basis, then disable reductions whose postsolve cannot restore that information [S004 pp. 62–63].
2. Make the arithmetic type a template parameter so the presolving routines can work with different number types [S026 pp. 3, 10]. In the exact variant retain the floating-point presolver's acceptance thresholds for reductions but set its numerical tolerances to zero [S022 p. 13].
3. Collect reductions in transactions, check for conflicts and commit in a fixed order across thread counts [S026 pp. 6–9]. Inspect transaction logs when conflicting proposals appear to cost parallel speedup [S026 pp. 15, 20].
4. Carry a reference solution through presolve and postsolve to debug transformations [S004 p. 64]. Check the restored solution against the original problem [S004 p. 63].

**What it gained, what it cost** · In the 2023 PaPILO study the reductions and resulting presolved problem agreed across thread counts [S026 p. 11]. The scaling analysis separates the sequential fraction from work that can benefit from additional workers [S026 pp. 11–14].

**Pitfalls and interactions** · The 2023 exact SCIP certificate experiments required presolve off [S022 p. 15]. For the narrower certified path see [1.2](#12-justify-each-binary-presolve-reduction).

**Test it** · Check primal feasibility, dual feasibility and the LP optimality conditions on the original problem. PaPILO logs these results and can return the solution even on a failed check [S004 pp. 62–63]. *Implementation check.* Have the caller inspect those results before accepting the solution. *Inferred* from the transaction study, investigate differing reduction sequences before interpreting a timing difference as scaling [S026 pp. 6–11].

**Not in the record** · A list of reductions that preserve dual and basis recovery in a third-party presolver is not in his public record.

### 1.2 Justify each binary presolve reduction

**What and when** · *Co-signed, practice.* The 2024 VeriPB work covers presolve reductions for 0–1 integer linear programs [S038 pp. 2–4]. The 2025 SCIP 10.0 report limits certified presolve to binary programs with integer data [S021 pp. 7, 11].

**Build it**

1. Classify the proposed reduction as primal, weak dual or strong dual before selecting a proof rule [S038 p. 4].
2. For a primal reduction derive the implication by cutting planes or reverse unit propagation [S038 pp. 6–10].
3. For a dual reduction supply a witness substitution for redundance-based strengthening [S038 pp. 6–10]. Represent an aggregation scale as a ratio `s_E/s_D` and work with the two integer factors in the derivation [S038 pp. 6–10].
4. Track changes to the objective under the added objective-update rule, for which the paper gives no formal proof [S038 p. 5].

**What it gained, what it cost** · In the 2024 experiments, logging added under 6% to presolving time [S038 pp. 12–13]. Checking cost 14.7 to 22.4 times the presolving time, with a ratio of at least 193 on a quarter of the instances [S038 pp. 12–13].

**Pitfalls and interactions** · Use presolve time as the denominator when reading those ratios, which measure the cost of checking the transformations [S038 pp. 12–13].

**Test it** · Apply *Certificates someone else can check, read as an audit of the reasoning*. Compare proof encodings and report logging and checking separately, including the cost of expensive transactions and PAR2 for timeouts [S038 pp. 12–15].

**Not in the record** · A proof recipe extending this binary certification path to general mixed continuous and integer presolve is not in his public record.

## 2. LP solves

### 2.1 Refine with scaled residuals

**What and when** · *Co-signed, practice.* The 2012 SoPlex refinement work uses a floating-point solve on a shifted problem to correct an iterate [S020 TR pp. 6–7]. The 2020 analysis specifies what the limited-precision LP solver, called the oracle, must deliver [S029 pp. 8–9].

**Build it**

1. Fix the input grid `F(p) = {n/2^p for integer n with |n| ≤ 2^(2p)}` at precision parameter `p`, with `p = 1074` covering double precision [S029 p. 8]. Require residuals bounded by `η < 1` and complementarity bounded by `σ`, or allow the call to fail [S029 pp. 8–9].
2. Keep the current iterate and compute its residuals in rational arithmetic [S013 TR pp. 6, 9–11]. Shift to that iterate and use scaled residuals as the data of the correction problem so the oracle can still use absolute tolerances [S013 TR p. 6]. *Inferred* from this shift and scale, a test of a single upper row `a·x ≤ b` at iterate `x₀` and scale `Δ > 0` is to check that `a·z ≤ Δ(b−a·x₀)` for the correction `z` is equivalent to feasibility of `x₀ + z/Δ` [S013 TR p. 6].
3. Choose scaling from the inverse violation, cap its growth and round the factors to powers of two [S013 TR pp. 8, 10–11]. The common denominator limits the growth in the representation of successive rational iterates [S029 p. 10].
4. Solve the correction LP in floating point and translate the correction back to update the original iterate [S020 TR pp. 6–7]. Recompute violations and check the contract on the next round [S029 pp. 8–10].
5. With `α ≥ 2` and successful oracle calls, set `ε = max(η, 1/α)`. In round `k` starting at 1, primal and dual feasibility violations are at most `ε^k`. The absolute complementarity error has its own bound `σ ε^(2(k−1))` [S029 p. 9]. Check [Lemma 3, (7a)–(7d)](https://arxiv.org/pdf/1912.12820#page=9) in the typeset version. Handle a failed call through [2.3](#23-recover-when-refinement-stalls).

**What it gained, what it cost** · The 2012 study reduced violations to at most `4.6 × 10^-31` after five rounds on its difficult set [S020 TR pp. 9–10]. *Stated.* The 2015 thesis records seven failures among 1,202 LPs, six of which QSopt_ex solved [S032 pp. 100–101].

**Pitfalls and interactions** · *Co-signed.* Without a fixed input class, scaling can buy arbitrarily high accuracy in a single oracle call, undermining the analysis [S029 p. 9]. The authors caution against assuming a double-precision oracle satisfies the contract for every input [S050 p. 8].

**Test it** · Apply *Write the floating-point solver's contract, prove against it, and audit it*. For each LP compare the predicted and observed progress, count violations of the contract and identify which stage failed [S029 pp. 23–24].

**Not in the record** · A uniform accuracy guarantee for an arbitrary third-party LP engine is not in his public record.

### 2.2 Decide when to verify the basis

**What and when** · *Co-signed, practice.* SoPlex in the SCIP 3.2 report of 2016 supports basis verification and rational reconstruction around floating-point refinement [S010 p. 20].

**Build it**

1. Take the returned basis and compute its basic solution exactly to check optimality independently of the route that found it [S020 TR pp. 5, 7]. Try this check early in refinement [S029 p. 12].
2. Use exact factorization to verify a candidate basis [S029 pp. 23–24]. The proof uses a positive lower bound on violations of nonoptimal basic solutions, so shrinking violations eventually separate a correct basis from a wrong one under the oracle assumptions [S029 pp. 11–12, 15–17].
3. Keep a second route that reconstructs rationals from approximate values with bounded denominators [S029 pp. 18–19]. Space speculative reconstruction attempts geometrically so the cost of all attempts is controlled by the last one [S029 pp. 19–22].

**What it gained, what it cost** · On 1,202 LPs in 2020, verification solved 1,191 and reconstruction 1,189, with 702 and 569 respectively within 5% of fastest [S029 pp. 23–24]. One factorization sufficed on 1,123 LPs [S029 pp. 23–24].

**Pitfalls and interactions** · Reconstruction still wins on some LPs [S029 p. 25]. The 2025 follow-up identifies rational LU factorization itself as a potential bottleneck [S050 p. 14].

**Test it** · Apply *Turn the belief into a measurement*. Compare solve counts, the frequency of a single factorization and the number within 5% of the best time for each route [S029 pp. 23–24].

**Not in the record** · A production rule predicting the winning route for each new matrix is not in his public record.

### 2.3 Recover when refinement stalls

**What and when** · *Co-signed, practice.* The SCIP 9.0 report of 2024 describes boosting and refinement enabled by default for exact LP solving [S007 p. 16]. The 2025 SoPlex study places precision boosting around the refinement loop [S050 pp. 5–8].

**Build it**

1. Check a claim of infeasibility or unboundedness exactly and retry the floating-point solve with other settings if the claim fails [S013 TR pp. 15–16]. An approximate Farkas ray can also give a radius for a box containing no feasible point [S013 TR pp. 11–14, 32].
2. In the combined algorithm, flag a nonoptimal status, residuals near or above one, stalling, or a claim of infeasibility or unboundedness where it cannot hold [S050 pp. 5–6].
3. Flag stalling if the maximum violation falls by a factor smaller than `2^4` in each of two consecutive rounds, using the exponent as interpreted in the source notes [S050 pp. 5–6].
4. On failure raise working precision in the outer loop and try refinement again [S050 pp. 5–8]. Record the stage responsible for each failure [S050 p. 13].

**What it gained, what it cost** · In the 2023 exact SCIP study, using SoPlex as exact LP solver solved three more instances on fpeasy and 18 more on miplib but six fewer on numdiff, with losses on chip-verification instances where refinement failed [S022 p. 12]. The 2025 study targets earlier failures in evaluating recovery [S050 pp. 9, 12–13].

**Pitfalls and interactions** · The combined method has a proof sketch conditional on a backward-stable LU update [S050 pp. 8–9].

**Test it** · Apply *The conceded-gap ledger*. Run the competing approaches in the same LP solver and track recovery on the earlier failures separately from aggregate time [S050 pp. 9–10, 12–13].

**Not in the record** · A precision schedule guaranteed to fix every failure of another LP solver is not in his public record.

## 3. Node bounds and cuts

### 3.1 Spend exact LP calls where a safe bound falls short

**What and when** · *Co-signed, practice.* In the 2023 exact SCIP study, safe bounding works alongside scheduled exact LP solves [S022 pp. 7, 10–12].

**Build it**

1. At a candidate cutoff with an objective limit, check the dual bound safely. If safe bounding fails, solve the floating-point LP again without the objective limit [S022 p. 7]. The 2025 decision audit also records which check suffices [S072 pp. 6–7, 14].
2. Pad the floating-point objective limit by the observed increase needed for safe bounding [S022 pp. 7, 10–12]. Keep the scheduled exact LP calls at fixed depths distinct from the calls that resolve uncertain decisions [D002 pp. 7–10].
3. Track the success rate of bound shift and disable it below 20% in the study's configuration [S022 p. 12].
4. For row feasibility, compute the floating-point slack with a running error bound [S022 pp. 7–8]. Use the result when its sign is decided and recompute the row exactly when the slack lies inside the error band [S022 pp. 7–8].

**What it gained, what it cost** · The study compares the change in nodes with the change in time per node [S022 pp. 10–11]. The authors attribute part of the speedup to likely savings on previously unnecessary bounding calls [S022 p. 11].

**Pitfalls and interactions** · The 20% threshold controls whether to keep spending time on bound shift [S022 p. 12]. The acceptance of a row depends on the error bound and the exact fallback [S022 pp. 7–8].

**Test it** · Apply *Like-for-like baseline, both factors reported*. Add each bounding change separately, keeping nodes and cost per node beside total time [S022 pp. 8–12]. The study uses the success rate to decide whether to keep bound shift [S022 p. 12]. *Proposed instrumentation.* Report cumulative attempts and successes at switch-off and time the remaining exact LP calls.

**Not in the record** · A universal exact-LP depth interval and a bound-shift success threshold calibrated for another solver are not in his public record.

### 3.2 Generate a safe Gomory mixed-integer cut

**What and when** · *Co-signed, practice.* The 2024 rational MIP framework derives safe Gomory mixed-integer (GMI) cuts using directed rounding [S036 pp. 5–8]. GMI was the only exact separator in the SCIP 10.0 report of 2025 [S021 pp. 7, 9].

**Build it**

1. Use directed rounding when combining rows so that the aggregate remains a valid inequality [S036 pp. 6–8, 10].
2. Control the encoding length of the resulting coefficients, using best rational approximation to limit denominators [S036 pp. 11–15]. Check the cost of that control as part of the cutting-plane experiment [S036 pp. 23–24].
3. Use exact LP solves only when needed in the safe-cut path [S036 pp. 18–19, 24]. For a certified run, record the cut derivation with the proof rules described for GMI [S036 p. 17].
4. Write the information available at solve time, then complete weakly dominating derivations offline so the proof checker can keep its existing logic [S036 pp. 18–20].

**What it gained, what it cost** · The experiments compare GMI against no cuts in a reduced configuration [S036 pp. 20–21]. They measure the relative effect within the exact and floating-point configurations and account separately for certificate costs [S036 pp. 24–26].

**Pitfalls and interactions** · *Inferred* from safe aggregation, for a rounded replacement `c·x ≤ d` of `a·x ≤ b` on finite bounds `l ≤ x ≤ u`, check `d−b ≥ Σᵢ max((cᵢ−aᵢ)lᵢ, (cᵢ−aᵢ)uᵢ)` as a sufficient condition, since the sum bounds the largest possible increase in row activity [S036 pp. 6–8, 10].

**Test it** · Apply *Like-for-like baseline, both factors reported*. Read the two within-configuration changes first, then time proof output and checking separately [S036 pp. 20–21, 24–26]. Keep instances whose floating-point and exact solutions disagree out of the gap-closed averages [S036 p. 21]. Keep tolerance-feasible but exactly infeasible cases out of a timing ratio between an exact and a floating-point solver [S022 p. 17].

**Not in the record** · A cutoff for accepting the loss in strength from coefficient rounding across arbitrary model families is not in his public record.

### 3.3 Propagate safe bounds and retain dual proofs

**What and when** · *Co-signed, practice.* The 2024 exact MIP propagation study addresses both constraint propagation and dual proof analysis [S074 pp. 2, 6–8].

**Build it**

1. In the SCIP 10.0 integration, set `exact/enabled` to true before reading the instance and mark which plugins are safe for exact solving [S021 pp. 7–8].
2. Round floating-point bounds outward before using them [S021 pp. 7–8]. For propagation maintain outward activity bounds. For a dual proof in `Ax ≤ b` form, the LP solver computes the ray in floating point. Set slightly negative multipliers to zero and use safe rounding when aggregating the rows [S074 pp. 6–7]. *Implementation check.* Test whether the resulting valid row still proves the intended contradiction. The final row generally admits multiple derivations. For example, `x ≤ 1` and `2x ≤ 2` lead to the same row with multipliers 1 and 1/2 respectively. An aggregate alone cannot identify each rounding error. Save source IDs, ordered multipliers, coefficient changes before and after rounding, compensating bounds and their local scope. Replay the trace in exact arithmetic.
3. Distinguish the derivation of the propagated bound from the derivation of a conflict constraint [S074 pp. 6–8]. In the proposed certification path, repair conflict constraints after solving [S074 p. 8].

**What it gained, what it cost** · The study uses safe arithmetic to avoid expensive symbolic work in propagation [S074 pp. 2, 6–7]. It compares component effects in reduced floating-point and exact configurations [S074 pp. 8–10].

**Pitfalls and interactions** · The 2024 work derives the certification procedure without exercising it in the experiments [S074 p. 8]. The 2025 release report also leaves strong branching outside the safe path [S021 pp. 7, 9].

**Test it** · Apply *Turn the belief into a measurement*. Compare the configurations with and without the component and keep null results from tests of the suspected cause [S074 pp. 8–12].

**Not in the record** · An end-to-end certificate-checking time for that proposed 2024 procedure is not in his public record.

## 4. Primal solutions

### 4.1 Filter and repair heuristic candidates

**What and when** · *Co-signed, practice.* The 2023 exact SCIP study runs primal heuristics in floating point and repairs their candidate solutions exactly [S022 pp. 2, 5–6].

**Build it**

1. Run the heuristic on floating-point data and screen for an improvement before paying for exact repair [S022 pp. 5–6, 14].
2. Round the integer assignments and use a hash of tried assignments to avoid repeating work [S022 pp. 5–6, 14]. Stop repairing after a limit on consecutive failures, 1,000 in the 2023 study [S022 p. 14]. The 2021 conference version limited the calls instead, to at most half as many as the exact LPs solved for safe bounding [D002 pp. 7, 12].
3. Fix the selected integers and solve an exact LP over the remaining continuous variables [S022 pp. 5–6]. For an independent check, the 2016 wireless network study used a second exact program to examine floating-point solutions [S037 p. 10].
4. Measure the time to the first solution and the primal integral to capture whether good solutions arrive earlier [S022 pp. 2, 15].

**What it gained, what it cost** · The 2023 numdiff comparison showed apparent speedups with heuristics even on two infeasible instances, leading the authors to attribute part of the gain to variability [S022 p. 15].

**Pitfalls and interactions** · *Inferred* from fixed-integer repair, an exact completion establishes feasibility of the completed point, so check the submitted continuous coordinates separately when the claim concerns that particular point [S022 pp. 5–6].

**Test it** · Apply *Turn the belief into a measurement*. Repeat the infeasible cases with additional seeds as a control for a claimed gain from finding incumbents [S022 p. 15].

**Not in the record** · A failure limit calibrated across all heuristic families or an equivalent exact repair for conic subproblems is not in his public record.

### 4.2 Recheck feasibility in the original units

**What and when** · *Co-signed, practice.* The 2021 MIPLIB 2017 paper describes arbitrary-precision solution checks on original instances with explicit tolerances [S002 pp. 22–23].

**Build it**

1. Evaluate the submitted solution against the original file [S002 pp. 22–23]. Trace changes from decimal input, scaling, tolerances and presolve when identifying where the solved model may have changed [S001 TR pp. 9–10].
2. To reproduce the library check for upper row `a_i·x ≤ u_i`, compare the violation `a_i·x − u_i` with `10^-5 × max(P_i, N_i, |u_i|, 1)`, where `P_i` and `N_i` are the positive and negative activity magnitudes [S002 pp. 22–23]. Use an absolute integrality tolerance of `10^-4` [S002 pp. 22–23].
3. Recompute objectives exactly with the integer variables fixed [S002 pp. 22, 42]. Flag a checked solution that beats a competing solver's dual bound [S002 p. 23].
4. For rows with small or disparate coefficients, translate the allowed violation into the model's units and repeat the calculation after scaling [S037 pp. 6–7]. For a reformulation, choose scaling so that satisfying its tolerance implies satisfying the original tolerance [S003 p. 12].

**What it gained, what it cost** · The benchmark used a mixed absolute and relative check, replacing the previous tolerance rule [S002 pp. 22–23]. Two unstable instances later prompted a benchmark revision [S002 pp. 43–44].

**Pitfalls and interactions** · *Inferred* from the library inequality, an accepted positive residual still requires a zero-violation check before claiming exact feasibility [S002 pp. 22–23].

**Test it** · Apply *A benchmark is a designed instrument*. Report tolerance violations alongside time [S052 pp. 8, 10]. Where the floating-point and exact models admit different answers, separate the cases before comparing performance [S022 p. 17].

**Not in the record** · A single reporting tolerance calibrated for every physical application is not in his public record.

## 5. Proofs and diagnosis

### 5.1 Audit the decisions behind the verdict

**What and when** · *Co-signed, practice.* The 2025 study observes floating-point SCIP through events and checks its critical branch-and-bound decisions after the fact [S072 pp. 2, 4–8].

**Build it**

1. Separate decisions that only steer search from those that can affect correctness and record the latter without changing the search [S072 pp. 4–6].
2. Try the cheapest sufficient check on each recorded decision, moving from a safe floating-point bound to an exact LP when necessary [S072 pp. 6–7]. Record which test resolves it [S072 pp. 6–7, 14].
3. Classify errors by whether later information justifies the decision and retain the errors even when it does [S072 pp. 4–6]. Investigate exactly infeasible subproblems and pruning triggered by slightly violated solutions [S072 pp. 12, 14].
4. Run FPEasy and NumDiff separately, each in original and permuted form [S072 p. 8].

**What it gained, what it cost** · On FPEasy the study found errors on two of 57 instances, both on the dual side [S072 p. 9]. On NumDiff, 25 of 50 original and 27 of 50 permuted instances had every checked decision correct [S072 p. 9].

**Pitfalls and interactions** · Tighter tolerances helped only partly [S072 p. 12]. Interpret the instance counts alongside the much higher rate of correct individual decisions [S072 pp. 9, 14].

**Test it** · Apply *Turn the belief into a measurement*. Rerun with tighter tolerances and count which error classes persist [S072 p. 12]. *Inferred* from the hindsight classification, keep separate counts for incorrect reasoning and incorrect final outcomes [S072 p. 5].

**Not in the record** · A way to recover every internal decision from a closed solver's final status is not in his public record.

### 5.2 Check the model, each derivation and the final claim

**What and when** · *Co-signed, practice.* The 2017 VIPR work represents the proof as a flat sequence of statements justified by a small set of inference rules [S019 pp. 5–8].

**Build it**

1. Check that the certificate encodes the intended model, as the 2022 Chvátal application did with Coq [S042 pp. 2–3, 10].
2. For SCIP 10.0, specify the certificate output using `certificate/filename` [S021 p. 7]. Identify the covered stages before interpreting the result, especially the limits on certified presolve [S021 pp. 10–11].
3. Justify statements with sign-constrained linear combinations, rounding, assumptions or unsplitting [S019 pp. 5–8]. Let the checker validate the derivation independently of the solver's search strategy [S019 pp. 3–5, 8–9].
4. After solving, trim the dependency graph to remove unnecessary proof material [S019 pp. 8–9]. For a run stopped by a cap, still check the bounds supported by the partial certificate [S019 p. 9].
5. Treat the 2017 checker as a reference implementation [S019 p. 8]. The SCIP 10.0 report points to a formally verified checker [S021 p. 11].

**What it gained, what it cost** · In the VIPR study, 17 of 107 runs reached the 10 GB cap, and one proof shrank from 10 GB to 8 kB [S019 p. 10]. The 2023 journal study separates certificate overhead on instances solved by both configurations from the additional cost of checking [S022 p. 16].

| Set | Added solving time with certificate | Added time including checking | Evidence |
|---|---:|---:|---|
| fpeasy | 56.3% | 92.5% | [S022 p. 16] |
| numdiff | 22% | 32.8% | [S022 p. 16] |
| miplib | 46% | 65.8% | [S022 p. 16] |

**Pitfalls and interactions** · The certificate experiments uncovered a NumDiff instance that the 2013 framework correctly declared infeasible but for an incorrect reason at the root [S022 pp. 15–16].

**Test it** · Apply *Certificates someone else can check, read as an audit of the reasoning*. *Inferred* from the explicitly limited role of the reference checker, cross-check the same proof with an independent implementation before relying on the verdict [S019 p. 8]. Report capped runs separately and preserve the partial bounds they establish [S019 p. 9].

**Not in the record** · A proof of soundness for every release of the reference checker is not in his public record.

### 5.3 Reduce a wrong answer to a regression

**What and when** · *Co-signed, practice.* The 2026 MIP-DD paper uses solver-independent tests against a reference solution while shrinking failing instances [S065 pp. 2, 4–6].

**Build it**

1. Choose the failure predicate. A reference solution can contradict a dual bound. A bad returned solution, bad ray or solver error has its own check [S065 pp. 4–6].
2. Reduce settings toward a target configuration to identify the component needed to reproduce the failure [S065 pp. 4, 6, 8–9].
3. Preserve feasibility of any supplied reference solution and require the chosen failure to recur before accepting a reduction [S065 pp. 4–6].
4. Add the reduced instance to regression testing [S065 pp. 8–9]. The SCIP 10.0 report describes reduced instances in the regression pipeline [S021 p. 38].

**What it gained, what it cost** · The reduction preserves a testable failure condition as the input shrinks [S065 pp. 4–6].

**Pitfalls and interactions** · The paper lists invalid certificates as a prospective failure condition [S065 p. 13].

**Test it** · Apply *Turn the belief into a measurement*. Compare the original and reduced reproductions against the reference and retain the reduced settings needed to expose the defect [S065 pp. 4–6, 8–9].

**Not in the record** · A guarantee that the reduced instance is globally smallest is not in his public record.

<a id="symptoms"></a>
## 6. Symptom → first move

*Co-signed, practice.* Use the first measurement to choose an entry. The symptom descriptions paraphrase the documented problems.

| Symptom (in a developer's words) | Likely component | First measurement | His documented move | Evidence |
|---|---|---|---|---|
| Postsolve gives me a point but I need a basis too | [1.1](#11-choose-reductions-by-what-must-survive-postsolve) LP postsolve | Which reductions can restore bases and duals | Disable those missing the required postsolve | [S004 pp. 62–63] |
| Parallel presolve may be throwing away work | [1.1](#11-choose-reductions-by-what-must-survive-postsolve) Transactions | Conflicting proposals in the transaction log | Measure conflict losses under deterministic commits | [S026 pp. 6–9, 15, 20] |
| Writing the presolve proof was cheap but verification dominates | [1.2](#12-justify-each-binary-presolve-reduction) VeriPB | Checking time divided by presolve time | Compare encodings and inspect expensive transactions | [S038 pp. 12–15] |
| LP residuals stop improving | [2.3](#23-recover-when-refinement-stalls) Refinement | Factor by which the maximum violation falls, in each of two consecutive rounds | Trigger precision boosting on stalling | [S050 pp. 5–6] |
| A floating-point infeasibility claim looks suspect | [2.3](#23-recover-when-refinement-stalls) LP status | Exact check of the claim | Retry with different settings if contradicted | [S013 TR pp. 15–16] |
| Basis verification loses on some LPs | [2.2](#22-decide-when-to-verify-the-basis) Exact LP | Factorization count and time by LP | Compare with rational reconstruction | [S029 pp. 23–25] |
| Bound shift keeps failing | [3.1](#31-spend-exact-lp-calls-where-a-safe-bound-falls-short) Safe bounding | Success rate | Switch it off below 20% | [S022 p. 12] |
| Exact row checks consume time | [3.1](#31-spend-exact-lp-calls-where-a-safe-bound-falls-short) Feasibility | Slack against the running error bound | Recompute only undecided rows exactly | [S022 pp. 7–8] |
| Rational cuts get expensive to represent | [3.2](#32-generate-a-safe-gomory-mixed-integer-cut) GMI | Encoding length | Limit denominators with rational approximation | [S036 pp. 11–15, 23–24] |
| The cut proof needs more detail than the solve wrote | [3.2](#32-generate-a-safe-gomory-mixed-integer-cut) Proof completion | Weakly dominating derivations | Complete them offline | [S036 pp. 18–20] |
| A heuristic keeps proposing the same integers | [4.1](#41-filter-and-repair-heuristic-candidates) Repair | Previously attempted assignments | Filter by hash before exact LP repair | [S022 pp. 5–6, 14] |
| My heuristic looks faster even on infeasible cases | [4.1](#41-filter-and-repair-heuristic-candidates) Variability | Seed spread on those cases | Rerun with more seeds and qualify the gain | [S022 p. 15] |
| Scaling changes apparent feasibility | [4.2](#42-recheck-feasibility-in-the-original-units) Row tolerances | Allowed violation in original units | Compare the row test before and after scaling | [S037 pp. 6–7] |
| A slightly violated solution leads to pruning | [5.1](#51-audit-the-decisions-behind-the-verdict) Critical decisions | Errors by decision class | Recheck decisions and test tighter tolerances | [S072 pp. 4–7, 12] |
| The proof hits its size cap | [5.2](#52-check-the-model-each-derivation-and-the-final-claim) VIPR | Bound supported at the cap | Check partial progress and trim dependencies | [S019 pp. 8–10] |
| A smaller reproducer no longer exposes the original bug | [5.3](#53-reduce-a-wrong-answer-to-a-regression) MIP-DD | Failure against a fixed solution | Keep only reductions preserving that failure | [S065 pp. 4–6] |

## 7. How the performance work is organised

*Co-signed, practice* except where marked. Use the following comparisons to decide which component deserves work.

1. **Separate missing features from arithmetic cost.** Build one floating-point configuration with the features absent from the exact solver disabled and retain the default configuration [S022 pp. 17–18]. On the 42 MIPLIB 2017 instances all three solved in the 2023 paper, exact SCIP took 3.9 times as long as reduced floating point and 8.1 times as long as default [S022 pp. 17–18]. The 2025 SCIP 10.0 report estimates factors of 3–4 and about 10 and distinguishes the subsets solved by at least one configuration and by both [S021 pp. 11–12]. *Inferred* from this comparison, investigate missing features when most of the gap opens against default, and profile the common components when the reduced comparison is already slow [S022 pp. 17–18].
2. **Isolate each change.** Add one component at a time on top of the previous configuration [S022 pp. 8–18]. Hold third-party components fixed, as the journal comparison did with CPLEX 12.3.0 [S022 p. 9]. For a release comparison include the previous major version and its latest bugfix release, as SCIP 10.0 did with 9.0 and 9.2.4 [S021 p. 4].
3. **Count where a component can act.** Define the affected subset by a mechanical condition and retain controls [H001 p. 5]. Report applicability and cost before the effect [S043 pp. 19–25]. Switch a component on and off over the whole tree search under a wall-clock limit, the only limit these papers name for such runs [S022 p. 9; S080 pp. 18, 21–22]. In a paired experiment within one solver that only records what a component produces, without letting it act, every arm walks the same tree. Use deterministic work limits beside the time limit there, as the 2025 conflict-analysis study did with nodes and analysis calls in its conflict generation run [S080 pp. 19–20]. Give a heuristic its own budget in deterministic units such as diving depth or sub-MIP nodes [S012 pp. 4, 6, 10, 18]. Compare overall performance under a wall-clock limit [S012 p. 11]. For cross-solver tables, report wall time [S001 TR p. 14].
4. **State the unit of observation and the shifts.** Treat each instance and seed combination as one observation and separate runs with different timeout outcomes [S003 pp. 6–8]. The 2025 precision study used a 7,200 s limit and three seeds for MIP, with shifted geometric means using shifts of 1 s and 100 nodes for MIP and 0.1 s and 10 iterations for LP [S050 p. 9]. For the cost of a certificate, use the subset that both variants solved so the cap cannot hide the overhead [S022 p. 16].
5. **Look for effects hidden by the mean.** *Stated.* In the 2015 thesis the one-sided Wilcoxon signed-rank test uses log ratios of shifted values at the 5% level [S032 pp. 23–24]. For runs completed by just one variant, a separate column gives the lower bound `T/t` on speedup, using time limit `T` and the successful run time `t` [S032 p. 181].
6. **Test the instrument as well as the patch.** *Co-signed.* The MIPLIB 2017 study validates the distance in its feature space, not the feature clusters, against submitters' model groups: a pair from one group is far more often a top-5 neighbour pair than a random pair [S002 p. 37]. It tests the hardness claim separately for each solver [S002 pp. 40–41]. It reports manual decisions and sensitivity to the selection choices [S002 pp. 33, 43]. For a proposed default, return to [Execution and debugging](../SKILL.md#workflow-c-execution-and-debugging) and [Judging and reporting the result](../SKILL.md#workflow-d-judging-and-reporting-the-result).

## 8. What did not work

*Co-signed, practice.*

- **Requiring simplex to meet a fixed accuracy on every call.** The LP refinement study identifies numerical solver failure without reliable recovery [S013 TR p. 23]. The later SoPlex work supplies a precision escalation path [S050 pp. 2, 5–6].
- **Paying for bound shift on every opportunity.** The 2023 configuration stops using it once the success rate falls below 20% [S022 p. 12].
- **Expecting small certification overhead.** The 2017 VIPR paper anticipated certification times much closer to ordinary solving [S019 p. 10]. The 2023 comparison still measured 46% extra solving time on the both-solved miplib subset before checking [S022 p. 16].
- **Reading a speedup as proof of a mechanism.** In the conflict-driven heuristics study, disabling individual output channels showed that Farkas diving, designed to generate conflict constraints, owes more of its gain to the solutions it finds, though both contribute [S034 pp. 17–19]. In conflict diving, tested separately, the conflict constraints seem to be the main driver [S034 p. 25].
- **Using tighter tolerances as a complete remedy.** The 2025 critical-decision study still found errors under the tighter settings [S072 p. 12].

## 9. Limits of this playbook

- This guide covers public procedures and experiments. It provides no closed-code internals, private test sets or present-day vendor defaults. *Inferred* from the event-based audit, use it only where the required decisions are observable [S072 pp. 2, 4–8].
- *Co-signed.* Counts and settings belong to the listed editions. The 2021 conference version reports certificate overheads of 101.2% on FPEasy and 51.4% on NumDiff [D002 pp. 13–14]. The 2023 journal numbers are in [5.2](#52-check-the-model-each-derivation-and-the-final-claim).
- *Co-signed.* The SCIP 10.0 report credits Eifler as the main author of exact mode and Gleixner with contributions and revisions [S021 p. 39].
- The evidence here excludes talks, unchecked captions, patents, vendor decks, abstract-only and metadata-only items. No claim relies on a new reading of the papers or a fresh run of the solvers, except that the corrections of 2026-12-22 were checked on the cited pages.
