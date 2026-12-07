# Conflicts
Moved verbatim from references/solver-developer-playbook.md (TB); later edits are in the git history.

<a id="conflicts"></a>

## 4. Conflicts

### 4.1 Conflicts from infeasible node LPs

**What and when** — *Co-signed.* Gurobi 6.5 (2016). [D047 pp. 63–64]

**Build it** — Store the Farkas proof yᵀAx ≤ yᵀb of an infeasible node LP as a constraint that node presolve propagates; keep at most 100 per thread, evicting the one found or used longest ago. [D047 pp. 60, 63–64]

**What it gained, what it cost** — 5% against SCIP's 12%, SCIP also propagating backward. [D047 p. 64]

**Test it** — *Isolate the effect* (Heuristic 9), naming differences rather than ranking solvers. [D047 p. 64]

**Not in the record** — Conflicts from branching; restarts.

### 4.2 Conflict refinement for infeasible models

**What and when** — *Patent* with Wunderling, filed 2007; one embodiment is CPLEX 10.0's Conflict Refiner, a modeller's tool. [D059 pp. 1, 13]

**Build it**

1. Minimise with Junker's QuickXplain: halve the candidates recursively, skipping halves without a conflict member. [D059 pp. 8–10]
   The patent reports Junker's bounds of `O(n log(k+1) + k)` consistency tests for QuickXplain and `O(nk)` for earlier conflict-detection methods for constraint satisfaction problems, where `k` is the size of the minimal conflict and `n` is the number of candidate constraints. [D059 pp. 8–9]
2. Escalate the oracle: presolve or bound strengthening, proving neither infeasibility nor minimality; an LP-relaxation IIS; complete branch-and-cut on the reduced set, the only proof of minimality. [D059 pp. 10–12]
3. Report members as proved or possible; leave binary bounds out by default. [D059 pp. 14, 16]
   When a conflict contains equalities, add them together and display the result as a `sum eq` diagnostic row. [D059 p. 15] When positive and negative terms cancel, the sum can expose an imbalance. [D059 p. 15]
4. To see what limits the objective, demand a better objective and refine the resulting conflict. [D059 pp. 11–12]
5. Keep the oracle monotone: bound strengthening cut off by a limit can break QuickXplain. [D059 pp. 8, 12]
6. Allow SOS sets as conflict candidates and exclude lazy constraints and user cuts. [D059 p. 16]
7. In the Callable Library and Concert Technology interfaces, let users group constraints and bounds for joint consideration and assign preferences to guide refinement. [D059 pp. 16–17]
   If the refiner needs one member of a group in a minimal conflict, include the entire group. [D059 p. 17]
   A preference of −1 excludes a member, 0 requires its inclusion, and a higher positive preference makes a group more likely to appear in the conflict. [D059 p. 16]

**What it gained, what it cost** — No evaluation; worked examples only. [D059 pp. 12–14]

The CPLEX 10.0 Interactive Optimizer example models a staffing problem with ten employees, each represented by a binary variable. [D059 p. 13] After presolve flagged the off-site training rule `c8`, the refiner took six iterations to narrow 14 candidates, ten constraints and four bounds on cost and service, to a minimal conflict of two linear constraints with no bounds. [D059 pp. 13–14] The two conflicting constraints were the skill requirement `c2` and the training rule `c8`. [D059 pp. 13–14]

**Pitfalls and interactions** — Including binary bounds can make refinement to a minimal conflict take much longer. [D059 pp. 14, 16] Changing the bounds of a binary variable makes little sense as a way to repair infeasibility. [D059 pp. 14–16]

A minimal conflict identifies the conflicting members and leaves the modeller to determine the magnitude of a repair. [D059 p. 15]

**Test it** — *Accuracy is part of the result* (Method 5): what is certified belongs to the output. [D059 p. 16]

**Not in the record** — Benchmark measurements.

