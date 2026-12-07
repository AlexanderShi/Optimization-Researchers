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

**Pitfalls and interactions** — "Instead, removing the dependent equations leads to larger search trees." [D046 p. 13] Implied-free substitution remains a main source of numerical trouble. [D047 p. 25] Models whose runs disagree on the optimum are dropped, not measured. [D047 p. 5]

**Test it** — *Isolate the effect* (SKILL.md Heuristic 9): switch off in the master solve only; read node beside time ratios; give affected models (changed simplex iterations) their own ratio, none where both runs time out. [D047 pp. 5–6] [D046 pp. 11–13]

**Not in the record** — Work-limit sizes and gating criteria. [D046 pp. 4, 9–10]

### 1.2 Probing, cliques and lifting

**What and when** — *Co-signed.* Off in CPLEX 6.5 (2000) for combinatorial explosion [D035 pp. 23–24]; on, with budgets, in Gurobi 6.5 (2016). [D047 pp. 48–53]

**Build it**

1. Fix each binary to 0 and 1 with bound strengthening; merge the 2-cliques with GUB cliques into a clique table for cuts. [D035 pp. 23–24]
2. Order candidates by the binaries they fix directly; count work in touched non-zeros, scaling the limit by success within [0.01, 100]. [D047 p. 49]
3. Keep cliques up to length 100 as adjacency lists: at most 24.75 times the matrix version's memory, almost 3 times faster in the extreme case. [D047 p. 38]
4. Lift only on models with enough continuous variables or otherwise hard; collect lifting opportunities in parallel, then lift in one sequential pass. [D047 pp. 52–53]

**What it gained, what it cost** — Gurobi 6.5, ≥ 10 s: probing off ×1.17, clique merging off ×1.14. [D047 pp. 38, 53]

**Pitfalls and interactions** — Lifting inside probing (until 6.0) made deterministic parallel probing "virtually impossible"; lifting adds non-zeros and makes LPs less stable. [D047 pp. 52–53]

**Test it** — *Isolate the effect* (Heuristic 9); parallel probing's determinism as in §8.2.

**Not in the record** — The probing limit's base value.

### 1.3 Components solved inside presolve

**What and when** — *Co-signed.* Gurobi 6.5 presolve calls the MIP solver on disconnected and biconnected components. [D047 pp. 53–56]

**Build it**

1. Solve all components but the largest to zero gap in presolve, under a strict work limit and without presolve, whose solutions can violate tolerances once uncrushed. [D047 p. 54]
2. After the root cut loop, interleave the component MIPs 500 nodes at a time for early full incumbents. [D047 p. 54]

**What it gained, what it cost** — About 20% of the models decompose; biconnected components were of little use. [D047 pp. 55–56]

**Test it** — *Accuracy is part of the result* (Method 5) on the uncrushed solutions.

**Not in the record** — Work-limit values for component sub-MIPs.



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

