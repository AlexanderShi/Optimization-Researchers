# The root cut loop
Moved verbatim from references/solver-developer-playbook.md (TB); later edits are in the git history.

<a id="root-cuts"></a>

## 3. The root cut loop

### 3.1 Cut families

**What and when** — *Co-signed.* CPLEX 6.5 (2000): six cut families, each with its own defaults on when and how often. [D035 pp. 16–18] The ILOG preprint names knapsack covers, GUB covers, flow covers, clique cuts, implied bound cuts and Gomory mixed-integer cuts. [D035 p. 16] *Team*: Gurobi had 13 cut types in 2013, 26 in 13.0 [H001 p. 33] [D055 p. 5]; *stated*, 2013: clique cuts from pairwise-incompatible binaries. [T001 42:23–42:47]

**Build it** — Extend knapsack covers to equalities, rows with continuous variables (replaced by bounds) and surrogate knapsacks; pool disaggregated implied-bound cuts, adding them as needed [D035 p. 17]; add Gomory mixed-integer cuts in groups. [D035 p. 18]

**Pitfalls and interactions** — Gomory cuts returned once the conditions of their poor early tests were found changed: "we know cuts should be added in groups". [D035 pp. 17–18] Reoptimizing, not separation, is the expensive part (*team*, 2013). [T001 43:28–43:34]

**Test it** — *Re-test an old verdict in its new context* (Heuristic 7); a per-model switch-off for a family would extend his record. [D035 p. 16]

**Not in the record** — Cut selection and the loop's stopping rule.

### 3.2 Budgeting the root

**What and when** — *Stated* (Gurobi 13, 2026) [D055 pp. 7–10] and *team*: in 2020 (*caption*) 10 root passes were not unusual, 20 fairly common. [T004 29:31–31:19]

**Build it**

1. Each pass: degenerate moves, reduced-cost fixing, node presolve, heuristics and cuts, then dual simplex reoptimization; several root threads on perturbed relaxations share solutions and cuts. [D055 pp. 7–10]
2. Stop heuristics and cuts early: longer runs showed little gain, so reoptimization stays the dominant cost. [D055 p. 10]
3. Pick each pass's heuristics by problem traits and past success. [D055 p. 9]

**What it gained, what it cost** — MIPLIB 2017 models with at least 10 nodes: the best solution's geometric-mean gap is 262% after preprocessing (431 with a solution), 20% after one cut pass (556) and 1.8% after the root (618). [D055 pp. 6–7]

*Stated.* Figure 3 of Rothberg’s 2026 preprint (arXiv v2) uses a modified Gurobi 13 and an 87-model subset of MIPLIB 2017 whose baseline root found a feasible solution and took 100–10,000 s on an 8-core AMD EPYC 4364P system with 128 GB of DDR5 memory. [D055 p. 1] [D055 pp. 5–6] [D055 p. 11] For each cut pass, Rothberg divided the LP reoptimization time by the time to solve the initial root relaxation from scratch in the same arm, floored each model’s ratio at 0.01, and took the geometric mean across models. [D055 pp. 11–12] The baseline used dual simplex for reoptimization and the concurrent solver (`Method=4`) for the initial relaxation, racing primal simplex, dual simplex and parallel interior-point. [D055 p. 6] [D055 p. 12] The PDHG arm used PDHG for both solves without crossover at a relative tolerance of 10⁻⁶. [D055 p. 5] [D055 p. 12] The baseline ratios stayed fairly steady across passes, with reoptimization slightly cheaper on average than the initial LP solve. [D055 p. 12] Rothberg found the normalized PDHG profile comparable to the baseline profile. [D055 p. 12]

**Pitfalls and interactions** — "Better to discover something at the root than rediscover it at every node" (*stated*). [H001 p. 32]

**Test it** — *Bound the payoff before building* (Method 3): run this phase quality test first. [D055 pp. 6–7]

**Not in the record** — The loop's stopping rule and effort caps.

