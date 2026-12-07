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
2. Escalate the oracle: presolve or bound strengthening, proving neither infeasibility nor minimality; an LP-relaxation IIS; complete branch-and-cut on the reduced set, the only proof of minimality. [D059 pp. 10–12]
3. Report members as proved or possible; leave binary bounds out by default. [D059 pp. 14, 16]
4. To see what limits the objective, demand a better objective and refine the resulting conflict. [D059 pp. 11–12]
5. Keep the oracle monotone: bound strengthening cut off by a limit can break QuickXplain. [D059 pp. 8, 12]

**What it gained, what it cost** — No evaluation; worked examples only. [D059 pp. 12–14]

**Test it** — *Accuracy is part of the result* (Method 5): what is certified belongs to the output. [D059 p. 16]

**Not in the record** — Any measurement.

