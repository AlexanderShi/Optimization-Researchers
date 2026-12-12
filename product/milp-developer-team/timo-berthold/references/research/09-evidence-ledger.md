# Timo Berthold · Evidence ledger

2026-12-12. Section anchors follow the member skill. Findings describe the corresponding study. Instructions in the skill are editorial applications. Thresholds, experiments, hardware and licenses for stronger conclusions stop at the cited text.

<a id="card-key"></a>
## Card key

Count PDF pages from the cover, including preliminary matter and blank pages. H001 file p. 9 corresponds to printed p. 1. H002 file p. 13 corresponds to printed p. 1. Use the [card index](07-paper-cards.md) for scope by work, [corpus register](../sources/publications/works.json) for hashes and [resources](../sources/RESOURCES.md) for supporting records.

| ID and source | Date and version | Reading | Card file |
|---|---|---|---|
| [H001 · Primal Heuristics for Mixed Integer Programs](https://www.zib.de/userpage/groetschel/students/Diplom-Berthold.pdf) | 2006, TU Berlin Diplomarbeit | Selected early SCIP methods and tests | [c01](cards/c01.md) |
| [R001 · Heuristics of the Branch-Cut-and-Price-Framework SCIP](https://webdoc.sub.gwdg.de/ebook/serien/ah/ZIB/ZR-07-30.pdf) | 2007, ZIB 07-30 | Full | [c02](cards/c02.md) |
| [R002 · Shift-And-Propagate](https://webdoc.sub.gwdg.de/ebook/serien/ah/ZIB/ZR-13-03.pdf) | 2013, ZIB 13-03 | Method, experiments and appendix checks | [c02](cards/c02.md) |
| [R003 · Measuring the impact of primal heuristics](https://webdoc.sub.gwdg.de/ebook/serien/ah/ZIB/ZR-13-17.pdf) | 2013, ZIB 13-17 | Full, report pagination | [c02](cards/c02.md) |
| [H002 · Heuristic algorithms in global MINLP solvers](https://www.zib.de/userpage/berthold/Berthold2014.pdf) | 2014, TU Berlin doctoral dissertation | Selected MIP sections and appendix checks | [b01](cards/b01.md) |
| [R004 · Four good reasons to use an Interior Point solver within a MIP solver](https://optimization-online.org/wp-content/uploads/2017/07/6131.pdf) | 2017, ZIB 17-42 | Full | [c02](cards/c02.md) |
| [D001 · Learning To Scale Mixed-Integer Programs](https://cdn.aaai.org/ojs/16482/16482-13-19976-1-2-20210518.pdf) | 2021, AAAI, DOI 10.1609/aaai.v35i5.16482 | Full | [c02](cards/c02.md) |
| [D002 · CHAP: A Hybrid GPU-CPU Heuristic for MIP](https://arxiv.org/pdf/2605.05086v1) | 2026, arXiv 2605.05086v1 | Full | [c03](cards/c03.md) |
| [R005 · Local Rapid Learning for Integer Programs](https://optimization-online.org/wp-content/uploads/2019/01/7037.pdf) | 2019, ZIB Report 18-56 | Partial. CP information transfer and gating | [s2-01](cards/s2-01.md) |
| [R006 · The confined primal integral](https://optimization-online.org/wp-content/uploads/2020/07/7910.pdf) | 2020, Optimization Online manuscript | Full. Weighted area and sign check | [c2-01](cards/c2-01.md) |
| [R007 · Learning to Use Local Cuts](https://optimization-online.org/wp-content/uploads/2022/06/8961.pdf) | 2022, Optimization Online manuscript | Full. Tree separation policy | [c2-01](cards/c2-01.md) |
| [R008 · Using Multiple Reference Vectors and Objective Scaling in the Feasibility Pump](https://optimization-online.org/wp-content/uploads/2022/07/8992.pdf) | 2022, ZIB Report, July 2022 | Full. Projection history and mRENS | [c2-01](cards/c2-01.md) |
| [R009 · Cut-based Conflict Analysis in Mixed Integer Programming](https://optimization-online.org/wp-content/uploads/2024/10/conflict-analysis-MIP.pdf) | 2024, Optimization Online manuscript, record updated 2025 | Full. Reason reduction and controlled replay | [c2-01](cards/c2-01.md) |

## Reading conventions

- **Stated** refers to the solo author. **Co-signed** identifies joint publication. **Practice** identifies reported actions or comparisons. A proposed test or diagnosis is an editorial inference. These labels do not assign private engineering credit.
- An effect in a study is not a local measurement. In particular, the 2006 geometric means floor small values at one [H001 pp. 11–13], the Chapter 7 shifted means use 10 seconds and 100 nodes [H002 p. 116], and the later scaling study uses shift 1 except for inconsistency counts [D001 pp. 6–7].
- The [source trace](../rens-budget.md) uses code line numbers. It is deliberately separate from the historical cards. The [synthesis](08-deep-reading-synthesis.md) records promotion checks.

<a id="method-1"></a>
## Method 1: Choose the search by the point available

**Stated.** The early survey classifies the local change as rounding, altered bounds, an altered LP objective or a restricted neighborhood [R001 pp. 2–4]. RENS tests a selected LP optimum without a feasible incumbent. Agreement-based RINS needs both [H001 pp. 37–41, 67–69] [H002 pp. 107–110, 115].

**Practice.** Before a root LP, propagate and solve a conditional completion LP [R002 pp. 8–14]. With a fractional LP, try cheap rounding before paying for a dive. With an incumbent, measure the practical availability of improvement neighborhoods. Six hard cases never got that input [H001 pp. 23–29, 74–76]. With several feasible references, crossover needs consensus [H001 pp. 70–73].

**Variants.** Soft preferences from a full-region center can address rare hard starts [R004 pp. 5–6]. Approximate LP iterates and infeasible proposals can initialize repair [D002 pp. 3–4, 8–9]. Treat any result as tentative until the original problem accepts it. That guard is an inference from original-space failures [D001 p. 3].

**Co-signed extension.** Stages 1–2 can combine distances to integer targets. A separate child uses a box around LP-feasible history. Its inclusion guarantee is conditional on retaining the initial point [R008 pp. 7–9]. Neither step makes a candidate an incumbent.

<a id="method-2"></a>
## Method 2: Price the restricted solve before launching it

**Stated.** Fixing half of 20 integers among 10,000 continuous variables can leave nearly the full LP cost [H002 pp. 111–112]. The early work already pairs separate integer and all-variable gates with total and stall limits [H001 pp. 38–41].

**Practice.** The thesis uses child presolve before the second gate, debits work and setup, increases credit for improving calls, and spaces attempts by depth [H002 pp. 112–113, 123–124]. Prior agreements and tabu parent sets prevent some redundant work [H001 pp. 68–73]. Tagged sources deserve a separate check before porting parameters.

**Variants.** Limit failed propagation rather than only counting hits [R002 pp. 15–16]. A center can pay for several users [R004 pp. 6–7]. The scaling decision and multi-worker design price costly alternatives in different ways [D001 pp. 2–6] [D002 pp. 6–9]. Neither establishes an optimal scheduling law.

**Additional costs.** A pure integer CP search pays for changing nodes and maintaining local information, even with fewer explored nodes [R005 pp. 10–11]. The tree-cut policy uses a shifted log time ratio [R007 pp. 4–6]. In a pump chain the cheap attempt and fallback can both run [R008 pp. 11–12].

<a id="method-3"></a>
## Method 3: Knock out the plugin and its family

**Stated and practised.** The early 129-instance comparison splits 97 default one-hour solves from 32 hard problems. Removing vectorlength alone leaves 29 hard cases with solutions, compared with 26 by default and 23 with all dives removed. All heuristics off leaves 17 [H001 pp. 17–19, 77–83]. The survey reuses this setting [R001 pp. 4–6].

**Additional designs.** Compare standalone, existing group and both for propagation [R002 pp. 16–17]. Compare the full diagnostic to limited root use, tree use and off [H002 pp. 114–116, 123–125]. Whole-portfolio removal in two solvers supports the family comparison [R003 pp. 6–7]. Adding workers in stages supports a related ablation [D002 pp. 9–10]. Center effects share setup [R004 pp. 6–7]. The scaling study compares the deployed policy with a prior setting [D001 pp. 5–7].

**Limit.** A deleted plugin changes the downstream trajectory. A replay on one frozen LP isolates point quality but has no claim to full-solver causality [H002 pp. 114, 124].

**Controlled exposure.** The rapid-learning study removes each type of transfer [R005 pp. 16–17]. The conflict study first suppresses any interaction of generated conflicts with search, then enables it in a separate trial [R009 pp. 19–20]. Compare the deployed combination separately [R009 pp. 21–22]. Similarly distinguish offline predictions on paired runs from an implemented policy [R007 pp. 6–9].

<a id="method-4"></a>
## Method 4: Follow the incumbent path and protect the proof

**Stated.** Charge a bounded gap to the previous incumbent over each elapsed interval. No solution costs one per time unit. Match the reference and the remaining cost is zero for that value. Preserve the common horizon and compare proof separately [R003 pp. 3–9] [H002 pp. 41–45].

**Practice.** Full portfolio removal changes average area and proof time by different proportions [R003 p. 6]. Root and tree policies affect proof nodes, time and primal bounds on timeout [H002 pp. 123–125]. The scaling authors suppress the challenging time comparison because outcomes disagree [D001 pp. 6–7].

**Variants.** Attribution by early bound paths predates the integral [H001 pp. 82–83] [R001 pp. 5–6]. Root snapshots [R002 pp. 16–17], a primal-dual integral [R004 p. 7] and a competition area to a best-known reference [D002 pp. 9–12] are different metrics. The stale-reference check is a consequence of the absolute difference [R003 p. 5].

**Co-signed extension.** In a confined integral, scale elapsed gap by exp(t/α) for fixed negative α [R006 pp. 4–6]. A faster exit in the local nonlinear example also delivered worse CPI [R006 pp. 11–13]. For proof quality, a row derived by elimination can be valid and locally satisfiable, even if its premises contradict one another on the local integer box [R009 pp. 8–10].

<a id="taste-marks"></a>
## Marks of good research

1. The search has a specific point contract [R001 pp. 3–4] [H002 p. 115].
2. A diagnostic has an explicit scope and negative answer [H001 pp. 37–40] [H002 pp. 114–116].
3. The cost includes work even on early exits [R002 pp. 15–16] [H002 pp. 111–112].
4. The comparison allows another component to replace this one [H001 pp. 77–81] [R002 pp. 16–17].
5. The evidence can overturn a speed claim [R003 pp. 6–8] [D001 pp. 6–7].

<a id="taste-warnings"></a>
## Warning signs

1. An improvement experiment silently excludes the absence of a feasible reference [H001 pp. 74–76] [H002 p. 115].
2. Integral fraction alone is treated as a predictor of quality [H001 pp. 39–40] [H002 pp. 117–119].
3. The best feasible point and the proof are conflated [R003 pp. 4–8] [D001 p. 3].
4. A measured union of hits is called a deployable policy [R002 p. 15] [R003 pp. 7–8].
5. Closed or mixed benchmarks are generalized to a fresh build [R004 pp. 5–7] [D001 pp. 4, 6–7].

<a id="heuristic-1"></a>
## Heuristic 1 · Type the point

List incumbent validity separately from LP state. A fractional iterate and a valid primal bound have different uses [R001 pp. 3–4] [D002 pp. 8–9].

<a id="heuristic-2"></a>
## Heuristic 2 · Price the continuous tail

Continuous variables treated independently per row still need one common completion. This may dominate the case [R002 pp. 9–10, 14–15]. Count all variables left after propagation [H002 pp. 111–112].

<a id="heuristic-3"></a>
## Heuristic 3 · Keep the child status

Feasible at limit and empty at limit both contain information that a solved flag loses [H001 pp. 39–40] [H002 pp. 116–119, 275–277]. Record whether the child also imposed an improvement cutoff [H001 pp. 67–69].

<a id="heuristic-4"></a>
## Heuristic 4 · Avoid replaying yesterday’s child

Nearby LPs can be similar. Revisit by depth or a changed set of parents [H002 pp. 112–113] [H001 pp. 68–73]. The crossover dominance claim depends on solving the older neighborhood to optimality [H001 pp. 70–73].

<a id="heuristic-5"></a>
## Heuristic 5 · Charge the empty call

An early exit can still pay for setup and presolve [H002 p. 112]. A failed propagation chain can outlast the LP it was intended to precede [R002 pp. 15–16].

<a id="heuristic-6"></a>
## Heuristic 6 · Freeze the reference

The definition uses one reference per instance [R003 pp. 4–5]. An appendix with a different reference convention prevents confident rescoring from an endpoint [D002 pp. 9–10, 12].

<a id="heuristic-7"></a>
## Heuristic 7 · Pause on disagreement

In the scaling paper some disagreements can depend on tolerances, yet the authors withhold a time ranking [D001 pp. 3, 6–7]. This justifies an original-model and stop-reason check for a suspect heuristic result.

<a id="anatomy-scip"></a>
## Anatomy · Early SCIP

The diploma combines implementation and individual versus group removals [H001 pp. 17–19, 77–83]. It warns about combinations in improvement search [H001 pp. 74–76]. The later related report illustrates the trajectory [R001 pp. 5–6].

<a id="anatomy-propagation"></a>
## Anatomy · Shift-and-Propagate

A pre-root opening becomes useful through a joint root comparison. The variable-order study and its best-of-five row test a different question [R002 pp. 8–17]. Credit the earlier student contribution [H002 p. 51].

<a id="anatomy-rens"></a>
## Anatomy · RENS

The diploma introduces the restricted problem in this selection [H001 pp. 37–41]. The doctoral comparison separates availability, cheap rounding and embedding, preserving both pre-cut and post-cut points [H002 pp. 107–119, 122–125].

<a id="anatomy-integral"></a>
## Anatomy · Primal integral

The 2013 report defines the area, compares paired removals and discusses alternatives [R003 pp. 4–9]. The 2014 thesis incorporates the earlier measurement work [H002 pp. 41–45]. They are one method lineage.

<a id="anti-patterns"></a>
## Anti-patterns

A first feasible point can change the eventual proof even when a different component finds the optimum [H001 pp. 82–83]. A single deletion can improve the hit count while the entire family is useful [H001 pp. 80–81]. A solve with errors can appear faster [D001 p. 3]. Each observation supports a separate counterfactual, not universal activation or removal.

<a id="corrections"></a>
## Corrections and unresolved details

- For a downward branch in a dive, follow the upper-bound change in Algorithm 1. Keep initial and current fractional counts explicit because the prose and update differ [H001 pp. 23–26]. Use the tested pump decay parameter in Table 3.2 [H001 pp. 35–36].
- The single-removal summaries conflict on magnitudes, and the diploma text and table disagree on one direction [R001 p. 5] [H001 p. 79]. Use the hard-set counts [H001 pp. 80–81].
- The 2014 MIP rounding rows and the count discrepancy are detailed in [the process check](03-process-evidence.md) [H002 pp. 116–119, 123–124, 275–277, 295–297].
- A 2017 bundle’s proof and primal-dual numbers cannot be assigned to one consumer [R004 pp. 5–7]. The scaling article’s training-grid and final thresholds are separately reported [D001 p. 5]. Table 2’s comparator and Table 3’s scoring note in CHAP require preserving table labels [D002 pp. 9–10, 12].
- Peer endorsements, the 2025 book record and static version checks are [context](../sources/RESOURCES.md). They add no independent run evidence.
- **Confined area.** The early path on [R006 p. 7] has ordinary integral 1 + 9 × 0.1 + 7190 × 0.01 = 73.8 from the stated events. The printed value is 73.99. The ranking still reverses with terminal importance one half. The appendix uses transformed time zero equal to zero and a full elapsed-time charge at a first negative incumbent [R006 p. 16]. With the definitions on [R006 pp. 5–6, 8], exp(0) = 1 and the unit-gap prefix costs α(exp(t/α)−1). The [direct replay](../../scripts/check_confined_integral.py) checks both discrepancies. The local trial reports 209 and 113 better-objective cases, totaling 322, with 323 used in the prose [R006 pp. 12–13].
- **Competing denominators.** Use Table 2’s setting names for the timing rank [R005 p. 16]. For tree cuts the test node counts imply about 6.73% more nodes, distinct from the 70% wording on the following page [R007 pp. 7–8]. For conflict replay Table 1’s 562 minus 553 equals nine although the text gives eight [R009 p. 20]. The integrated gain of eight belongs to a different comparison [R009 pp. 21–22].
