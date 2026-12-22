# Timo Berthold · Solver developer playbook

> 2026-12-12 · Targeted engineering pass on two theses, six reports, a conference paper and four preprints. Nine full readings and four partial readings. No talk, deck or patent evidence. The [card key](research/09-evidence-ledger.md#card-key) resolves IDs and file pages. *Stated* identifies a solo account, *co-signed* a joint publication, *practice* a reported implementation or comparison and *inferred* an editorial test or qualification. The [research methods](../SKILL.md#core-research-methods) decide whether to adopt a change. This file gives the construction and failure evidence.

## How to use this playbook

**Proposed regression check.** For a missed call, replay the same state immediately on each side of the first failed guard with other gates unchanged. For a slow call, retain rejected candidates and time spent setting up. Keep build, limits, seed, clock and tolerances fixed across paired runs.

- For a first incumbent choose [pre-root propagation](#pre-root), [rounding and diving](#dives), [the pump](#pump) or [a center-guided start](#center) by what information is already available.
- Separate [a diagnostic RENS solve](#rens) from [a scheduled call](#budget). Use [incumbent neighborhoods](#improve) once their input exists.
- For repair across workers open [the portfolio](#workers). For claims about performance start with [incumbent trajectories](#integral) and [reliability](#numerics).
- For a stalled pump use [multiple references](#multi-pump). For a child returning both solutions and conflicts use [local Rapid Learning](#local-learning).
- For early quality use [the confined integral](#confined). For tree separation use [the decision after root](#tree-cuts). For a contradiction that vanishes on aggregation use [reason reduction](#cut-conflicts).
- For an unexplained failure, start with [the symptom table](#symptoms). Read the cost and the negative case before proposing a default.
- Each **Test it** is an inferred experiment linked to a named skill method. **Not in the record** means absent from the cited public material reviewed here. Recheck the target revision for production behavior.

## 1. Before the initial LP

<a id="pre-root"></a>
### 1.1 Shift-and-Propagate

**What and when** — *Co-signed, practice.* Berthold and Hendel's 2013 SCIP 3.0 study targets the wait before an optimal root LP solution, using local propagation and a conditional final LP [R002 pp. 3–4, 8–10, 13–14].

**Build it**

1. Express rows as Ax ≤ b [R002 p. 3]. Shift finite lower bounds to zero, negate and shift upper-bounded variables without a finite lower bound, and split free variables [R002 p. 9]. Keep enough information to reverse every change [R002 pp. 9, 12, 14].
2. For each row subtract the minimum continuous contribution from the right-hand side [R002 p. 9]. Start the integer assignment at transformed zero [R002 p. 9]. Store the residual right-hand sides and order integer columns by decreasing initial number of incident violated rows [R002 pp. 9–10, 14].
3. For the selected column, a violated row with negative coefficient a becomes feasible at `ceil(b/a)`, contributing −1 [R002 pp. 10–11]. A satisfied row with positive a first breaks at `floor(b/a)+1`, contributing +1 [R002 pp. 10–11]. Use the current residual b and retain only steps inside the integer domain [R002 pp. 10–11].
4. Sort by step, combine ties, then inspect the cumulative change, starting from zero [R002 pp. 10–11]. Retain the earliest strict minimum and include the last group [R002 p. 11]. In Example 4.2 the net change at 1 is zero and at 2 it is −1 [R002 pp. 12–13]. Propagation and retransformation give (2,2,1) [R002 pp. 10–13].
5. Probe the fixing and propagate [R002 pp. 11, 14]. Undo one level if any domain empties [R002 pp. 11, 14]. For a failed endpoint, exclude that endpoint locally and propagate again, stopping on another contradiction [R002 pp. 11–12, 14]. Defer failed variables so the selector runs at most once per variable [R002 p. 12]. Bound backtracking [R002 pp. 11–12, 14].
6. Reestablish the zero origin after domain changes [R002 pp. 12, 14]. When all rows permit the remaining transformed zeros, undo the transformations [R002 p. 14]. For mixed models fix the integers and solve the remaining LP, rejecting infeasible completion [R002 pp. 9, 14]. Pure integer models skip this final solve [R002 pp. 9–10, 12, 14].

**What it gained, what it cost** — In SCIP 3.0 with SoPlex 1.7.0, the three MIPLIB collections give 164 measured cases after exclusions [R002 pp. 13, 24–27]. After root, propagation alone, the existing rounding and improvement group, and both found solutions on 85, 60 and 96 respectively [R002 pp. 16–17]. Average gaps were 85.05%, 81.40% and 70.27%, including 100% on missing solutions [R002 pp. 13, 17]. Geometric overall root times including presolve were 2.40, 2.36 and 2.41 seconds [R002 pp. 13, 16–17, 24–27].

**Pitfalls and interactions** — In the separate cut-disabled order comparison, decreasing violation incidence found 88 versus 84 with random order, but took 1.21 versus 1.17 seconds in geometric heuristic time [R002 p. 15]. On rail507 it could spend 3,600 seconds failing while the LP needed about ten seconds [R002 p. 15]. Limiting cutoffs to ten reduced this attempt to 8.25 seconds without producing a standalone solution there [R002 pp. 16, 24–27]. Both propagation and final LP iterations can dominate [R002 pp. 15–16, 24–27].

**Test it** — *Inferred.* Use **Knock out the plugin and its family** with the three root arms, breaking elapsed time into propagation, backtracking and continuous completion to distinguish the two long tails [R002 pp. 15–17].

**Not in the record** — A portable backtrack limit or evidence that each row's relaxed continuous choice can be recovered simultaneously [R002 pp. 9–10, 14–16].

## 2. At a relaxation point

<a id="dives"></a>
### 2.1 Cheap rounding and LP dives

**What and when** — *Stated, practice.* The 2006 diploma compares existing SCIP divers, crediting Achterberg for the simple dives [H001 pp. 23–24]. The experimental software is SCIP 0.82b with CPLEX 10.0 LPs [H001 pp. 17–19].

**Build it**

1. For rows written ≤, positive coefficients can lock movement up and negative coefficients can lock movement down [H001 pp. 11–13]. If all remaining fractional integers have a safe rounding direction, exploit it instead of buying more LP iterations [H001 pp. 11–13, 23–26].
2. Among fractional integers prefer binaries [H001 pp. 25–26]. A fractionality score favors proximity to an integer, a coefficient score favors few positive directional locks, and vectorlength considers objective deterioration per affected row [H001 pp. 25–26, 28]. Guided diving requires a feasible reference [H001 pp. 25–26, 28]. Pseudocost choices require observations [H001 pp. 25–26, 28].
3. For an upward step raise the lower bound to the ceiling, and for a downward step lower the upper bound to the floor as in Algorithm 1 [H001 pp. 23–26]. Reoptimize after each bound change, typically with dual simplex [H001 pp. 23–26].
4. Stop on infeasibility, an LP unable to improve the current incumbent, or exhausted work [H001 pp. 23–26]. Before any incumbent the minimization bound in the algorithm is infinite [H001 pp. 23–26]. Its minimum-length and shrinking-fractionality exceptions concern effort [H001 pp. 23–26].

**What it gained, what it cost** — On the 129-case root comparison, coefficient, fractional and vectorlength diving found 71, 68 and 93 solutions, with 1, 2 and 12 exclusive hits [H001 pp. 28–29]. Their accumulated times were 834.6, 700.2 and 2,370.7 seconds [H001 pp. 17–19, 28–29].

**Pitfalls and interactions** — In the separate portfolio study on 32 hard instances, 26 had incumbents by default, 29 without vectorlength, 23 without any dives and 17 without heuristics [H001 pp. 80–81]. Single-deletion and family-deletion results point in different directions [H001 pp. 77–83].

**Test it** — *Inferred.* Apply **Knock out the plugin and its family**, add one less-frequent dive policy and track first, exclusive and later displaced solutions against the accumulated LP bill [H001 pp. 28–29, 77–83].

**Not in the record** — A unique resolution of the initial-versus-updated fractional count in the progress exception, or an uncontested direction for the vectorlength timing effect in the diploma's individual-removal discussion [H001 pp. 23–26, 79].

<a id="pump"></a>
### 2.2 Objective feasibility pump

**What and when** — *Stated, practice.* The 2006 diploma describes integration of an objective-aware pump [H001 pp. 29, 31–37]. The 2007 survey credits the modification to Achterberg and Berthold [R001 pp. 3–4].

**Build it**

1. Alternate rounded targets and LP projection [H001 pp. 29, 31–35]. Use distance on a set S, beginning with binaries and moving to all integers as needed [H001 pp. 31–35]. For a target at a bound the absolute distance is linear over the domain [H001 pp. 31–35]. Interior integer targets require absolute-deviation auxiliaries [H001 pp. 29, 31–35].
2. For nonzero original cost c combine distance and original objective as `(1−α)Δ + α sqrt(|S|) cᵀx / ‖c‖₂` [H001 pp. 31–35]. Decay α geometrically by φ [H001 pp. 31–35]. With zero objective use the plain pump [H001 pp. 31–35].
3. Store the rounded target **and** α [H001 pp. 31–35]. On an immediate repeat flip highly fractional variables [H001 pp. 31–35]. For a previously visited target, inspect whether the weight fell by at most δα before treating it as a cycle and perturbing [H001 pp. 31–35]. Check the fractionality window and stage work limits separately [H001 pp. 31–35].
4. For the historical comparison use α₀ = 1 for the objective versions, δα = 0.005, 10–30 flips from candidates with fractionality greater than 0.02, stage iteration caps 10,000 and 2,000 and stall controls 70 and 600 [H001 pp. 35–36]. The final first-feasible distance MIP was disabled [H001 pp. 31–36].

**What it gained, what it cost** — This separate 121-case experiment used Bertacco–Fischetti–Lodi code and CPLEX 9.03 [H001 pp. 35–36]. The original, φ = 0.95 and φ = 0.999 found 90, 92 and 25 solutions [H001 pp. 35–36]. Reported geometric times were 4.7, 5.6 and 9.1 seconds [H001 pp. 35–36]. On the 75-case gap comparison the first two gave 106.7% and 37.8% under the earlier relative gap definition [H001 pp. 12, 35–36].

**Pitfalls and interactions** — The slower decay loses feasible hits in this test [H001 pp. 35–36]. The 2006 gap can exceed 100% [H001 pp. 12, 35–36]. The later integral uses a bounded gap [R003 pp. 4–5].

**Test it** — *Inferred.* Use **Choose the search by the point available** to replay the repeated target with and without weight-aware cycle detection, holding stage caps fixed and logging rounds, flips, stalls, quality and timing [H001 pp. 31–36].

**Not in the record** — A transferable optimal decay or proof-time effect deducible from this separate pump comparison [H001 pp. 35–36].

<a id="center"></a>
### 2.3 Center-guided first feasibility

**What and when** — *Co-signed, practice.* The 2017 Xpress report describes a rare and expensive start for cases where first feasibility is particularly hard [R004 pp. 4–6].

**Build it**

1. Identify the point [R004 pp. 4–6]. Barrier for the original LP objective can yield a central point on the optimal face before crossover [R004 pp. 4–5]. The Section 4 search uses a center of the entire relaxation [R004 pp. 4–6].
2. Bias an auxiliary objective toward likely binary directions, with stronger preference near the favored bound [R004 p. 6]. Tentatively fix some especially near-bound variables [R004 p. 6]. Use strict limits on the resulting MIP [R004 p. 6].
3. Account for center computation jointly when presolve or branching also consumes it [R004 pp. 6–7]. The report allows that other interior points might work as search guides, while its full-region fixing argument needs stronger information [R004 pp. 5–7].

**What it gained, what it cost** — The authors report 40% overall speedup on Mittelmann's Feasibility benchmark, driven by a few unique hits before expiry [R004 p. 6]. The whole collection of barrier applications has a separate reported 10% proof speedup, three additional MIPLIB 2010 solves, 6% fewer nodes and 9% lower primal-dual integral [R004 pp. 6–7].

**Pitfalls and interactions** — Near-bound choices may be mutually incompatible [R004 p. 6]. This search discards the original objective and can solve a child nearly as large as the original [R004 p. 6].

**Test it** — *Inferred.* Apply **Price the restricted solve before launching it** to center computation alone, the added search and all consumers together, listing the sole hits that drive the benchmark [R004 pp. 6–7].

**Not in the record** — Exact trigger, coefficients, near-bound tolerance, numerical work cap, complete benchmark manifest or current closed implementation [R004 pp. 4–7].

<a id="multi-pump"></a>
### 2.4 Separate pump projection, scaling and multi-reference RENS

**What and when** — *Co-signed.* A pump has two histories. Integer targets can violate the LP, while LP-feasible points can be fractional [R008 pp. 4–5]. Use them for different jobs.

**Build it**

1. For projection in Stages 1–2, minimize a weighted sum of individual L1 distances over the active integer coordinates, optionally blended with the original objective. Keep a separate absolute-distance term for each interior target and coordinate. Averaging targets first can yield a fractional target [R008 pp. 5–6, 8–9]. For each earlier integer target, sum its violations over all constraints. Select the two targets with the lowest totals. The authors use weight 0.5 for the current integer target and weights 0.25 and 0.125 for the two selected targets [R008 p. 9].
2. A repeat can trigger reweighting, or one iteration with just the current target before restarting [R008 p. 9]. For the separate scaling trial, equation (9) multiplies the original objective by `α × distance(previous LP, current target) / abs(previous LP objective)`, with distance term weight `1−α` [R008 p. 10]. *Inferred.* If the denominator is numerically zero, use a predeclared finite fallback such as distance alone and count the event.
3. For mRENS after a stalled pump, select **LP-feasible** points. For integer j intersect the input domain with `[floor(min x_j), ceil(max x_j)]` over those points. Preserve continuous freedom, model rows and original objective. If the initial LP point participates, this contains its RENS box [R008 p. 7].
4. A successful child skips ordinary Stage 3. On failure charge the child and give Stage 3 only the remaining time. This order, mRENS first and Stage 3 only after a failure, is behind the mRENS results in Tables 1, 3 and 4 [R008 pp. 12–14]. The embedded experiment uses 20 pump iterations and a 500-node limit for each child stage [R008 pp. 10–12]. The standalone experiment of Table 4 keeps that node limit and allows 10,000 iterations in Stage 1 and 2,000 in Stage 2 [R008 pp. 10–11]. To use mRENS instead of Stage 3’s enumeration, the cheaper alternative the authors suggest for embedded pumps, leave Stage 3 out and accept that a failed child ends the pump without a solution [R008 p. 12].

**What it gained, what it cost** — In the Xpress study with 283 instances and three seeds, 153 instances had no pump hit within the short budget. Among those failures the mRENS chain changed the reported gap from 35.88% to 20.87% and time from 5.54 to 5.78 seconds versus Stage 3 alone. Those seconds are for the whole pump, Stages 1 and 2 included. In the sub-MIP stages alone the means are 1.80 seconds for Stage 3 and 1.83 for mRENS and its Stage 3 fallback combined, so the box in front did not make that part cheaper [R008 pp. 11–12]. The reported 0.67 seconds times mRENS alone, against the 1.80 of Stage 3 under the same node limit. The means use shift one on the subset solved by at least one comparator [R008 pp. 11–12]. Within the chain mRENS itself gave all-seed hits on 54% of those failures, against 83% (127 of 153) for Stage 3 alone and 86% (131 of 153) for the whole chain [R008 p. 12].

From these runs the authors draw two conclusions about the cost of Stage 3. Citing the shorter time of mRENS, they suggest it as an alternative in embedded pumps, with no guarantee of a feasible box [R008 p. 12]. With 500 nodes per child stage, the limit in both the embedded and the standalone tests, sub-MIP time also stayed below the time of Stages 1 and 2 on average in all three arms of Table 1 (Stage 3 alone, behind RENS, behind mRENS). They take this as support for affording Stage 3, with appropriate limits, even in an embedded pump [R008 pp. 11–12].

Table 3’s scaling plus mRENS comparison across the full set, the authors’ final embedded setting with Stage 3 still behind mRENS, increased all-seed hits from 256 to 259 and zero-hit cases from 10 to 13. That setting lowered the mean gap from 25.56 to 18.06% and mean time from 4.26 to 4.09 seconds against the pump with Stage 3 alone [R008 p. 13]. In the standalone Table 4, again against Stage 3 alone, the chain with the new scaling and three integer targets lowered the mean gap from 21.27 to 20.94% and mean time from 6.41 to 6.19 seconds, with zero-hit cases up from 9 to 11 [R008 p. 14].

**Pitfalls and interactions** — The weighted-distance integrality result concerns minimization over unrestricted real space [R008 pp. 8–9]. *Inferred.* Add the relaxation row `x ≥ 0.5` to a one-binary model targeting zero and the nearest LP point is fractional. A broader box can still fail [R008 pp. 7, 12].

**Test it** — *Inferred, Methods 1–3.* With initial coordinate 1.2 and later 3.1, check for [1,2] versus [1,4]. With just the later point the box becomes [3,4]. Preserve original bounds in every case. Freeze the trajectory for this test. Then compare projection changes without enumeration, Stage 3 alone, mRENS alone and the fallback chain under one end-to-end budget [R008 pp. 7, 12–14]. Vary the node limit separately, since the study uses 500 throughout [R008 p. 11].

**Not in the record** — Equation (9) supplies no zero-denominator policy [R008 p. 10]. No table runs mRENS without Stage 3 behind it or compares node limits [R008 pp. 12–14]. A solver-wide proof-time benefit cannot be read off these heuristic tables [R008 pp. 11–14].

## 3. Restricted solves before or after the first solution

<a id="rens"></a>
### 3.1 RENS as a controlled rounding diagnostic

**What and when** — *Stated, practice.* The 2006 SCIP diploma study uses RENS to ask whether a particular relaxation point admits any feasible pure rounding [H001 pp. 37–40]. The 2014 doctoral comparison requires no incumbent for this search [H002 pp. 107–110, 115].

**Build it**

1. Save one LP optimum, its variable mapping, whether cuts have been separated and the model defining feasibility [H002 pp. 107–110, 114]. The 2014 comparison uses the single optimum supplied by SoPlex in each condition [H002 pp. 107–110, 114].
2. Retain the original constraints, objective and continuous domains. Intersect every discrete domain with `[floor(x̄ⱼ), ceil(x̄ⱼ)]` [H001 pp. 37–40]. Integral coordinates are fixed and each other integer coordinate has at most two adjacent choices [H002 pp. 107–110].
3. For the diagnostic, remove minimum fixing requirements and child node limits but retain the thesis’s two-hour cap per child [H002 p. 114]. Record time before the call, initial integer fixing fraction, all-variable fraction after child presolve, child time, nodes, solution and node of discovery [H002 pp. 114–116].
4. Separate optimal rounding, feasible rounding with search unfinished, proven absence of a rounding and unresolved absence at limit [H002 pp. 116–119]. A proof concerns this restricted problem [H002 pp. 107–110]. Being the best rounding does not by itself establish global optimality [H002 pp. 107–110, 116–119].
5. Compare before and after separation, then test Simple Rounding, Rounding and ZI Round on the same post-cut point [H002 pp. 114–119, 122–123].

**What it gained, what it cost** — In SCIP 2.1.1.1 with SoPlex 1.6.0, the MIP sample includes 159 models from MIPLIB 3.0, 2003 and the 2010 benchmark after six integral LPs, a slow LP and two failed LP solves were excluded [H002 p. 113].

- After versus before cuts, mean integral fractions were 71.7% versus 73.6%, feasible roundings 95 versus 80 and original optima 34 versus 20 [H002 pp. 117–119]. Shifted geometric summaries were 814.4 versus 719.9 nodes and 22.6 versus 21.7 seconds, with the cost of separation affecting the comparison [H002 pp. 116–119].
- The three cheap rules in the order above found 27, 36 and 37 feasible points versus 95 for post-cut RENS [H002 pp. 122–123]. The longest of those cheap attempts took 0.09 seconds [H002 pp. 122–123].
- The Table B.6 recount under the page 116 convention gives 80 optimal roundings, 15 feasible at limit, 63 missing without a limit and one missing at limit [H002 pp. 116, 275–277]. The text groups 64 as infeasible yet identifies neos-1601936 as unresolved [H002 pp. 118–119]. Table B.7 before cuts gives 67, 13, 76 and 3 in those same cells [H002 pp. 116–119, 275–277, 279–281].
- In a separate 2006 one-hour study, 82 of 129 yielded a rounding, with 69 proven best and 13 unfinished [H001 pp. 39–40]. Of the remaining cases, 44 had no feasible rounding by proof and three remained unknown [H001 pp. 39–40]. The 16 timeouts therefore include both 13 hits and three misses [H001 pp. 39–40].

**Pitfalls and interactions** — With all discrete variables binary and fractional, this box can preserve the entire parent [H002 pp. 107–110]. Wide general integers can still lose values even when none is fixed [H002 pp. 107–110]. *Inferred.* Adding an improvement cutoff changes the question, so failure of such a child cannot rule out every feasible rounding [H002 pp. 107–110, 115–116].

**Test it** — *Inferred.* Use **Choose the search by the point available** and compare unsuccessful fast rounding against the four diagnostic outcomes on exactly the same point before redesigning the rule [H002 pp. 114–116, 122–123].

**Not in the record** — Sensitivity over alternative optimal LP solutions in this trial or a generic conclusion for every basis [H002 p. 114].

<a id="budget"></a>
### 3.2 RENS as a scheduled plugin

**What and when** — *Stated, practice.* A complete solver must decide how much of the diagnostic search it can afford [H002 pp. 111–116]. The 2014 SCIP study aims for an early primal gain without overall deterioration [H002 pp. 111–116].

**Build it**

1. In the Chapter 7 integrated MIP setup, take the LP after separation [H002 pp. 123–124]. Require at least 50% of discrete variables fixed [H002 pp. 123–124]. After child presolve require at least 25% of **all** variables fixed [H002 pp. 111–112, 123–124]. Propagation may fix continuous variables too [H002 pp. 111–112, 123–124].
2. Keep counters for parent nodes N, previous improving contributions I, previous calls C and cumulative child nodes U for the reported stall allowance in nodes [H002 p. 112].

   ```text
   s = (I + 1) / (C + 1)
   stall = 0.3 * N * s - U + 500 - 100 * C
   ```

3. Debit 100 per earlier setup even when its search was short and offset the cost of the first few calls by 500 nodes [H002 p. 112]. Skip an insufficient allowance [H002 p. 112]. The stall limit counts nodes without improvement **in the child** [H002 p. 112]. The trial also imposes an independent hard cap of 5,000 total nodes [H002 pp. 123–124].
4. Reduce or disable separation, strong branching, conflict analysis, pairwise constraint presolve, probing and other LNS [H002 p. 112]. The historical configuration uses inference branching and best estimate search [H002 p. 112].
5. Compare off, root at most once and eligibility every tenth **depth** [H002 p. 124]. Nearby nodes can have similar LP optima [H002 pp. 112–113]. An inadequate root fixing fraction can improve deeper in the tree [H002 pp. 112–113, 124].

**What it gained, what it cost** — For the SCIP 2.1.1.1 experiment, root RENS was called on 124 instances, found a solution on 63 and delivered the best at root on 61 [H002 pp. 113, 123–124]. The tree version was called on 154 and found a solution on 87 [H002 pp. 123–124]. These are instance counts with at least one event [H002 pp. 123–124]. Table 7.2 says 160 MIPs while Table B.13 has 159 instance rows [H002 pp. 113, 123–124, 295–297].

- Off, root and tree give 11,248, 10,390 and 10,346 nodes and 377.2, 366.3 and 365.8 seconds, shifted geometric means with shifts 100 nodes and 10 seconds [H002 pp. 116, 123]. Timeout primal bounds improved/worsened versus off on 8/2 cases with root and 9/2 with tree [H002 pp. 116, 123–125].
- Keep the 2006 SCIP 0.82b experiment separate [H001 pp. 17–19, 41]. Its limits were 10,000 total and a fixed 500 stalling nodes [H001 p. 41]. Its easy-set geometric times were 36.7, 35.9 and 36.3 seconds [H001 p. 41]. The hard-set root comparison improved six primal bounds and worsened four [H001 pp. 17–19, 41].

**Pitfalls and interactions** — In the 2014 study eleven heuristics compete at root and only Undercover has lower priority [H002 p. 124]. Earlier solutions can already beat the best possible rounding, trigger dual reductions that change the LP, or finish the solve [H002 p. 124]. A high discrete fixing fraction can still leave most of an expensive LP [H002 pp. 111–112, 117, 124].

**Test it** — *Inferred.* Use **Price the restricted solve before launching it** and **Knock out the plugin and its family** to separate budget skips, child costs, finds, parent improvements and proof regressions in off/root/tree runs [H002 pp. 112–116, 123–125].

**Not in the record** — The exact integer rounding rule and minimum launch threshold for the expression on page 112, or a guarantee of the same accounting in another version [H002 p. 112].

<a id="local-learning"></a>
### 3.3 Local Rapid Learning on a pure integer subproblem

**What and when** — *Co-signed.* A small propagation search can return a solution, conflicts, bound changes and inference history. The joint study targets pure integer problems, including general integers [R005 pp. 3–4, 14, 17].

**Build it**

1. At an eligible node copy its problem to a child. The study disables LP solving and uses depth-first inference branching, value-specific history and one UIP. The child node cap is `min(5000, max(500, parent simplex iterations so far))` [R005 pp. 9–10].
2. Treat the root as a separate scheduling case. The tested sequence continues at depths 5, 20, 80, 320, … . For the degeneracy strategy, activate when more than 80% of nonbasics are dual degenerate or the variable-to-constraint ratio of the optimal face exceeds 2 [R005 pp. 12–14]. These are study parameters.
3. Collect conflicts spanning at most 5% of variables and transfer at most ten, favoring short and linearly representable ones [R005 pp. 10, 14]. The child starts with the parent path already in force. Its reasons can omit those assumptions. Attach the resulting bounds and conflicts locally [R005 p. 11]. *Inferred.* Recheck any candidate on the parent model before making it a global incumbent.

**What it gained, what it cost** — SCIP 6.0, 71 pure integer models × five seeds, one hour. The strategy without eligibility checks explored fewer nodes than default (ratio 0.781) but was slower (1.200), solving 299 versus 304 cases. The degeneracy strategy solved 306 with time ratio 0.943. Time and node shifts were 1 and 100 [R005 pp. 14–16]. Switching to the degeneracy baseline, suppressing primal transfer raised time by 9.9%, suppressing conflict transfer by 4.4% [R005 pp. 16–17].

**Pitfalls and interactions** — Node switching incurs costs even after the child returns [R005 p. 11]. A node reduction does not pay for those costs automatically [R005 pp. 15–16].

**Test it** — *Inferred, Methods 2–3.* Give a sibling a feasible witness that violates the child-only deduction. Verify that leaving the subtree restores its bounds and removes that restriction. Then vary transfers individually. Log child work, import size, switching time, propagation, accepted solutions and proof time [R005 pp. 11, 16–17].

**Not in the record** — General lifting of these local conflicts and extension to mixed continuous models were future work [R005 pp. 11, 17].

## 4. When feasible references exist

<a id="improve"></a>
### 4.1 RINS, local branching and mutation

**What and when** — *Stated, practice.* The 2006 SCIP comparison tests one improvement neighborhood per run [H001 pp. 74–76]. RINS is credited to Danna, Rothberg and Le Pape [H001 pp. 62–63, 67–69, 83].

**Build it**

1. Wait for a feasible incumbent [H001 pp. 67–69, 74–76]. For RINS, compare each integer's value in the current LP optimum with its incumbent value and fix agreements in a copy [H001 pp. 67–69]. At the same relaxation point and with the same integrality test, RENS fixes at least as many integer coordinates, but the basic RINS restriction preserves the incumbent before extra restrictions [H002 p. 115].
2. For binary local branching instead restrict the number of flips relative to one feasible point [H001 pp. 62–63]. For mutation fix a random portion of integer coordinates to one feasible assignment [H001 pp. 62–63, 74].
3. Add an improvement requirement and limit work [H001 pp. 67–69, 74–76]. In this test the controls were depth 10 then every 30 levels, a 200-parent-node delay after incumbent change, ε = 0.01 and 5,000 child nodes [H001 pp. 74–76]. The local branching radius was 18, the RINS minimum fixing rate zero, and the mutation fraction 0.8 [H001 pp. 67–69, 74–76].

**What it gained, what it cost** — The comparison excludes 40 quickly solved cases [H001 pp. 74–76]. For the remaining 57 easy instances, baseline without improvement LNS, local branching, RINS and mutation give geometric times of 57.9, 60.9, 57.2 and 57.8 seconds [H001 pp. 74–76]. The latter three spend 3.1, 2.1 and 1.6 seconds on the heuristic [H001 pp. 74–76]. Six hard cases never supplied an incumbent, hence no calls [H001 pp. 74–76].

**Pitfalls and interactions** — Adjacent LPs can reproduce the same agreements, while a distant LP may change them even with the same incumbent [H001 pp. 67–69]. *Inferred.* Under minimization, multiplying a negative incumbent by 1−ε in the printed cutoff can permit deterioration, so test both signs and zero using the parent’s objective convention [H001 pp. 67–69].

**Test it** — *Inferred.* Use **Choose the search by the point available** with a separate no-incumbent count and **Price the restricted solve before launching it** with a count of distinct agreement sets and accepted improvements [H001 pp. 67–69, 74–76].

**Not in the record** — A portable improvement tolerance, or evidence that additional neighborhood combinations will help a fresh build [H001 pp. 74–76].

### 4.2 Crossover and repeated parents

**What and when** — *Stated, practice.* The 2006 diploma describes a SCIP 0.82b crossover implementation and notes parallel work by Rothberg [H001 pp. 17–19, 62, 70–73, 83].

**Build it**

1. Take κ distinct feasible parents [H001 pp. 70–73]. Fix each integer on which all agree and solve with an improvement cutoff, minimum fixation and node budget [H001 pp. 70–73].
2. Prefer the changed top κ set [H001 pp. 70–73]. Otherwise sample by successively reducing the eligible rank range [H001 pp. 70–73]. Limit retries to 100 [H001 pp. 70–73].
3. Store tried parent sets and each combination of the offspring with κ−1 old parents [H001 pp. 70–73]. Such a combination preserves the earlier unanimous fixings [H001 pp. 70–73]. The dominance rationale requires that the earlier subproblem was fully optimized [H001 pp. 70–73].

**What it gained, what it cost** — With three parents and at least two thirds fixed, the same 57-case comparison gives 56.0 seconds geometric total and 1.5 seconds heuristic time, versus 57.9 seconds total without improvement LNS [H001 pp. 74–76].

**Pitfalls and interactions** — More parents can eliminate accidental consensus but enlarge the child [H001 pp. 70–73]. Additional combinations of improvement heuristics performed worse in the reported trials [H001 pp. 70–76].

**Test it** — *Inferred.* Apply **Price the restricted solve before launching it**, counting changes in parent identity, identical restrictions and whether a skipped previous child was actually solved to optimality [H001 pp. 70–73].

**Not in the record** — A quantitative breakdown of the unsuccessful combinations or a dominance guarantee after a truncated parent solve [H001 pp. 70–76].

## 5. Concurrent primal search

<a id="workers"></a>
### 5.1 Interleave approximate LP data and repair

**What and when** — *Co-signed, practice.* The eight-author 2026 CHAP preprint studies a five-minute primal portfolio [D002 pp. 1, 9–10]. Full-solver integration is future work in this paper [D002 pp. 1–4, 9–11].

**Build it**

1. Keep three parts of a shared pool for LP information, feasible incumbents and infeasible candidates for repair [D002 pp. 4, 8]. Writers account for most locking [D002 p. 8]. The current best feasible value guides improvement cutoffs [D002 pp. 4, 8].
2. Run CPU workers alongside GPU LP phases [D002 pp. 3–4]. Warm-start successive phases and publish primal vectors, dual values and reduced costs at 100, 1,000, 10,000 and 100,000 PDHG iterations [D002 p. 8]. GPU tabu follows the GPU LP phase [D002 pp. 3–4, 8].
3. Use fix-propagate-repair (FPR) in place of plain pump rounding [D002 p. 3]. Pass failed attempts to the partial pool [D002 p. 9]. Try limited pump steps on partial tabu candidates and FPR for further repair [D002 p. 9]. Xpress handles continuous completion after integer fixings [D002 pp. 3, 9].
4. Maintain independent iterates, tabu lists and row weights per search trajectory [D002 p. 8]. Score a feasibility crossing with the whole row weight, an improvement or worsening of a persistent violation with half [D002 pp. 4–5]. For nonbinary moves, use sign-aware integer breakpoint rounding, ordering at tight rows, cumulative scan and reduction [D002 pp. 5–6]. Retain the current value if no improving move exists [D002 pp. 4–6, 8].
5. The implementation recomputes binary scores row-wise, reusing residuals and accumulating with atomics [D002 pp. 6–7]. It packs short vectors and groups kernel launches through CUDA Graphs [D002 pp. 7–8]. Column-oriented selective rescoring has different access costs [D002 pp. 6–8].

**What it gained, what it cost** — On 50 competition cases, five minutes each, Xeon Platinum 8481C and NVIDIA `H100` HBM3, Table 1 compares CPU, adding GPU LP and also adding GPU tabu [D002 pp. 9–10]. It reports 47/46/47 found, 3/13/22 final wins with nine ties, shifted geometric mean gaps 19.57/12.17/8.84% and reported primal integrals 72.59/51.01/41.84 [D002 p. 10]. The paper calls one hit unstable [D002 pp. 9–10].

**Pitfalls and interactions** — Table 2 compares CHAP, Gurobi 12.0.1 and cuOpt 25.10 (heuristics-only), with 47/44/43 found and 11/25/6 unique best [D002 pp. 9–10]. Nearby prose uses a virtual commercial comparator [D002 p. 10]. Table 1 references an eight-hour Gurobi/Xpress best, while Table 3's caption includes CHAP [D002 pp. 9–10, 12]. Treat these as reported summaries pending the exact reference, aggregation and event records [D002 pp. 9–10, 12].

**Test it** — Compare worker and communication knock-outs by incumbent area [D002 pp. 8–10]. *Inferred test.* Apply **Knock out the plugin and its family** at a fixed hardware budget. Log time to the first accepted solution as an additional endpoint, which requires new event histories.

**Not in the record** — A demonstrated effect on branch-and-bound proof, separate value for every communication channel or full information to regenerate the reported integral from final objectives [D002 pp. 9–12].

## 6. Progress measurement and numerical triage

<a id="integral"></a>
### 6.1 Replay the primal integral

**What and when** — *Stated, practice.* Berthold’s 2013 multi-solver report measures the quality that was available throughout a solve [R003 pp. 3–5]. Time to first can largely reflect preprocessing and initial LP time [R003 pp. 3–4]. Time to optimality loses the earlier improvements [R003 pp. 3–5].

**Build it**

1. Choose a common time origin, horizon T and an optimal or best-known feasible reference objective r for the model [R003 pp. 4–5]. Log times and objectives of improving incumbents [R003 pp. 4–5].
2. Before any incumbent use gap one [R003 p. 5]. With objective z use zero if z and r are both zero, one for opposite signs, otherwise the absolute difference divided by the larger magnitude [R003 pp. 4–5]. Exactly one zero gives one [R003 pp. 4–5].
3. Starting at time zero, charge the **previous** gap times the duration up to the next improvement [R003 p. 5]. Only then replace the gap, continuing through the final interval to T [R003 p. 5]. Simultaneous events have zero time between them [R003 p. 5].
4. Lower area is better, and dividing by positive T gives the average gap [R003 p. 5]. No solution costs T, a match to the reference has gap zero, and with objective identically zero this gives capped time to first feasibility [R003 p. 5].
5. Report the other measures next to the area [R003 pp. 6–8]. A primal-dual integral uses the evolving two bounds and needs no external optimum [R003 pp. 6–9].

**What it gained, what it cost** — On 83 MIPLIB 2010 benchmark cases after three infeasible and one memory exclusion, SCIP 3.0.1 default versus heuristics off gives average normalized area of 9.05% versus 16.18%, with reported proof times of 819.0 versus 910.5 seconds [R003 p. 6]. CPLEX 12.5.0 gives 1.92% versus 3.58% and 181.1 versus 239.9 seconds [R003 p. 6]. Both solve four fewer without heuristics [R003 pp. 6–8].

**Pitfalls and interactions** — The area retains horizon dependence [R003 pp. 8–9]. The virtual best bound at each instant uses hindsight [R003 pp. 6–9]. *Inferred.* If a run beats the chosen reference, the absolute gap can rise again, so verify the solution and rescore all runs against a common justified reference [R003 pp. 4–5].

**Test it** — *Inferred.* Use **Follow the incumbent path and protect the proof** to check empty traces, two zeros, one zero, opposite signs, tied times and the last interval before comparing matched runs at the service horizon [R003 pp. 4–5, 8–9].

**Not in the record** — A universal exchange rate between area improvement and extra proof cost, or a horizon valid for every application [R003 pp. 6–9].

<a id="numerics"></a>
### 6.2 Investigate a suspicious speedup

**What and when** — *Co-signed, practice.* Berthold and Hendel’s AAAI 2021 study describes the choice between standard and Curtis–Reid scaling in Xpress 8.9 [D001 pp. 1–2, 6]. It explicitly considers a false early proof even after a correct incumbent was found [D001 pp. 1–3, 6].

**Build it**

1. Distinguish dual and primal failures, singular refactorizations and a feasible transformed solution violating the original [D001 pp. 2–3]. Record primal and dual bounds across permutations [D001 p. 6]. Interpret disagreements under the effective tolerances [D001 pp. 2–3, 6].
2. In this study basis condition numbers at optimal node LPs are split at 10⁷, 10¹⁰ and 10¹⁴ [D001 p. 3]. Attention weights the four bin frequencies by 0, 0.01, 0.3 and 1 [D001 p. 3]. This is a risk signal [D001 p. 3].
3. For a scaling decision, compare the two post-presolve log ranges of nonzero magnitudes separately for matrix, objective and right-hand sides including finite bounds [D001 pp. 3–4]. Handle an all-zero component with zero range [D001 pp. 3–4]. The reported implementation leaves integer columns unscaled [D001 pp. 2–4].
4. Predict the difference of square roots of attention, Curtis–Reid minus standard [D001 p. 4]. Switch at or below the threshold [D001 p. 4]. The linear training grid gives −0.05 and the stated implemented threshold is −0.054 [D001 p. 5]. The deployed choice favors a small interpretable linear model [D001 pp. 4–5].

**What it gained, what it cost** — Three permutation seeds per problem, one hour per run [D001 p. 6]. On 348 LPs with up to eight threads, shifted times were 157.9 versus 151.3 seconds for standard versus automatic [D001 pp. 6–7]. On 1,100 benchmark MIPs with up to 20 threads they were 28.7 versus 28.5 seconds with 109 versus 112 nodes [D001 pp. 6–7]. Shift was one [D001 pp. 6–7].

**Pitfalls and interactions** — On the separate 619 challenging MIPs, collecting dense condition statistics costs about 10% [D001 pp. 6–7]. Inconsistent **problems** fell from 57 to 40, while shifted nodes rose from 1,575 to 1,974 [D001 pp. 6–7]. The authors withhold timing for that set [D001 p. 7]. The training/test split of 3,235 usable records allows the same matrix on both sides under different seeds [D001 pp. 4, 6–7].

**Test it** — *Inferred.* Apply **Follow the incumbent path and protect the proof**, validating original-space answers before crediting speed and grouping held-out data by problem when claiming transfer to unseen models [D001 pp. 3–4, 6–7].

**Not in the record** — A validated general heuristic scheduler learned from this scaling label, or a guarantee that a smaller attention score certifies correctness [D001 pp. 2–4, 6–7].

<a id="confined"></a>
### 6.3 Replay the confined primal integral

**What and when** — *Co-signed.* Use this variant when early improvements have higher value, especially if a heuristic terminates before its comparator. State that preference before inspecting results [R006 pp. 2–6].

**Build it**

1. Keep the [ordinary integral](#integral) trace, reference and horizon T. Pick terminal importance ι strictly between zero and one. Set `α = T / log(ι) < 0`. Time t carries weight `exp(t/α)` [R006 pp. 4–6].
2. For every interval [a,b) with previous gap g add `g × α × (exp(b/α) − exp(a/α))`. Keep the last gap through T after an early exit. No incumbent through T costs `−α × (1−ι)` [R006 pp. 5–6].
3. Rescore against the same verified reference. The bound of −α is independent of the time limit only for fixed α. Holding ι fixed while changing T changes α [R006 pp. 5–8].

**What it gained, what it cost** — For a local nonlinear solver on an initial 795 models, with unchanged paths excluded, the report shows enabling MIP cuts changing shifted time from 54.81 to 11.67 seconds and CPI from 10.94 to 16.06. Shift 10, 1800 seconds, ι = 0.1 [R006 pp. 11–13]. This illustrates conflicting objectives. It supplies no permission to use invalid cuts in a global MIP solver.

**Pitfalls and interactions** — *Inferred.* The appendix’s sign-change shortcut disagrees with direct integration [R006 pp. 5–6, 16]. For α = −1, a first negative reference attained at one second after a positive incumbent charges `1−exp(−1)` through that second. [Arithmetic notes](research/09-evidence-ledger.md#corrections) flag a second discrepancy in the example [R006 p. 7].

**Test it** — *Inferred, Method 4.* From this skill run [`python scripts/check_confined_integral.py`](../scripts/check_confined_integral.py) for the ranking reversal and sign change. For a custom trace use `python scripts/check_confined_integral.py --horizon 10 --importance 0.5 --reference 1 --event 1 2 --event 9 1`. Expect PI 5 and CPI about 3.830934 seconds. Use `--sense max` for maximization. Supply only independently checked improving objectives.

**Not in the record** — The exponential weight is a choice. The weighted integral divided by T no longer gives ordinary mean gap [R006 pp. 5, 13].

## 6A. Tree separation and conflict analysis

<a id="tree-cuts"></a>
### 6A.1 Decide whether to keep separating beyond the root

**What and when** — *Co-signed.* The paper uses “local” for cuts generated inside the tree [R007 p. 2]. *Inferred.* Store the generation node and mathematical validity scope separately. This switch decides when to call separation and cannot prove a row valid.

**Build it**

1. Pair separation throughout the tree (LC) with root-only separation (NLC). Capture features before the choice including presolve reductions and root progress. Label completed pairs with `log2((timeLC+1)/(timeNLC+1))` [R007 pp. 3–6]. *Inferred.* Retain timeout flags and solved counts when comparing capped times.
2. The research forest uses 32 features and 500 trees. A positive prediction selects NLC and ties retain LC [R007 pp. 3–6]. The separate internal model restricts size to seven features and 50 trees at most and adds a vote requirement. The final phrasing on p. 9 requires more than 70% in favor of NLC alongside the aggregate prediction [R007 p. 9].

**What it gained, what it cost** — The Xpress 8.9 public study retains 1155 of 1440 observations after exclusions. Test shifted time for RF versus always separating was 420.09 versus 434.61 seconds. Nodes increased from 19903.08 to 21243.26. Shifts were 10 seconds and 1000 nodes [R007 pp. 6–8]. The separate 8.13 prerelease check on 5530 internal instances included root solves and reported a 1.44% time gain [R007 p. 9].

**Pitfalls and interactions** — Training on permutations 1–5 and testing on identity 0 reuses underlying problems. The 26.67% reported on 310 affected observations combines the public dataset’s splits and selects cases solved by at least one policy [R007 pp. 5–8].

**Test it** — *Inferred, Methods 2–3.* A pair of 7 and 3 seconds yields +1 and selects root-only under the research threshold if predicted exactly. Test the reverse and a tie. Check feature availability before the first child, including a root without an incumbent. Hold out entire model families, compare fixed policies and the fallback, then charge prediction time in a full run [R007 pp. 3–9].

**Not in the record** — The model details of a current build and a demonstrated learned depth limit [R007 pp. 9–10].

<a id="cut-conflicts"></a>
### 6A.2 Preserve a contradiction when eliminating a propagated bound

**What and when** — *Co-signed.* Start from a propagation trail. An LP dual proof uses different evidence [R009 p. 3]. Test both validity under all required premises and violation over the local box before the pivot change [R009 pp. 8–10].

**Build it**

1. Locate the earliest state where the conflicting row is impossible. Recover the reason for its propagated pivot. If the reason gives the bound tightly over the reals, elimination preserves the contradiction under Proposition 1. If it needs integer rounding, the sum can be attainable [R009 pp. 8–10].
2. In the pure binary case of Assumption 1, write a nonnegative ≥ reason with pivot coefficient one. Complement the other coordinates with local upper bound one. With shifted RHS f strictly between zero and one, apply `ψ(a) = floor(a) + min(1,(a−floor(a))/f)` to coefficients and round the RHS up to one. Undo complementation [R009 pp. 11–12]. Resolve and retest the local activity before continuing.
3. For mixed binary problems branching only on binary variables, find each continuous bound whose replacement by the global bound changes the reason’s maximum activity [R009 pp. 4–5]. Trace those bounds through their earlier reasons and eliminate the variables. An earlier contradiction can terminate reduction [R009 pp. 15–17]. General integer interior bounds may defeat this process. The study falls back to graph analysis on failure [R009 pp. 17–19]. *Inferred.* If no explanation checks out, skip learning that row.

**What it gained, what it cost** — SCIP 9.0, one thread, two hours, MIPLIB 2017 with five permutations. The isolated experiment retains 704 observations. Reported propagation use rises from 31.2% to 45.4% with cMIR, while average length rises from 27.5 to 59.7 [R009 pp. 18–20]. The integrated experiment adds cMIR to graph analysis on 794 retained observations. Of the 50 different solve outcomes, 21 favor baseline and 29 favor the combination. The node comparison covers 615 common solves [R009 pp. 21–22].

**Pitfalls and interactions** — Dense rows and aging matter. A preliminary uncapped-length variant lost 4–5% in time despite 2% fewer nodes [R009 p. 21]. Use [the ledger](research/09-evidence-ledger.md#corrections) for the isolated table discrepancy [R009 p. 20].

**Test it** — *Inferred, Methods 3–4.* Run [`python scripts/check_conflict_resolution.py`](../scripts/check_conflict_resolution.py) for Example 1 [R009 p. 8]. Both rows preserve all six feasible assignments. With x₁ fixed to zero the raw row’s maximum equals its RHS. The reduced row falls short by one. For a policy test, collect without propagation or branching feedback, compare matching infeasibilities, and replay only at valid scope. The study capped generation at 50,000 nodes and 5,000 calls [R009 pp. 19–20]. Test the normal integrated solver separately.

**Not in the record** — Universal success for general integers or a performance prediction from a single replay [R009 pp. 17–22].

<a id="symptoms"></a>
## 7. Symptom → first move

The symptom wording and first measurements are editorial. The documented moves are historical practice, co-signed where the cited record is joint.

| Symptom (in a developer's words) | Likely component | First measurement | His documented move | Evidence |
|---|---|---|---|---|
| My pump’s enumeration is too expensive | [mRENS](#multi-pump) | Box width and total fallback work | Put a node limit on enumeration (500 in the study). With such a limit the authors find it affordable even in an embedded pump. As the cheaper alternative there they suggest the LP-history box instead of enumeration, at the price of fewer hits. In the embedded test the box before enumeration improved the gap and took slightly more time | [R008 pp. 7, 11–12] |
| A CP child cuts nodes but costs time | [Local learning](#local-learning) | Switching time and imports by channel | Gate on degeneracy and ablate transfers | [R005 pp. 11–17] |
| The heuristic stops early and rankings flip | [Confined integral](#confined) | Terminal weight, reference and horizon | Discount the gap while retaining the tail | [R006 pp. 4–7] |
| Shall we stop separating after root? | [Tree cuts](#tree-cuts) | Matched cost of each fixed policy | Predict the shifted ratio before entering the tree | [R007 pp. 2–7] |
| I eliminated the pivot and lost the conflict | [Reason reduction](#cut-conflicts) | Real and rounded implications and local activity | Reduce first, test the resolvent and keep graph fallback | [R009 pp. 8–12, 17–19] |
| My first solution waits on the root LP | [Propagation](#pre-root) | Time to the first usable relaxation | Start from transformed zero, propagate, complete later | [R002 pp. 3–4, 8–10] |
| My cheap start takes longer than solving the LP | [Backtracking](#pre-root) | Cutoffs and completion LP work separately | Limit cutoffs and inspect rail507 | [R002 pp. 15–16] |
| More starts but worse objective values | [Root portfolio](#pre-root) | Hits, mean gap including misses and root time | Test the combination with improvement | [R002 pp. 16–17] |
| The highest-hit dive hurts the portfolio | [Dive schedule](#dives) | Exclusive hits and accumulated LP time | Compare one-removal and all-dives removal | [H001 pp. 28–29, 77–81] |
| The pump keeps revisiting a target | [Cycle detection](#pump) | Target and weight at both visits | Condition perturbation on the weight change | [H001 pp. 31–35] |
| Almost every integer looks integral, yet rounding fails | [Point selection](#rens) | Feasible roundings before and after cuts | Compare complete rounding neighborhoods on each point | [H002 pp. 114–119] |
| My child ended without a solution | [Status accounting](#rens) | Time limit and solution presence | Separate proved absence and unresolved outcomes | [H002 pp. 116–119, 275–277] |
| I fixed half the integers but the LP is huge | [Second size gate](#budget) | Remaining variables after child presolve | Require an all-variable reduction too | [H002 pp. 111–112, 117] |
| Neighboring nodes keep launching the same expensive child | [Call frequency](#budget) | Depth, previous calls, improvement credit and child nodes | Space attempts and charge setup | [H002 pp. 112–113] |
| RENS does well alone and rarely matters in the tree | [Earlier incumbents](#budget) | Earlier solution and changed restrictions | Compare off, once at root and spaced tree calls | [H002 pp. 123–125] |
| My improvement neighborhood never starts | [Reference eligibility](#improve) | Cases with no feasible incumbent | Count such cases separately and consider RENS for a start | [H001 pp. 74–76] [H002 p. 115] |
| Crossover keeps revisiting parents | [Parent selection](#improve) | Attempted sets and derived sets | Keep a tabu history and bound retries | [H001 pp. 70–73] |
| The center is too costly for this one heuristic | [Shared information](#center) | Producer cost and sole hits | Account for other consumers of the center | [R004 pp. 6–7] |
| More workers, almost no new feasible hits | [Worker portfolio](#workers) | Final wins, solution quality and trajectory | Add the LP and tabu stages separately | [D002 pp. 9–10] |
| Proof time barely moves but users see better solutions | [Primal integral](#integral) | Incumbent values and timestamps | Integrate the quality path through the deadline | [R003 pp. 4–8] |
| A faster seed says infeasible, another has a point | [Numerical validation](#numerics) | Original residuals and cross-seed bounds | Count inconsistent models and withhold unreliable timings | [D001 pp. 3, 6–7] |

## 8. How the performance work is organised

- *Stated, practice.* First separate attainable quality from practical cost [H002 pp. 113–116]. The RENS study sets up an unrestricted-in-nodes diagnostic, a same-point rounding comparison and an integrated solver experiment [H002 pp. 113–116].
- *Stated, practice.* The diploma's 97 easy and 32 hard cases are defined by a default one-hour solve [H001 pp. 17–19]. The hard category retains primal outcomes at timeout [H001 pp. 74–81]. Its initial and later hardware differ [H001 pp. 17–19, 74–81].
- *Stated, practice.* Keep the averaging convention visible [H001 pp. 11–13]. The early portfolio comparison inspects both tails at 20% using a time ratio with one second added [H001 pp. 77–83]. The doctoral RENS study charges limits at the cap and nodes at termination [H002 p. 116]. Its modified signed-rank analysis removes changes under one second or 1% [H002 pp. 116, 125–126].
- *Co-signed, practice.* In the scaling work the forest wins on regression loss, while test decision means on informative records differ by only 0.001 [D001 p. 5]. The smaller linear alternative is chosen [D001 pp. 4–5].
- *Inferred.* Prioritize the earliest missed opportunity that is both frequent enough to matter and cheap enough to test [R002 pp. 15–17]. *Inferred.* Require a normal-portfolio run before making a default recommendation [H002 pp. 114–116, 123–125].

## 9. What did not work

- *Stated.* Adding more improvement neighborhoods did worse in the diploma comparison [H001 pp. 74–76]. No detailed decomposition is supplied [H001 pp. 74–76].
- *Co-signed.* The hindsight best of five propagation orders reaches 102 instances, while the best real order reaches 88 [R002 p. 15]. *Inferred.* A selector would still need to choose without future information [R002 p. 15].
- *Co-signed.* The reported use of reduced costs from barrier was neutral even alongside beneficial uses of a center [R004 pp. 5–7].
- *Co-signed.* Improvement in standalone dual simplex time did not carry over proportionally to the MIP benchmark [D001 pp. 6–7].
- *Co-signed.* A preliminary one-block-per-short-vector GPU implementation was slower than packing in the CHAP study [D002 pp. 7–8].

## 10. Limits of this playbook

The historical cards cover parts of both theses, selected sections on propagation and local learning, and nine full texts, as listed in the [index](research/07-paper-cards.md). The Xpress barrier report lacks a full run manifest [R004 pp. 4–7]. The scaling study includes proprietary data [D001 pp. 4, 6–7]. These measurements were not rerun here. No private parameters, patent implementation, unchecked captions, unpublished scheduler or current proprietary defaults are asserted. Return to the [skill](../SKILL.md#stage-workflows) to design a paired decision on the target build.
