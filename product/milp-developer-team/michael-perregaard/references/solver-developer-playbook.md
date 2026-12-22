# Michael Perregaard · Solver developer playbook

> 12 December 2026 · Targeted deep reading for developers of mixed-integer solvers. Nine papers or technical manuscripts and one public slide deck provide the paged evidence. No recorded talks or patents are used. The [card key](research/09-evidence-ledger.md#card-key) resolves versions and page numbers. *Stated* marks sole-author material, *co-signed* joint work, *team* a company presentation, and *inferred* a diagnostic or test proposed here. The [skill](../SKILL.md) makes the engineering decision. This guide reconstructs how to build and test the component.

## How to use this playbook

**Proposed regression check.** For a bug, replay the same data and stopping rule before and after the fix. Preserve exact arithmetic or the actual numerical thresholds. For a separator, include a point outside the restricted face and check it against the original model. For search, keep the logical event sequence and its first divergence.

- For a regression, start with the [symptom table](#symptoms) and preserve the first changed decision.
- For a new component, start with the closest model and era in **What and when**. The entries distinguish two LP centers, three ways to spend a pivot and two kinds of search timing.
- Read **Build it** together with **Pitfalls and interactions**. Retain the eligible domain and the endpoint when reusing a result.
- Use the named method under **Test it** for the deciding comparison. Treat the suggested tests as inferences for your solver.
- Read **Not in the record** before assuming a threshold, parameter, data structure or modern vendor behavior.

<a id="centers"></a>

## 1. Root LP, presolve and reuse of barrier information

### 1.1 Obtain a usable point even if the LP race ends elsewhere

**What and when** · *Co-signed.* The 2017 Xpress report describes a concurrent initial LP solve and several distinct uses of interior information [D012 TR pp. 3–7].

**Build it**

1. For the concurrent root LP, assign one thread to primal simplex and one to dual simplex, with the remaining resources for barrier and subsequent crossover [D012 TR pp. 4–5].
2. End the race when a method establishes optimality, and retain a completed barrier solution if available even when another method beats crossover [D012 TR pp. 4–5].
3. Distinguish the point on the optimal face from a center of the entire feasible polyhedron [D012 TR pp. 4–5]. The report considers reduced costs from the optimal-face result and treats whole-region primal deductions separately [D012 TR p. 5].
4. For the exact primal deduction, use a relative interior point of the entire feasible region [D012 TR p. 5]. If such a point is at a variable bound, the bound holds at equality throughout that region [D012 TR p. 5]. Apply the same reasoning to a zero slack to identify an always-tight row [D012 TR p. 5].

**What it gained, what it cost** · The authors report a 36% improvement in the initial LP measure on MIPLIB 2010, about 4% in time to first MIP solution and about 2% in overall time from concurrent LP solving [D012 TR p. 5]. They report roughly neutral incremental results from the reduced-cost use and about a 2% improvement from whole-region center fixings [D012 TR p. 5].

**Pitfalls and interactions** · The optimal face can have more fixed coordinates than the full region [D012 TR pp. 4–5]. The near-bound choices in the auxiliary MIP are tentative, while the full-region inference requires the exact domain condition [D012 TR pp. 5–6]. The full-region argument demands proof [D012 TR p. 5]. *Inferred test.* Try to produce a feasible point off the proposed bound. Failure to find one does not certify the fixing.

**Test it** · *Inferred.* Use **Separate the information a step needs from when it runs** to compare race alone, retained optimal-face data and separately computed full-region data, charging elapsed work through first feasibility and proof [D012 TR pp. 4–7].

**Not in the record** · The report provides no portable tolerance that certifies an exact fixing from a floating-point center [D012 TR pp. 4–7]. Check crossover policy and current settings in the target build.

### 1.2 Price the consumers of a shared whole-region center

**What and when** · *Co-signed.* The same 2017 report describes an expensive first-solution heuristic and a separate strategy for branching in highly dual-degenerate models [D012 TR pp. 6–7].

**Build it**

1. Obtain the whole-region center for the candidate applications and account for this computation once when the consumers share it [D012 TR pp. 4–7].
2. For the start heuristic, create an auxiliary objective whose preferences follow the center values, pushing binaries close to one toward one [D012 TR p. 6]. Tentatively fix some variables very close to their bounds and solve the modified MIP under strict work limits [D012 TR p. 6].
3. Use the limited auxiliary MIP as an occasional attempt to obtain feasibility. It ignores the original objective [D012 TR pp. 6–7]. Log the actual size after fixing before committing to a solve.
4. Evaluate the branching intervention separately [D012 TR pp. 6–7]. Its historical scope is extremely dual-degenerate problems and the top of the tree, choosing a binary with center value near one and exploring its up branch first [D012 TR p. 6].

**What it gained, what it cost** · The authors report a 40% speedup for the heuristic on Mittelmann's Feasibility set, driven by a few problems for which it alone found a solution within the limit [D012 TR p. 6]. The branching gain was about 2% on MIPLIB, also concentrated in few cases [D012 TR pp. 6–7]. Their joint barrier comparison on MIPLIB 2010 reports a 10% speedup to proof, three additional solves, 6% fewer nodes and a 9% lower primal-dual integral [D012 TR p. 7].

**Pitfalls and interactions** · The heuristic and branching intervention serve different purposes, and the feasibility comparison uses a different suite from the proof result [D012 TR pp. 6–7]. A direction preference does not certify a permanent fixing [D012 TR pp. 5–6]. *Inferred.* Expose the incremental work of each consumer and the shared setup separately before interpreting their combined effect [D012 TR p. 7].

**Test it** · *Inferred.* Use **Charge extra work to the whole search** with a center-only comparison and one consumer enabled at a time, preserving all unique first solutions and joint proof outcomes [D012 TR pp. 5–7].

**Not in the record** · Exact auxiliary objective coefficients, work limits, degeneracy trigger and levels for a portable implementation are not in his public record used here [D012 TR pp. 6–7].

<a id="cuts"></a>

## 2. Separation and cut management

### 2.1 Build a reference binary split and preserve its domain

**What and when** · *Co-signed.* The April 2000 manuscript gives a multiplier model and lifting procedure for mixed binary programs, and the 2003 article supplies the tableau comparison [D008 TR pp. 14–17] [D009 pp. 2–5].

**Build it**

1. Use the stated convention Ax ≥ b, x ≥ 0, with binary bounds included and the original LP optimum x̄ fractional in binary coordinate j [D008 TR pp. 14–17] [D009 pp. 2–3]. Split into x_j ≤ 0 or x_j ≥ 1 [D008 TR pp. 14–17].
2. In the shortened cut generating LP (CGLP), keep nonnegative multiplier vectors u,v and split multipliers u₀,v₀ for the two terms [D008 TR pp. 14–17]. Under normalization (iii) impose Σu + u₀ + Σv + v₀ = 1 and equate the two right sides β = ub = vb + v₀ [D008 TR pp. 14–17].
3. With a_h the h-th column, the ordinary coefficient is α_h = max(u a_h, v a_h) for h ≠ j and the split coefficient is α_j = max(u a_j−u₀, v a_j+v₀) [D008 TR pp. 14–17]. Minimize α·x̄−β at the reference point for an inequality α·x ≥ β [D008 TR pp. 14–17].
4. For the reduced original space retain fractional binary coordinates and positive continuous coordinates under the cited assumptions [D008 TR pp. 14–17]. Lift back before evaluating the delivered inequality, using the ordinary maximum for an omitted zero coordinate and restoring the proper original domain and bounds [D008 TR pp. 14–17] [R001 pp. 4–7].
5. For another eligible binary h and positive u₀+v₀ compute m = (v a_h−u a_h)/(u₀+v₀) and use min(u a_h+u₀ ceil(m), v a_h−v₀ floor(m)) for the strengthened coefficient in this convention [D008 TR pp. 16–17]. For the tableau formulation see the fractional coefficient rule [D009 pp. 4–5].

**What it gained, what it cost** · In the earlier one-CGLP comparison on FXCH3 with two binaries, the smaller subspace S1 used 41 variables and recovered 63% of the LP-to-disjunction gap, S2 used 49 and recovered 98%, and the full model used 282 and recovered 100% [R001 pp. 17–18]. The percentages refer to the disjunctive relaxation [R001 pp. 17–18].

**Pitfalls and interactions** · Bounding the RHS alone can leave separation unbounded [R001 p. 6] [D008 TR pp. 19–20]. A bounded objective under the cited normalization gives no automatic facet guarantee, and a valid lifted row can differ from the full-space optimum [D008 TR pp. 14–17, 19–20]. The later article's equation (10) includes multipliers for identity rows [D009 pp. 4–5]. *Inferred.* Compare normalization terms explicitly and keep a row relying on local bounds out of a global pool until its original-domain validity has been established [R001 pp. 4–7] [D009 pp. 4–5].

**Test it** · *Inferred.* Use **Match the cut target before reducing the generator** to retain both term certificates, compare the full and lifted row at the original point, and try a feasible witness on each side of the split [D008 TR pp. 14–17].

**Not in the record** · A general conversion for arbitrary free variables, safe coefficient dropping tolerances and a general multi-term implementation are not in his public record used here [D008 TR pp. 14–17] [D009 pp. 2–9].

### 2.2 Reduce the multiplier LP while leaving original variables alone

**What and when** · *Co-signed.* The revised 2000 manuscript tests a smaller multiplier problem seeded by the current tableau [D008 TR pp. 23–26, 30–31].

**Build it**

1. Start from a fractional binary tableau row [D008 TR pp. 23–26]. In the seed derivation, suppress nonbasic structural variables and nonbinding basic surpluses to describe basic structural variables against nonbasic surpluses [D008 TR pp. 23–26].
2. Use the row signs to identify the multiplier support and the complementary choices between the two term families [D008 TR pp. 23–26]. For row RHS f, equation (7) uses u₀ = 1−f and v₀ = f before the full rescaling [D008 TR pp. 23–26].
3. Retain the basis and screen the remaining nonbasic u_i and v_i by negative reduced cost, using the restricted set for the heuristic solve [D008 TR pp. 23–26].
4. For the reported comparison use normalization (iii), one CGLP per fractional binary, and no simultaneous reduction of the original variable space [D008 TR pp. 30–31].

**What it gained, what it cost** · Table 2 covers 13 hard preprocessed MIPLIB instances [D008 TR pp. 30–31]. On p2756 the full and screened versions average 1,984 and 313.4 columns and 5.39 and 0.08 pivots, with bound 2,880 in both cases [D008 TR pp. 30–31]. The resulting bounds differ on p0548, 5,713 to 5,709, and mod010, 6,533 to 6,543 [D008 TR pp. 30–31].

**Pitfalls and interactions** · The two initial split weights summing to one is distinct from all multipliers summing to one [D008 TR pp. 14–17, 23–26]. A similar overall bound does not imply identical rows or a timing ratio [D008 TR pp. 30–31].

**Test it** · *Inferred.* Use **Match the cut target before reducing the generator** to compare screened and full columns from the same seed and log size, pivots, wall time and final bound separately [D008 TR pp. 23–26, 30–31].

**Not in the record** · A proof that this screen always retains an optimum or an end-to-end speed guarantee from Table 2 is not in his public record used here [D008 TR pp. 23–26, 30–31].

### 2.3 Price a pivot without explicitly solving the large CGLP

**What and when** · *Co-signed.* The 2003 implementation compares a custom implicit C routine with an explicit seeded CGLP and CPLEX 6.5 preprocessing and LP work [D009 pp. 21–23].

**Build it**

1. Save the optimal point (x̄,s̄) and the fractional basic binary row x_k + Σ_J a_kj s_j = f, with 0 < f < 1, J the current nonbasics and s_j nonnegative structural or slack variables in this representation [D009 pp. 2–5, 16, 20]. Keep the target fixed as the working basis changes [D009 pp. 16, 18–20].
2. Form the simple cut Σ_J π_j s_j ≥ f(1−f), where π_j = max((1−f)a_kj, −f a_kj) [D009 p. 3]. For final strengthening of an eligible other binary, take r = a_kj−floor(a_kj) and replace its coefficient by min((1−f)r, f(1−r)) [D009 pp. 3–5].
3. For each other tableau row i, assign negative split-row coefficients to M1 and positive ones to M2 [D009 pp. 5–9, 20]. If a_kj = 0, assign j to M1 for the u price when a_ij > 0 and for the v price when a_ij < 0, using M2 otherwise [D009 p. 20]. Form the two partitions separately [D009 p. 20].
4. Use equation (25) with f = a_k0 and the original point expressed on the current columns [D009 p. 16]. For each partition let d = Σ_M2 a_ij − Σ_M1 a_ij and σ = (Σ_M2 a_kj s̄_j − f(1−x̄_k))/(1+Σ_J |a_kj|) [D009 p. 16]. Compute r_u = σ(d−1) − Σ_M2 a_ij s̄_j + a_i0(1−x̄_k) and r_v = σ(−d−1) − Σ_M1 a_ij s̄_j + a_i0 x̄_k with the corresponding partition [D009 pp. 16, 20].
5. Choose a row i with at least one negative price [D009 p. 20]. For a potential entering column ℓ with a_iℓ ≠ 0, examine γ = −a_kℓ/a_iℓ on the positive and negative searches and require 0 < f′ = f + γa_i0 < 1 [D009 pp. 18–20].
6. Form the candidate split row with coefficient γ for departing variable i and entries a_kj+γa_ij for J, so ℓ vanishes [D009 pp. 18–20]. Compute its simple cut with f′ before strengthening [D009 pp. 18–20]. Score the signed margin at (x̄_i,s̄_J) divided by 1+|γ|+Σ_J |a_kj+γa_ij| [D009 pp. 18–20]. Choose the more negative minimum from the two signs, pivot and reprice [D009 p. 20].
7. The published algorithm treats a stalled row with zeros by perturbing them with distinct powers of a small ε, redoing the search and removing perturbations before returning the cut [D009 pp. 20–21]. The implementation skips that expensive step [D009 p. 21].

**What it gained, what it cost** · Table 1 reports one root round per fractional binary on 20 selected MIPLIB instances on a Sun Ultra 60 with a 360 MHz UltraSPARC-II and 512 MB [D009 pp. 21–23]. The authors report roughly seven to eight times fewer pivots on average, with seven instances favoring each method on resulting bound [D009 pp. 21–23].

| Model | Implicit / explicit pivots | Implicit / explicit seconds | Resulting bounds | Evidence |
|---|---|---|---|---|
| p2756, 63 cuts | 55 / 12,231 | 1.96 / 60.55 | 2,933.11 / 2,915.78 | [D009 pp. 21–23] |
| genova6xs | 4,621 / 37,794 | 152.04 / 87.05 | 10,220 / 10,220 | [D009 pp. 21–23] |
| stein45 | 830 / 4,783 | 3.88 / 1.48 | 18.83 / 18.99 | [D009 pp. 21–23] |

**Pitfalls and interactions** · The correspondence used here concerns the normalized binary split, a nonsingular tableau, positive split multipliers and the required basic α,β components [D009 pp. 5–9]. The working basis can lose LP feasibility, and a nonnegative reduced-cost check over just the tried partitions falls short of a global certificate [D009 pp. 18–21]. The 2,000-iteration criterion screened individual CGLPs for inclusion in the study [D009 pp. 21–23]. *Inferred.* Keep the production LP state separate from the temporary separation tableau and classify a shortcut termination honestly [D009 pp. 18–21].

**Test it** · *Inferred.* Use **Match the cut target before reducing the generator** to replay a zero entry, a negative fractional coefficient and a continuous column, comparing the reference margin, final validity and explicit result [D009 pp. 3–5, 16, 18–23].

**Not in the record** · A universal pivot cap, numerical pivot tolerance and demonstrated full-tree benefit from this comparison are not in his public record used here [D009 pp. 20–25].

### 2.4 Decide how many rows to buy from one disjunction

**What and when** · *Stated.* The 1997 MIPO 0.91 study considers several rows per disjunction through a CGLP basis walk or iterative separation [R001 pp. 1, 9–12]. *Co-signed.* A later experiment varies the original LP target instead [D008 TR pp. 26–27, 30–32].

**Build it**

1. *Stated.* In the 1997 experiment, order fractional binary coordinates by min(x,1−x) and partition candidates into groups of one to three [R001 pp. 12, 14]. Solve the possible bound patterns of each group J, up to 2^|J|, by changing bounds on the same LP and reoptimizing [R001 p. 14].
2. *Stated.* For a basis walk, explore productive columns of the CGLP by depth-first traversal, undo a pivot on returning, and screen different solutions that yield proportional cuts [R001 pp. 9–10, 14]. Additional starting objectives can blend the LP point with term optima and still find the same cut [R001 pp. 15–17].
3. *Stated.* For the iterative alternative, separate the current working LP optimum, add a violated inequality, reoptimize the working LP and repeat at its new optimum [R001 pp. 10–11]. Distinguish the historical five outer iterations from the 5,000-iteration inner CGLP limit [R001 pp. 18–20].
4. *Stated.* Vary the reduced coordinates separately using the best term optimum, all term optima or a common minimal space [R001 pp. 17–21]. A further row restriction uses tight rows at a reference optimum and retains bounds [R001 pp. 20–21].
5. *Co-signed.* For the alternative in the later manuscript, take adjacent original LP points one pivot away and change the CGLP objective [D008 TR pp. 26–27]. The comparison uses one target versus q+1 at matched frequency, with q capped at half the basic count [D008 TR pp. 30–32].
6. *Co-signed, earlier MIPO practice described in the survey.* Restore the node LP and basis, return tight or violated pooled rows, and reoptimize before the decision to separate [D008 TR pp. 18–19]. Space rounds after the root using average depth, often eight in that description, filter angles on lifted and strengthened cuts, reoptimize and branch [D008 TR pp. 18–19].

**What it gained, what it cost** · *Stated.* The exploratory MIPO tests on preprocessed MIPLIB used an HP Apollo 720, a 1,000-second limit, one separation in eight nodes and up to 40 most fractional binaries [R001 p. 12]. With a single binary, increasing pivot depth from zero to one on BM23 changed the cut count from 6 to 142 and the lower bound from 21.11 to 21.04 [R001 pp. 14–15]. On FXCH3 the corresponding counts were 17 and 85 and bounds 156.78 and 156.36 [R001 pp. 14–15].

The final experiment instead used 2,000 seconds, one binary, normalization 4 and the one-in-eight schedule, comparing a common single iteration per CGLP, common five, separate iterative five, multistart depth-one pivots and plain branch-and-bound [R001 pp. 21–22].

| Model | Baseline nodes / seconds | Alternative nodes / seconds | Evidence |
|---|---|---|---|
| P0201 | 445 / 283.86 | Separate iterative 191 / 625.34, pivot 265 / 278.87 | [R001 pp. 21–22] |
| P0291 | 73 / 8.57 | Pivot 39 / 14.01 | [R001 pp. 21–22] |
| P2756 | 581 / 1,712.68 | Common five 551 / 1,839.40, two alternatives unfinished | [R001 pp. 21–22] |
| TSP43 | 565 / 657.67 | Common five 105 / 132.98 | [R001 pp. 21–22] |

*Co-signed.* In the separate seven-case comparison of additional original LP targets, five were faster, including c-fat-200-1 at 413 to 113 CPU seconds [D008 TR pp. 30–32]. On san200-0.9-3, 495 to 609 nodes coincided with 2,358 to 1,751 seconds [D008 TR pp. 30–32]. Conversely stein45 went from 1,335 to 1,789 seconds and 10teams from 1,490 seconds to a time or memory limit [D008 TR pp. 30–32].

**Pitfalls and interactions** · *Stated.* The author suggests that dominance detected before lifting can disappear in the full space [R001 pp. 14–15]. The pivot approach generated about five times as many cuts as the iterative one, adding handling cost, and the experiment paid for LP solver pivots [R001 pp. 23–24]. *Co-signed.* Searching alternate CGLP optima encountered degeneracy and forcing a multiplier to zero helped little [D008 TR pp. 26–27]. In another test on stein15 with its objective changed to Σ j x_j, the LP started at 35 with integer optimum 45, the five original mixed-integer Gomory cuts reached 39, five improved cuts reached 41.41, and keeping all 17 initial and intermediate rows gave the same solution as the final five [D009 pp. 23–25]. At ten rounds the bounds were 42.73 and 44.85 [D009 pp. 23–25].

**Test it** · *Inferred.* Use **Charge extra work to the whole search** to replay discarded candidates after lifting, compare final-only with all intermediate rows, and time row handling and later LP work at a fixed call frequency [R001 pp. 14–15, 21–24] [D009 pp. 23–25].

**Not in the record** · A validated direct depth-one implementation, transferable call frequency or safe angle threshold from the damaged expression is not in his public record used here [R001 pp. 15–17, 23–24].

<a id="search"></a>

## 3. Node selection and incumbent-sensitive work

### 3.1 Separate order, bounding time and pruning tests

**What and when** · *Co-signed.* The 1999 comparison uses problem-specific quadratic assignment (QAP) and job-shop scheduling (JSS) codes on a message-passing MEIKO system with 16 i860 processors [D006 pp. 7–10, 13–15].

**Build it**

1. Cross two local queue orders for minimization, lowest bound first and last-in first-out, with two times to compute a child bound [D006 pp. 2–5].
2. For the eager variant, bound children before storing them [D006 pp. 2–5]. For the lazy variant, enqueue with the valid parent lower bound and compare it with the latest incumbent at selection before computing the full child bound [D006 pp. 2–5].
3. In the historical parallel implementation, keep a pool per worker, exchange pool sizes on a ring after 128 iterations and rebalance [D006 pp. 7–8]. A local ordering can differ from a global best-first order and a different worker can improve the incumbent in the interim [D006 pp. 3–5, 7–8].
4. For the QAP example, compute a Gilmore–Lawler assignment bound and use reduced costs against the incumbent to exclude costly assignments [D006 pp. 8–9]. Force a pairing if a facility or location has a single remaining partner, recompute and repeat [D006 pp. 8–9]. Remove forcing first, then also remove reduced-cost exclusions at branching to obtain the pure comparison [D006 pp. 9, 12].
5. In the separate JSS example, start from a shifting bottleneck solution and take the maximum of the preemptive single-machine Jackson bounds [D006 p. 13]. For two operations on one machine, head₁+p₁+p₂+tail₂ exceeding the incumbent excludes order 1 before 2 for an improving schedule [D006 pp. 13–14]. Impose the reverse precedence, update heads and tails, and repeat [D006 pp. 13–14].

**What it gained, what it cost** · The QAP study uses five Nugent sizes, no symmetry reduction and a controlled start 2% above optimum [D006 pp. 8–10]. On Nugent 14, holding eager bounding and one processor fixed gives the following comparison [D006 pp. 9–10, 12].

| Enabled tests | Best-first nodes / seconds | Depth-first nodes / seconds | Evidence |
|---|---|---|---|
| Both | 144,634 / 156.74 | 107,397 / 108.84 | [D006 pp. 9–10] |
| No forcing | 145,538 / 161.3 | 111,084 / 115.19 | [D006 p. 12] |
| Pure | 194,785 / 199.60 | 267,392 / 249.76 | [D006 p. 12] |

The ordering preference reverses in the stripped code [D006 pp. 9–10, 12]. In the six-case parallel JSS table, LA20 on 16 processors uses 4,715 nodes in 9.53 seconds with lazy DFS and 1,956 nodes in 10.31 seconds with eager DFS [D006 pp. 14–15]. Individual reported speedups include 0.6 for LA17 eager DFS and 29.9 for LA22 lazy DFS [D006 p. 15].

**Pitfalls and interactions** · The QAP starting value uses knowledge of the optimum, and the pure comparison belongs to QAP [D006 pp. 8–10, 12–16]. The tests depend on the incumbent, so the work represented by one node can change with the search [D006 pp. 8–9, 13–16].

**Test it** · *Inferred.* Use **Separate the information a step needs from when it runs** with the two-by-two design, recording the incumbent at insertion and selection, avoided bound evaluations, forced decisions and final elapsed time [D006 pp. 2–5, 8–10, 12].

**Not in the record** · A general-purpose MIP queue implementation, a portable rebalance interval, a complete termination protocol or a stripped JSS replication is not in his public record used here [D006 pp. 7–8, 13–16].

<a id="bound-screen"></a>

### 3.2 Decide when to pay for a second bound

**What and when** · *Co-signed.* The August 1996 rectilinear QAP study needs its inexpensive Gilmore–Lawler bound (GLB) for branching. The authors test the incremental value of other bounds under two different stopping rules [D003 TR pp. 8, 10]. The distinction applies when a proposed expensive relaxation, propagation pass or lookahead also improves cases the cheap path would already have closed.

**Build it**

1. In the historical minimization code, test the inherited bound and compute a fresh bound only on survivors. Retain the GLB assignment information for branching [D003 TR pp. 8, 10].
2. In the quality trial, apply the candidate even where GLB would suffice, with all allotted iterations for iterative candidates [D003 TR p. 10]. *Inferred test.* Replay frozen node states in isolation. Preserve depth, domain, objective, incumbent and limits. Keep these extra calls out of the live run.
3. In the timed trial, try the candidate only when GLB has failed to close the node. The authors stop the iteration once the lower bound exceeds the current upper bound [D003 TR p. 10]. *Inferred implementation.* Use the solver's certified bound comparison and cutoff policy. Retain the strongest valid lower bound on the same domain. If the added routine times out without one, fall back to the baseline. A queue estimate has no pruning authority.

**What it gained, what it cost** · On Nugent 16, compare Table 6 with Tables 3 and 4. The Carraresi–Malucelli bound (CMB) wins on nodes bounded and loses on both timings [D003 TR pp. 2–3, 6, 12–13].

| Bound | Nodes bounded | One i860, seconds | 16 i860s, seconds |
|---|---:|---:|---:|
| GLB | 367,401 | 571.42 | 41.04 |
| CMB | 3,411 | 3,025.75 | 255.71 |

**Pitfalls and interactions** · The count table does not distinguish processors. Avoid dividing it into either clock as a measured per-call cost. For the larger instances, the CMB estimates of tree size used 200 paths. Its quality experiment used a separate 100-run sample [D003 TR pp. 11–13]. Whether quality holds with depth depends on the bound. For the study's two triangle decomposition bounds, above all the one built on the elimination bound (TELI), quality relative to GLB is high near the root of large instances and deteriorates with depth as the remaining assignment structure changes. The linear part comes to dominate and fewer triangles are left [D003 TR pp. 11, 14]. In the level tables the elimination bound on its own (ELI) loses quality with depth too, on sizes 20 to 30 [D003 TR pp. 15–16]. CMB is reported as stable, keeping its relative quality on all levels [D003 TR p. 11]. The tables still show it weakest at the root on every size tested, and on seven of the ten sizes it ends below a peak some levels down: on Nugent 30 it goes from 3.9% above GLB at the root to 11.8% at level 4 and 8.6% at level 10 [D003 TR pp. 15–16]. CMB's time per call falls rapidly with depth but stays the highest of the tested bounds [D003 TR pp. 14, 17].

**Test it** · *Inferred.* Use **Charge extra work to the whole search**. Record opportunities, cheap cutoffs, candidate calls, additional cutoffs, iterations to the first certificate and total downstream LP time by depth. For example, if the old code closes 80 of 100 states, another routine closing those same 80 plus 2 earns only 2 additional cutoffs on 20 survivors. Charge its timed cost on those 20. Compare the full solve with the added work disabled, then with a capped call on survivors. Keep the new path optional if its gains are confined to a narrow stratum.

**Not in the record** · A transferable depth threshold, modern MIP work budget or verified large-instance crossover [D003 TR pp. 11, 14, 17].

<a id="parallel"></a>

## 4. Parallel search, restart and tuning

### 4.1 Vary logical jobs and data visibility separately

**What and when** · *Team.* Timo Berthold presented the public ICMS 2016 deck crediting Perregaard and James Farmer [R002 p. 1]. Its diagrams and measurements concern Xpress 7.9 and 8.0 [R002 pp. 8–23].

**Build it**

1. In the older design, distinguish node dives and exchanges of nodes, solutions and statistics with a central pool from actual elapsed waiting [R002 pp. 8–13]. The diagrams contrast deterministic effort estimates with physical progress [R002 pp. 8–13].
2. In the described 8.0 design, represent node solves or parallel heuristics as jobs, with more logical tasks than physical system threads available to schedule [R002 pp. 17–20].
3. Let the scheduler determine event order and data delivery, using a trailing read barrier for each task so only part of the history is readable [R002 pp. 17–21, 26]. Distinguish that read point from the worker's wall-clock execution interval [R002 pp. 19–21].
4. The deck associates deterministic replay with task count while allowing a change in system thread count [R002 p. 26]. Opportunistic operation relaxes event ordering [R002 p. 18].

**What it gained, what it cost** · The team's usage measure divides summed thread time by elapsed time, giving thread equivalents [R002 pp. 14–16]. With 40 threads on 205 MIPLIB 2010 Easy/Solvable cases, it rose from 15.13 in 7.9 to 18.81 in 8.0 [R002 pp. 14–16]. For the 117 cases with at least 10,000 nodes it rose from 16.51 to 23.55 [R002 pp. 14–16].

The 12-thread tables below report usage and relative speed on separate long-tree samples with at least 10,000 nodes [R002 pp. 22–23].

| Sweep | Setting | Usage | Relative speed | Evidence |
|---|---|---|---|---|
| Tasks, 123 cases | 8 | 5.92 | 1.00 | [R002 p. 22] |
| Tasks | 24 | 9.80 | 1.41 | [R002 p. 22] |
| Tasks | 32 | 10.10 | 1.39 | [R002 p. 22] |
| Tasks | 64 | 10.31 | 1.41 | [R002 p. 22] |
| Tasks | 256 | 9.70 | 1.09 | [R002 p. 22] |
| Delay, 117 cases | 1 | 2.84 | 1.00 | [R002 p. 23] |
| Delay | 100 | 10.24 | 2.33 | [R002 p. 23] |
| Delay | 250 | 10.42 | 2.04 | [R002 p. 23] |
| Delay | 1,000 | 10.34 | 2.31 | [R002 p. 23] |
| Delay | Infinity | 10.36 | 2.29 | [R002 p. 23] |

**Pitfalls and interactions** · In the delay sweep the greater usage at 250 than at 100 accompanies lower speed [R002 p. 23]. In the task sweep 256 tasks lose much of the improvement seen at 24 [R002 p. 22]. The displayed speed references differ between sweeps [R002 pp. 22–23].

**Test it** · Use **Separate the information a step needs from when it runs** for the distinct task-count and delay sweeps [R002 pp. 17–23, 26]. *Inferred test.* Replay the same logical tasks on one worker and then on several. Locate the first changed event or readable update before changing task count.

**Not in the record** · A complete scheduler, lock protocol, delay units, speed aggregation rule and current parameter mapping are not in his public record used here [R002 pp. 17–23, 26].

<a id="checkpoint"></a>

### 4.2 Recover every unfinished subtree after a transfer or restart

**What and when** · *Co-signed.* In ZRAM, the application emits children through a callback. The search layer operates on transferable subtree roots. The same representation supports persistence [D001 pp. 5–6] [D005 pp. 6–8]. Use this route when the answer changes after resuming a run. Deterministic event order is a separate requirement.

**Build it**

1. Separate immutable problem data from each pending root. In the QAP application the generator reads the incumbent bound and sends children to a receiver. A comparator and solution predicate complete the three application procedures [D001 p. 5].
2. An empty worker asks a randomly selected peer. A peer with at least two units shares work. Otherwise the request proceeds round robin [D005 p. 7]. *Inferred implementation.* Log the unit ID, parent, domain, sending and receiving worker and acknowledgement. Distinguish a transfer from a new branch.
3. ZRAM saves fixed data once. At the pause it brings load balancing to a known state, saves the work set and asks the search engine to save the upper bound. On restart it broadcasts the fixed data, redistributes the work and restores the bound [D001 p. 6] [D005 pp. 7–8].
4. *Inferred safety check.* At a quiescent boundary collect queued, running and in-transit work under an explicit ownership convention. Match each pending domain and its local restrictions to the restored one. Validate the incumbent in original space and recompute its objective before accepting its cutoff. Reject an incomplete snapshot and return to a known complete state. Rebuilding a missing subtree requires its parent domain and proof of what was already closed.

**What it gained, what it cost** · For nug17 on 16 Paragon processors, forwards became common near termination while the node rate stayed approximately level [D005 p. 11]. The runs benefited from an optimal starting solution. Startup itself duplicated work [D005 pp. 5–6, 9–10]. If payloads vary, measure bytes alongside request counts because the earlier communication proxy assumed constant message size [D001 p. 8].

**Pitfalls and interactions** · Matching queue lengths misses a replaced domain. Duplicate ownership can inflate work. A missing domain can lose the optimum. A proposed independent spot check searches selected subspaces for omitted qualifying solutions [D001 pp. 9–10]. Passing a sample leaves unchecked subspaces unresolved.

**Test it** · *Inferred.* Use **Separate the information a step needs from when it runs**. From this skill run `python scripts/check_frontier.py` ([source](../scripts/check_frontier.py)). The synthetic model minimizes 4x + 2y + z subject to 4x + 2y + z ≥ 3 for three binaries. Freeze a feasible incumbent 100 of cost 4 and four pending prefixes. Moving from two workers to three must retain the solution 011. Dropping prefix 01 gives a feasible but wrong answer of 4. The script also tests a duplicate, an altered prefix under the same ID and an infeasible incumbent. These checks assume a disjoint partition with no concurrent branching during the pause. For overlapping work or intentional replication, verify the union and the declared ownership policy.

**Not in the record** · A crash-safe persistence protocol, identical future search after redistribution, or vendor-specific MIP serialization [D001 pp. 5–6] [D005 pp. 7–8].

<a id="tuning"></a>

### 4.3 Separate parallel variability from tuning effects

**What and when** · *Co-signed.* The January 2007 Xpress report studies an easy group selected by the serial baseline, repeated parallel runs and separate tuned cases [D010 TR pp. 3, 8–10]. Its nondeterministic search predates the deterministic task study [D010 TR p. 8] [R002 pp. 17–21, 26].

**Build it**

1. Identify the selection rule. The baseline group uses 29 MIPLIB 2003 instances solved within an hour in serial mode. The report discusses three distinct controls for stopping and pruning [D010 TR p. 3]. *Inferred.* Record the actual gap stop and the relative and absolute cutoff policies in each build. Fix the target and validation rules before timing.
2. For the parallel comparison, separate barrier threads and search threads. Xpress 2006B used separate tree dives with a nondeterministic path. The authors ran ten repeats per instance with two MIP threads [D010 TR pp. 8–9].
3. Recover the complete tuning intervention. For rd-rplusc-21 the authors disabled cutting, heuristics and strong branching, used probing with dual estimates and selected by the sum of the pseudocost degradations. The report separately mentions branching on constraints [D010 TR pp. 16–17]. *Inferred.* First reproduce the bundle. Then ablate the filter, score and split object individually, retaining the same comparison budget.

**What it gained, what it cost** · Table 4 gives serial time and parallel mean ± standard deviation in seconds. On mzzv11 these are 359 and 445.1 ± 53.1. On air04 they are 36 and 16.8 ± 0.6 [D010 TR pp. 8–9]. Table 5 separately gives aflow30a 43 seconds by default and 15 tuned, with multiple controls changed [D010 TR pp. 9–10].

**Pitfalls and interactions** · Even a percentage can encode a convention. The authors count disctom as completely closed, while the LP optimum already equals the integer optimum and Table 2 shows −5,000 before and after cuts [D010 TR pp. 5–6]. For a new study report already-closed cases separately. The incremental fraction (after − before)/(optimum − before) is undefined there.

**Test it** · *Inferred.* Use **Charge extra work to the whole search**. Keep repeat IDs and lost solves. Compare one control alone, the bundle, and the bundle minus that control against the default. Validate outside the tuning set. A win only in the bundle supports investigating an interaction.

**Not in the record** · Raw repeat traces, a controlled causal effect of each setting, or a current vendor default [D010 TR pp. 8–10, 16–17].

<a id="symptoms"></a>

## 5. Symptom → first move

| Symptom (in a developer's words) | Likely component | First measurement | His documented move | Evidence |
|---|---|---|---|---|
| Barrier loses crossover and looks wasted | Concurrent LP | Was the barrier point available? | Retain the completed point for other uses | [D012 TR pp. 4–5] |
| A center suggests too many fixings | Presolve | Which region produced the point? | Separate the whole-region deduction from the optimal face | [D012 TR pp. 4–5] |
| A huge feasibility gain depends on a few solves | Start heuristic | Unique successes under the cap | Limit the auxiliary MIP and use it rarely | [D012 TR p. 6] |
| The separator objective is unbounded | CGLP | Which multipliers are normalized? | Bound the combined nonnegative multipliers | [D008 TR pp. 14–17, 19–20] |
| A smaller CGLP changes the bound | Restriction | Original coordinates versus multiplier columns | Compare one restriction at a time | [D008 TR pp. 23–26, 30–31] |
| More cuts leave a weaker relaxation | Projection and lifting | Which candidates were dominated before lifting? | Examine lost dominance after lifting | [R001 pp. 14–15] |
| Alternate bases yield the same row | Cut diversification | Distinct projected rows per basis | Try adjacent original LP targets | [D008 TR pp. 26–27] |
| A row with zeros seems to stall | Pivot pricing | u and v sign partitions | Examine the separate tie rules and omitted perturbation | [D009 pp. 20–21] |
| Fewer pivots take longer | Implicit separation | Matched elapsed time and bound | Compare against the seeded explicit LP | [D009 pp. 21–23] |
| Keeping every intermediate cut grows the LP | Row selection | Last-only versus all-row solution | Compare five improved rows with all 17 on modified stein15 | [D009 pp. 23–25] |
| A stronger root leaves a slower tree | Separation frequency | Row handling, nodes and time | Compare fixed-frequency tree runs | [R001 pp. 21–24] |
| A supposedly better selector loses | Pruning interaction | Ranking with and without forcing | Strip forcing, then reduced-cost tests | [D006 pp. 8–10, 12] |
| Fewer tree nodes take longer | Child bounding | Timing with eager and lazy DFS | Cross order with time of bounding | [D006 pp. 2–5, 15] |
| An expensive bound wins on nodes but loses elapsed time | [Bound screening](#bound-screen) | How many candidates survive the cheap test? | Separate full-effort quality and early-stop trials | [D003 TR pp. 10–13] |
| Changing workers on resume changes the answer | [Checkpoint](#checkpoint) | Which unfinished root vanished or changed domain? | Persist pending work and the upper bound at a known state | [D005 pp. 7–8] |
| Work requests spike near the end | [Load balancing](#checkpoint) | Node rate and forwards in the same interval | Split requests and forwards by search phase | [D005 p. 11] |
| A parallel speedup disappears on rerun | [Parallel tuning](#tuning) | Full configuration and replicate spread | Repeat nondeterministic tree searches | [D010 TR pp. 8–9] |
| Deterministic jobs wait for work | Parallel scheduling | Logical tasks per system worker | Supply extra logical tasks and partial data | [R002 pp. 17–21] |
| More busy threads deliver less speed | Read delay | Usage and relative speed at the same worker count | Sweep delay separately from task count | [R002 pp. 22–23] |

## 6. How the performance work is organised

- **Keep the cost unit visible.** The 1997 runs change a separator with a fixed historical solver, the 2003 comparison times a selected root experiment, and the barrier report distinguishes first LP, first feasible solution and proof [R001 pp. 12, 21–24] [D009 pp. 21–23] [D012 TR pp. 5–7].
- **Locate the interaction.** The QAP comparison removes tests in sequence, while the parallel deck varies logical tasks and read delay on separate samples [D006 pp. 8–10, 12] [R002 pp. 22–23].
- **Choose the next investment.** *Inferred.* If the cut bound already deteriorates, recover the lifted survivors before speeding up pivots [R001 pp. 14–15] [D009 pp. 21–23]. *Inferred.* If root gains vanish by proof, compare shared setup and downstream work before adding another consumer [D012 TR pp. 5–7]. *Inferred.* If workers are occupied but progress stalls, vary information delay at fixed logical work before adding workers [R002 pp. 17–23].
- **Keep the release question separate.** *Inferred.* Apply Workflow D in the [skill](../SKILL.md) to a fresh matched suite, retaining the failed cases and their resource limits as in the historical comparisons [R001 pp. 21–24] [D008 TR pp. 30–32].

## 7. What did not work

- *Stated.* A deeper walk could find more cuts yet worsen the bound, and managing extra rows could consume gains from smaller trees [R001 pp. 14–15, 21–24].
- *Co-signed.* Seeking different cuts at alternate CGLP optima encountered degeneracy, and extra original targets reached a resource limit on 10teams [D008 TR pp. 26–27, 30–32].
- *Co-signed.* Implicit pivots lost elapsed time on genova6xs and stein45 despite lower pivot counts [D009 pp. 21–23].
- *Co-signed.* Eager best-first lost the enhanced Nugent 14 comparison even though it won in the pure code [D006 pp. 9–10, 12].
- *Team.* The highest usage among the listed delays was slower than a lower-usage setting [R002 p. 23].

## 8. Limits of this playbook

The [reading map](sources/publications/scholar.md) distinguishes manuscript versions and partial readings. The paged material covers historical experiments [R001 pp. 12, 21–24] [D006 pp. 7–16] [D008 TR pp. 23–27, 30–32] [D009 pp. 21–25] [R002 pp. 8–23] [D012 TR pp. 4–7]. It gives no contemporary closed-code guarantee. The conference numbers are team reports [R002 pp. 14–16, 22–23]. No chapter-only detail, patent claim, unchecked caption or private account is used. This guide provides no independent timing reproduction and no universal defaults.
