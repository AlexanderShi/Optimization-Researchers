# Method Records
Moved verbatim from SKILL.md (TB); later edits are in the git history.

<a id="method-1"></a>

### Method 1: The baseline is what the user can already run *(new)*

**Evidence** ([full evidence](research/09-evidence-ledger.md#method-1)):
- Stated: "If all we have done is close a portion of the sizable performance gap to the default approach, then we are not really evaluating the practical impact of the approach." [D051 p. 7]
- Practice: speedups over the best sequential code, which also gets the method's preprocessing gain [D009 pp. 140, 147]; a rival's fivefold speedup renormalised against a code twice as fast [D003 TR pp. 7, 9, 12]; AMD as "a fairer basis for comparison" than the more used MMD [D030 preprint pp. 10–11]; default Gurobi 5.10x (CPU) and 2.75x (GPU) ahead of baseline PDHG, hence a PDHG-friendly subset [D051 pp. 6–8]; CPU rivals on the fastest current CPU too, the GPU's lead falling from about 4.5x to 1.5x [T007 12:35–14:02, 24:11–25:23].
- Say–do: ✅ stated + practised 1989–2026; full texts: 27 cards.
- Variants/corrections:
  - ⚠ HYB26's baseline is interior point without crossover, not the concurrent default [D053 pp. 8–9].
  - ✗ Contradiction (weak): a co-invented patent application ran its tool on 18 nodes against a one-node Gurobi run [D057 pp. 37–38]; his share unknown.
  - ✗ Correction, in the method's favour: the RINS companion strengthened its rival, local branching re-implemented and consistently better than the original [D037 p. 6].



<a id="method-2"></a>

### Method 2: Choose the test set for the question; write its rule and the direction of its bias *(overturned in part)*

**Evidence** ([full evidence](research/09-evidence-ledger.md#method-2)):
- Stated (co-signed): "This suite was chosen to represent a cross-section of large-scale LP problems available to us, and all were chosen before any results in this paper were generated." [D032 preprint p. 3]
- Practice: a frozen 25-matrix suite with a written rule, the verdict shown to move with a subset [D030 preprint pp. 10, 12]; LP filters with stated bias directions [D035 pp. 8–9, 12]; 809 of 1,242 LPs by written exclusions, the verdict at three thresholds [H001 pp. 17–19]; a declared "very biased" set built for the question [D051 pp. 6, 8]; generated graded families instead of the support-fed library [D054 pp. 2, 6–8].
- Say–do: ✅; the rule fixed before the runs from 1997, a declared set bias from 2025; full texts: 27 cards.
- Variants/corrections:
  - ✗ Correction, in the method's favour: at the 2013 thresholds the win count reverses (541/483 above 0.01 s; 121/207 above 1 s) while the geometric mean favours barrier throughout (0.95, 0.70, 0.49) [H001 pp. 18–19].
  - ⚠ 2013 sought neutrality between the compared algorithms [T001 53:22–53:52]; 2025 a declared bias [D051 p. 8].
  - ⚠ The 2014–16 knock-out sets print no bias direction [D046 p. 11; D047 p. 5].



<a id="method-3"></a>

### Method 3: Bound the payoff before building: phase accounting, a ceiling, then the residual *(new; machine step deepened)*

**Evidence** ([full evidence](research/09-evidence-ledger.md#method-3)):
- Stated: "It is our belief that the best way to understand parallel performance is to compare achieved performance with simple performance upper bounds" [D009 p. 100]
- Practice: a phase-share ceiling (at most twofold) and a bus ceiling (at most four useful processors) before the algorithm is touched [D008 TR pp. 4, 20]; lost efficiency split into latency and contention in a co-signed study that thanks him for help with its methodology [D022 pp. 6–9, 17]; a per-model cost model over 2,576 LPs (factorization work times about 100 barrier iterations against nonzeros times about 10,000 PDHG iterations) with a break-even line [T007 7:45–11:23]; machine ceilings from a kernel's benchmark class and measured saturation [T007 17:07–25:23]; a phase quality test on 1,065 MIPLIB models (models with at least 10 nodes; geometric-mean gap 262% after preprocessing, 20% after one cut pass, 1.8% after the root) set the scope to the root cut loop [D055 pp. 6–7, 10].
- Say–do: ✅ before building in the 1989–99 parallel work, the talks and MIPH26; ⚠ after building, as attribution, in the CPLEX release and presolve studies, CC25 and HYB26; full texts: 30 cards.
- Variants/corrections:
  - ⚠ Attribution after building: profiling without a ceiling [D035 p. 5]; nested knock-outs [D046 pp. 11–15]; benefit conditions stated afterwards [D053 p. 13].
  - ⚠ MIPH26 did not count the models on which PDHG could speed up the root LPs, which decided the aggregate [D055 pp. 2, 15].
  - ⚠ Accounting projected forward by growth rates per phase [D054 p. 14].



<a id="method-4"></a>

### Method 4: Stay inside the general framework: the solver as its own subroutine, the new engine under every component *(deepened)*

**Evidence** ([full evidence](research/09-evidence-ledger.md#method-4)):
- Retrospective. He traces polishing to low-cost restricted MIPs, a talk by Shaw on constraint programming, and a search for diversity that did not pan out within RINS. The many LP zeros on t1717 motivate a diagnostic of guidance. His conclusion is limited to some difficult classes [X001 p. 3].
- Stated: "If the problem changes, that procedure may no longer be effective." [T006 34:47], against a declarative model that gains from each release [T006 35:53–36:34].
- Practice: RINS fixes the integer variables on which incumbent and node relaxation agree and solves the rest as a sub-MIP (node limit 1,000, every 100 nodes) [D037 pp. 5–7]; polishing's mutation fixes an adaptive random share of a pool solution, its combination what two parents agree on [D058 pp. 10–12]; the conflict refiner uses presolve, the LP IIS finder and branch-and-cut as its oracle [D059 pp. 10–12]; PDHG under nearly all of Gurobi's heuristics, sub-MIPs on the default LP, the features it disables priced [D055 pp. 1–2, 12–14]; the iterative linear solver inside barrier with a hand-over [T007 28:07–30:25]; NoRel, for models whose root relaxation is too hard (a rough solution, then small sub-MIPs), his idea and first implementation by Achterberg's account (ACH23 [59:00]–[59:56], observed, captions).
- Say–do: ✅ 2003–2026. The initial 16 full-text cards are now joined by one retrospective [X001 p. 3], giving context for an existing study.
- Variants/corrections:
  - ✗ Correction: the incumbent precondition, listed below as others' critique, he states himself; mutation runs first so one incumbent suffices [D058 pp. 7, 12].
  - ⚠ Domain hints kept in a customer-side tool around the solver (co-invented) [D057 pp. 27–36].



<a id="method-5"></a>

### Method 5: Accuracy is part of the result *(new)*

**Evidence** ([full evidence](research/09-evidence-ledger.md#method-5)):
- Stated: comparisons of PDHG with simplex and interior point are typically not like for like, PDHG stopping with errors several orders of magnitude larger [D051 p. 1].
- Practice: barrier timed with crossover, since interior solutions are not actionable [T001 30:48–31:51]; component sub-MIPs run without presolve so uncrushed solutions stay within tolerance (2016, co-signed) [D047 p. 54]; the residual traced back to the original model, a constructed instance, then 22% and 4% violations on public models [T007 34:05–40:18]; one maximum-violation metric, rerun with others [D053 pp. 6–7]; strict checks on heuristic solutions and a degraded baseline (mean gap 0.8%, 3.3% degraded, 4.9% PDHG over 68 models) [D055 pp. 3, 13–14].
- Say–do: ✅ 2013–2026; full texts: 14 cards; step 5 is a heuristic-level addition (exclusivity ⚠: tuning a barrier tolerance before crossover is common, 08 §4 row 4).
- Variants/corrections:
  - ⚠ The accuracy of the yardstick: approximate references calibrated against exact values [D025 pp. 3–4, 6].
  - ⚠ What a result certifies is part of the output: conflict members proved or possible [D059 pp. 12, 16].



<a id="method-6"></a>

### Method 6: Defaults that measure themselves and step aside *(deepened; the prior's "over per-model tuning" overturned)*

**Evidence** ([full evidence](research/09-evidence-ledger.md#method-6)):
- Stated (co-signed): progress came from a "barrage" of cooperating default techniques, each helping where it applies and costing little elsewhere, with much effort spent on detecting automatically that one is not helping [D035 pp. 3, 12–13]; some instances will always need tuning or reformulation [D035 p. 3].
- Practice: node presolve on the first 100 nodes, kept or dropped by its effect, re-checked every 100 nodes; dives raced at the root, the best kept for the tree [D035 pp. 13–16] (Bixby credits node presolve, probing and bound strengthening to him, OPT101 p. 4); work limits in touched non-zeros scaled by success [D047 pp. 49, 66]; a robust fixed default plus a cheap per-instance rule reaching at least 95% of the best [D009 pp. 112–114]; heuristics chosen per cut pass by traits and past success [D055 pp. 9–10].
- Say–do: ✅ co-signed, his share from Bixby; one rule in five era forms: structure or model (1990–92), trial windows (2000), adaptation (2006), work budgets (2014–16), races (2013–25); full texts: 19 cards.
- Variants/corrections:
  - ⚠ A switch-off rule is written in the CPLEX 6.5 paper only for node presolve [D035 p. 15]; the five heuristics have the root race instead, and the six cut families keep their own defaults [D035 p. 16].
  - ⚠ A race replaces the trial window where the winner cannot be predicted [D051 pp. 4–5; T004 17:24–17:41].
  - ⚠ Components kept on at no measured gain [D047 p. 14]; RINS at a fixed frequency, its loss on easy instances printed [D037 pp. 7, 9].
  - ⚠ A parameter that adapts with each sub-solve and persists across calls [D058 pp. 10–11].

