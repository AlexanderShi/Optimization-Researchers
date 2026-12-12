# Primal heuristics
Moved verbatim from references/solver-developer-playbook.md (TB); later edits are in the git history.

<a id="primal-heuristics"></a>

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

