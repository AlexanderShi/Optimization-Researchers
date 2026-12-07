# Presolve
Moved verbatim from references/solver-developer-playbook.md, SKILL.md (TB); later edits are in the git history.

<a id="presolve"></a>

## 1. Presolve

### 1.1 Reductions that carry their own limits

**What and when** — *Co-signed.* Gurobi 5.6.3's multi-row reductions (2014) and 6.5's whole presolve (2016): over thirty techniques, six classes. [D046 pp. 2, 10] [D047 pp. 4, 67]

**Build it**

1. Work limits abort cancellation and clique merging where too costly [D046 pp. 7, 10]; parallel row and column detection needs none. [D047 p. 44]
2. Parallel rows: hash supports, then max-norm-1 coefficients, first entry positive; compare sorted neighbours in crowded bins; hide singleton columns for nearly parallel rows. [D046 pp. 5–6]
3. Cancellation adds multiples of equations to rows to remove non-zeros. [D046 pp. 6–7]
4. Strengthen bounds and coefficients from the rest of each row on a cost–tightness ladder: inf/sup on most blocks, an O(n) one-constraint LP or stronger on one or a few; OBBT on selected variables; coefficient strengthening needs an integer variable with a finite bound and a_rj ≥ d > 0. [D046 pp. 7–9]
5. Dominated columns (≤ rows): only variables with an infinite or implied bound dominate; candidates come from their shortest row; 32-bit support signatures filter pairs. [D047 pp. 44–45]
6. Guards (6.5): no continuous bound change under 10³·ε (ε = 1e-6) or to 10⁸ or beyond; one propagation round per constraint per pass; multipliers |s| ≤ 1,000; implied-free substitution only under a Markowitz-type pivot tolerance of 0.01; fractional coefficients divided by the smallest or multiplied by 600, never Euclid. [D047 pp. 9, 11, 15, 25, 33]
7. Aim redundancy detection at LP-redundant rows: MIP-redundant rows, like cuts, can strengthen the LP [D046 pp. 3–4]; in MIP keep dependent equations, the rank-revealing LU off (on: ×1.05 time, ×1.06 nodes). [D046 pp. 12–13]

**What it gained, what it cost** — Knock-outs against the release default, single runs, shifted geometric mean (shift 1), slower run ≥ 10 s. [D046 pp. 10–11] [D047 pp. 4–6] Off: presolve ×9.05 (6.5) [D047 pp. 5–6]; root presolve ×3.10, time-outs 91 → 369 (5.6.3) [D046 pp. 11–12]; classes by what a reduction reads (6.5): single-row ×1.26, single-column ×1.59, multi-row ×1.34, multi-column ×1.09, full-problem ×1.45, node ×1.51. [D047 pp. 8, 20, 26, 39, 46, 61] Multi-row (5.6.3) ×1.31, ×1.10 on all models but ×1.65 above 1,000 s; its strengthening ×1.17, 16 more time-outs, ×1.06 in 6.5, not reconciled. [D046 pp. 12, 15] [D047 p. 36] Implied-free aggregation ×1.42 leads; 23 of 32 single-technique tables lie within 6% (the card's count). [D047 p. 26] [D047]

The Gurobi 5.6.3 study ran with a 10,000 s limit on a 4-core Intel i7-3770K at 3.5 GHz with 32 GB RAM. [D046 p. 10] Its 2,974 instances came from public and commercial sources and comprised the Gurobi MIP library models that some Gurobi release had solved within 10,000 s. [D046 p. 11]

The Gurobi 6.5 study ran with a 3,600 s limit on machines each with one 4-core Intel i7-3770K at 3.5 GHz and 32 GB RAM. [D047 p. 4] Its 3,182 public and commercial instances comprised the Gurobi MIP library models that some Gurobi release had solved within 10,000 s. [D047 p. 5] With both root and node presolve off in the master solve, the ≥ 10 s bracket had 504 time-outs versus 16 at default on 1,575 instances, an increase of 488. [D047 pp. 5–6]

In Gurobi 6.5's Table 12, disabling dual fixing, substitution and bound strengthening gave off/default time and node ratios of 1.04 and 0.99 on 1,212 models at ≥ 10 s, and 1.25 and 1.31 on 213 models at ≥ 1,000 s. [D047 p. 24] Across all 3,162 models in the table, the corresponding ratios were 1.02 and 0.97. [D047 p. 24] For the ≥ 1,000 s bracket, the authors describe the result as a 31% reduction in node count. The reported off/default ratio of 1.31 means disabling the reductions increased the shifted geometric mean node count by 31% relative to default, equivalent to about 24% fewer with the reductions enabled relative to the disabled run. [D047 pp. 6, 24]

On the Gurobi 6.5 set at ≥ 10 s, the six single-technique knock-outs with a time ratio above 1.10 rank from largest to smallest as implied-free substitution (×1.42), orbital fixing (×1.20), probing (×1.17), clique merging (×1.14), and a tie between implied integer detection and node bound strengthening (both ×1.13). [D047 pp. 26, 38, 53, 60–61, 63]

**Pitfalls and interactions** — "Instead, removing the dependent equations leads to larger search trees." [D046 p. 13] Implied-free substitution remains a main source of numerical trouble. [D047 p. 25] Models whose runs disagree on the optimum are dropped, not measured. [D047 p. 5]

**Test it** — *Isolate the effect* (SKILL.md Heuristic 9): switch off in the master solve only; read node beside time ratios; give affected models (changed simplex iterations) their own ratio, none where both runs time out. [D047 pp. 5–6] [D046 pp. 11–13]

**Not in the record** — Work-limit sizes and gating criteria. [D046 pp. 4, 9–10]

### 1.2 Probing, cliques and lifting

**What and when** — *Co-signed.* Off in CPLEX 6.5 (2000) for combinatorial explosion [D035 pp. 23–24]; on, with budgets, in Gurobi 6.5 (2016). [D047 pp. 48–53]

**Build it**

1. Fix each binary to 0 and 1 with bound strengthening; merge the 2-cliques with GUB cliques into a clique table for cuts. [D035 pp. 23–24]
2. Order candidates by the binaries they fix directly; count work in touched non-zeros, scaling the limit by success within [0.01, 100]. [D047 p. 49]
   In the probing formulation, partition each row support into clique blocks and a residual, merge block terms that are equal up to scaling, and replace their occurrences with scaled copies of one auxiliary variable per distinct term. [D047 pp. 49–50] For the positive-literal equality clique used to describe propagation, link the auxiliary variable by `tᵀx − y = 0`, with the min and max coefficients among binaries that can still be 1 supplying the bounds on `y`. [D047 pp. 50–51] A positive-literal inequality clique can use a binary slack with coefficient zero to reach this form. [D047 p. 50] Watch the two literals attaining the bound-defining extrema and revisit the coupling constraint when either watched literal is fixed to 0 or a bound of `y` tightens. [D047 p. 51] Fix to 0 any binary whose coefficient lies outside the current bounds of `y`. [D047 p. 51]
3. Keep cliques up to length 100 as adjacency lists: at most 24.75 times the matrix version's memory, almost 3 times faster in the extreme case. [D047 p. 38]
4. Lift only on models with enough continuous variables or otherwise hard; collect lifting opportunities in parallel, then lift in one sequential pass. [D047 pp. 52–53]
   In the sequential pass, for each row score each clique in the clique table and each singleton by the sum of the lifting coefficients `d_k`, the positive lower bounds on the row slack implied by the corresponding binary fixings in the paper's `x_k = 1` case. [D047 p. 52] Use `d_k = 0` where there is no such implication and lift just the highest-scoring clique into the row. [D047 p. 52]

**What it gained, what it cost** — Gurobi 6.5, ≥ 10 s: probing off ×1.17, clique merging off ×1.14. [D047 pp. 38, 53]

**Pitfalls and interactions** — Lifting inside probing (until 6.0) made deterministic parallel probing "virtually impossible"; lifting adds non-zeros and makes LPs less stable. [D047 pp. 52–53]

**Test it** — *Isolate the effect* (Heuristic 9); parallel probing's determinism as in §8.2.

When disabling globally valid probing at tree nodes, record that the Gurobi 6.5 experiment kept the probing call in the root cut loop active in both runs. [D047 p. 65] The root call could still collect implied bounds for many variables that become fractional. [D047 p. 65] The authors interpret Table 38 as measuring the additional globally valid probing of binary variables that first become fractional in node LP solutions during tree search. This node probing is applied at most once per binary. [D047 p. 65] In the ≥ 10 s bracket on that study's set, the off/default ratios on 1,229 models were 1.01 for time and 0.99 for nodes, with 14 time-outs when disabled versus 36 at default. [D047 p. 65]

**Not in the record** — The probing limit's base value.

### 1.3 Components solved inside presolve

**What and when** — *Co-signed.* Gurobi 6.5 presolve calls the MIP solver on disconnected and biconnected components. [D047 pp. 53–56]

**Build it**

1. Solve all components but the largest to zero gap in presolve, under a strict work limit and without presolve, whose solutions can violate tolerances once uncrushed. [D047 p. 54]
2. After the root cut loop, interleave the component MIPs 500 nodes at a time for early full incumbents. [D047 p. 54]

**What it gained, what it cost** — About 20% of the models decompose; biconnected components were of little use. [D047 pp. 55–56]

**Test it** — *Accuracy is part of the result* (Method 5) on the uncrushed solutions.

**Not in the record** — Work-limit values for component sub-MIPs.

### 1.4 Additional presolve reductions

**What and when** — *Co-signed.* Gurobi 6.5 (2016) applies modular substitution in integer equations, column reductions from objective and row signs, special ordered set and semi-variable reductions, penalty-variable fixing, and full-problem reductions from dual bounds and implied integrality. [D047 pp. 4, 14–19, 21–23, 41, 56–60]

**Build it**

1. **Modular-inverse substitution.** For an equation whose variables with nonzero coefficients are all integer, first try to find the coefficient gcd. Gurobi uses the Euclidean algorithm for integral coefficients and tries two heuristics for fractional coefficients. When it finds the gcd, divide the equation by it to obtain integer coefficients `a_j` with gcd 1. [D047 pp. 14–16] A nonintegral right-hand side `b` after this division makes the equation infeasible. [D047 p. 15] Gurobi checks only the variable `x_1` with a uniquely smallest absolute nonzero coefficient. [D047 p. 16] Let `m` be the positive gcd of the other coefficients and proceed if `m ≥ 2`. [D047 p. 16] Then `a_1` is invertible modulo `m` and `a_1 x_1 ≡ b (mod m)`. [D047 p. 16] Substitute `x_1 = mz + r` with a new integer `z`, using `r = 0` when `m` divides `b` and otherwise the residue of `a_1⁻¹ b` modulo `m` in `{1, …, m − 1}`. [D047 p. 16]
2. **Dual fixing, substitution and bound strengthening.** For minimization with rows written as equations or ≤ inequalities, consider a column `j` absent from all equations. [D047 p. 22] If `c_j ≥ 0` and all its row coefficients are nonnegative, fix `x_j` to its lower bound when finite. [D047 p. 22] With lower bound `−∞` and `c_j > 0`, the problem is unbounded or infeasible. [D047 p. 22] With lower bound `−∞` and `c_j = 0`, remove the variable and its incident rows and recover a finite value satisfying those rows after solving the presolved problem. [D047 p. 22] For `c_j ≤ 0` and nonpositive row coefficients, fix at a finite upper bound, conclude unboundedness or infeasibility when the upper bound is infinite and `c_j < 0`, or remove the column and its incident rows when the upper bound is infinite and `c_j = 0`. [D047 p. 22]
   If exactly one row has the opposite sign in the nonnegative case, look for a binary `x_k` whose value 0 makes that row redundant by the activity supremum and whose value 1 forces `x_j = u_j`. [D047 p. 23] When both bounds are finite and the corresponding binary implications hold, replace `x_j` by `ℓ_j + (u_j − ℓ_j)x_k`, or by `u_j + (ℓ_j − u_j)x_k` in the sign-reversed case. [D047 p. 23]
   When neither fixing nor substitution applies and `c_j ≥ 0`, use as the new upper bound the smallest admissible value `ũ_j` in `ℓ_j ≤ ũ_j < u_j` that makes every negative-coefficient row redundant under the supremum of its remaining activity, if such a value exists. [D047 pp. 23–24] For `c_j ≤ 0`, use the corresponding positive-coefficient rows to seek a higher lower bound. [D047 p. 23] Use integral candidate bounds for integer variables. [D047 p. 23]
3. **Special ordered sets.** In an SOS1, at most one variable can be nonzero. [D047 p. 18] In an SOS2, at most two can be nonzero and they must be adjacent in the specified order. [D047 p. 19] If a bound excludes 0 for `x_k`, fix all other SOS1 members to 0, or fix all SOS2 members outside `k − 1, k, k + 1` to 0. [D047 p. 19] Remove zero-fixed SOS1 members anywhere and zero-fixed SOS2 members only from the ends of the sequence to preserve adjacency. [D047 p. 19] Drop a remaining singleton SOS1 or an SOS2 with at most two remaining members, and turn a three-member SOS2 into an SOS1 on its two endpoints. [D047 p. 19]
   For an SOS1 of length two, check that both lower bounds are 0, both objective coefficients are nonnegative, and the two variables are both integer or both continuous. [D047 p. 19] If `−a_i1 − a_i2 ◦_i 0` holds for every row in that row's own relation `◦_i`, drop the SOS1 and recover feasibility by decreasing the two variables together until one reaches 0. [D047 p. 19] This preserves row feasibility and keeps the objective at or below its previous value. [D047 p. 19]
4. **Semi-continuous and semi-integer bounds.** A semi-continuous variable may take 0 or any value in `[ℓ_j, u_j]`, where the lower semi-continuous bound is finite and nonnegative and the upper bound is nonnegative and may be infinite. [D047 p. 21] If propagation proves `x_j ≥ ℓ′_j > 0`, make it an ordinary continuous variable with bounds `[max(ℓ_j, ℓ′_j), u_j]`. [D047 p. 21] If it proves `x_j < ℓ_j`, fix `x_j = 0`. [D047 p. 21] If `ℓ_j = 0`, drop the semi-continuous restriction. [D047 p. 21] Use the same reductions for semi-integers with the integer domain retained, rounding fractional lower bounds up and fractional upper bounds down. [D047 pp. 21–22]
5. **Redundant penalty variables.** For a minimization problem with ≤ rows, consider positive-cost singleton columns whose coefficient in their only row is negative. [D047 p. 41] For continuous penalties in that row, sort by increasing cost divided by absolute row coefficient. [D047 p. 41] If the supremum of the other variables' row activity plus the penalty contributions with the first `k` penalties at upper bounds and the rest at lower bounds satisfies the row, fix the rest at lower bounds. [D047 p. 41] Apply the same test to an all-integer penalty group with identical negative row coefficients. [D047 p. 41]
6. **Complementary slackness.** The report starts from the primal–dual pair for a minimization LP of the form `Ax ≥ b, x ≥ 0` and states the reduction for a MIP with ≥ rows, zero lower bounds and a finite optimum of the LP relaxation. [D047 pp. 57–58] *Inferred*: to apply the displayed primal–dual formulation, encode each finite upper bound `x_j ≤ u_j` as a row `−x_j ≥ −u_j` of `Ax ≥ b`. Propagate dual bounds from `y ≥ 0` and `A_{·S}ᵀy ≤ c_S` for the continuous columns `S`. [D047 pp. 57–58] Turn a row into an equality if its dual variable has a positive lower bound, and fix `x_k = 0` if `c_k` exceeds the supremum of `A_{·k}ᵀy` over the derived dual bounds. [D047 p. 58] In the proof of the row reduction, fix all integer variables to their values in an optimal MIP solution. [D047 p. 58] For a variable fixing, leave the tested variable unfixed in the LP, even if it was integer. [D047 p. 58] Fixing the other integer variables changes the right-hand side while preserving the continuous-column dual inequalities and their propagated bounds. [D047 p. 58] Complementary slackness then forces the row tight or the tested variable to 0, which is an admissible integer value when the variable needs to be integral. [D047 p. 58]
7. **Implied integer detection.** In an equation with one continuous variable whose integrality is unknown, require every other participating variable to be integer or already proved integral in every feasible solution. Divide their coefficients and the right-hand side by the target variable's coefficient. [D047 p. 59] If all those ratios are integers, the continuous variable is integral in every feasible solution. [D047 p. 59] For a continuous variable that appears only in inequalities, require integral bounds and the same divisibility test for each incident row treated as an equation. [D047 p. 59] The report's dual argument uses an optimal vertex of the LP with the integer variables fixed, where the continuous variable is at a bound or an incident inequality is tight, giving integrality in at least one MIP optimum. [D047 p. 59] The solver can use the mark in cuts, strong branching, branching candidate selection and domain propagation, while primal heuristics can enforce integrality on the regular integer variables. [D047 pp. 59–60]

**What it gained, what it cost** — On the Gurobi 6.5 study's set in §1.1, disabling Euclidean and modular-inverse reductions together gave a time ratio of 1.03 in the ≥ 10 s bracket on 1,217 models, with 24 time-outs when disabled versus 26 at default. [D047 p. 17] Disabling complementary-slackness reductions at ≥ 10 s gave a time ratio of 1.03 on 1,209 models and 1.06 on the 653 affected models. [D047 pp. 58–59] Disabling implied integer detection at ≥ 10 s gave a time ratio of 1.13 and node ratio of 1.18 on 1,233 models, with time-outs rising from 24 to 45. [D047 p. 60] Redundant penalty variables could be fixed on about 10% of the 3,182-model set. [D047 pp. 5, 41]

**Pitfalls and interactions** — The report describes a divisibility generalization for integer penalties with different row coefficients and identifies equal coefficients as the condition used for the integer reduction in Gurobi 6.5. [D047 p. 41]

**Test it** — *Isolate the effect* (Heuristic 9) with the study's master-solve knock-outs and affected subset. [D047 pp. 4–6] For the modular rule, reproduce the two-variable example `1867x_1 + 1913x_2 = 3618894` with nonnegative integers and objective `x_1 + x_2` minimized. [D047 pp. 16–17] It gives inverse 1206 modulo 1913, `x_1 = 1913z + 1009`, and a root solve with the reduction versus almost 2,000 branch-and-bound nodes without it. [D047 pp. 16–17]

**Not in the record** — The report gives the Euclidean and modular-inverse reductions a shared knock-out, leaving the modular-inverse rule's aggregate effect on its own unquantified. [D047 p. 17]



<a id="anatomy-pre20"></a>

### Presolve Reductions in Mixed Integer Programming (ZIB-Report 16-44, 2016; INFORMS J. Comput. 32(2):473–506, 2020, DOI 10.1287/ijoc.2018.0857), with Achterberg, Bixby, Gu and Weninger *(new)*
| Dimension | Content |
|---|---|
| Origin | Presolve can decide between intractable and solvable, yet little is published on it [D047 pp. 3–4]; co-signed, alphabetical, no division of labour stated |
| Why then | Not stated; it extends the 2014 multi-row study to all of Gurobi 6.5's presolve [D047 p. 4] |
| Key insight | Every reduction ships with the limit that keeps it cheap and safe: work in touched non-zeros scaled by success, local probing gated by its work and success ratios, multiplier caps [D046 p. 7; D047 pp. 49, 66] |
| Minimum evidence | Knock-outs against the release default, in the master solve only [D047 pp. 4–5]: the whole, each class, each member [D046 pp. 11–15; D047 p. 8]; brackets by the slower run, ±10% counts, shift 1 [D046 pp. 10–12]; node beside time ratios [D046 p. 13]; a surprising win rerun [D047 p. 40]; single runs, no bias direction printed [D047 p. 5] |
| Abandoned paths | Multi-row redundancy checks and dependent-equation removal left off, the latter because the tree grows [D046 pp. 12–13] |
| Reception | SCIP 10's re-implementation of one reduction roughly neutral on MIPLIB 2017, not a replication (arXiv:2511.18580; 05 C7) |
| Methods | M1, M2, M6, H5, H9, H10 |

([full evidence](research/09-evidence-ledger.md#anatomy-pre20))

