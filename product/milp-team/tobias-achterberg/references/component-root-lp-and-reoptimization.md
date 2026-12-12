# Root LP and reoptimization
Moved verbatim from references/solver-developer-playbook.md (TB); later edits are in the git history.

<a id="root-lp-and-reoptimization"></a>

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

