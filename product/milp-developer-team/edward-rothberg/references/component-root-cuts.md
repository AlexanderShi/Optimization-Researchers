# The root cut loop
Moved verbatim from references/solver-developer-playbook.md (TB); later edits are in the git history.

<a id="root-cuts"></a>

## 3. The root cut loop

### 3.1 Cut families

**What and when** — *Co-signed.* CPLEX 6.5 (2000): six cut families, each with its own defaults on when and how often. [D035 pp. 16–18] *Team*: Gurobi had 13 cut types in 2013, 26 in 13.0 [H001 p. 33] [D055 p. 5]; *stated*, 2013: clique cuts from pairwise-incompatible binaries. [T001 42:23–42:47]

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

**Pitfalls and interactions** — "Better to discover something at the root than rediscover it at every node" (*stated*). [H001 p. 32]

**Test it** — *Bound the payoff before building* (Method 3): run this phase quality test first. [D055 pp. 6–7]

**Not in the record** — The loop's stopping rule and effort caps.

