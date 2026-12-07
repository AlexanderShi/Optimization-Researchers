# Symmetry
Moved verbatim from references/solver-developer-playbook.md (TB); later edits are in the git history.

<a id="symmetry"></a>

## 7. Symmetry

### 7.1 Detect at the root, fix orbits in the tree

**What and when** — *Team* (2013) and *co-signed* (Gurobi 6.5). [T001 43:40–45:17] [D047 pp. 62–63]

**Build it**

1. For orbital fixing, detect automorphisms of matrix, objective and right-hand side once, at the search-tree root, since detection is not cheap. [T001 43:40–45:17] The 2016 report names Saucy. [D047 p. 62]
2. Recompute local symmetry only when a structure is found. [D047 p. 62]

*co-signed* — In Gurobi’s outermost presolve loop, detect symmetry generators for the variable aggregation rules below. This loop typically runs only a few iterations and sometimes just one. [D047 pp. 46–47] A generator must also preserve variable bounds and integrality status, and its accompanying row permutation must preserve row senses. [D047 pp. 46–47]

- A generator is non-overlapping if every variable it moves shares no constraint row with the variable it maps to. [D047 p. 47] Iteratively substitute one variable for the other in each moved pair of each non-overlapping generator, including pairs of integer variables, until one variable represents each orbit formed by those generators. [D047 p. 47]
- For a generator that moves only continuous variables, aggregate each orbit into one variable that represents the arithmetic average of its members. [D047 p. 47] Averaging can yield fractional values for integer variables. [D047 p. 47]
- In the report’s binary example, one generator swaps x₁ with x₂ and x₃ with x₄ while exchanging two rows. [D047 p. 47] Neither pair shares a row, so substituting x₂ := x₁ and x₄ := x₃ makes the rows identical, and parallel-row detection discards the second row. [D047 p. 47]

**What it gained, what it cost** — Orbital fixing off ×1.20 (6.5). [D047 p. 63]

**Pitfalls and interactions** — CPLEX 6.5 left symmetry to modelling; noswot took 22,445 s at default. [D035 pp. 25–26]

*co-signed* (2000 ILOG preprint) — For disjoint copies of a pure LP combined in one model and solved by a barrier algorithm, the authors expect total solve time to grow roughly linearly with the number of copies. [D035 pp. 25–26] For disjoint copies of an integer program combined in one model, they expect the branch-and-bound node count, and hence solve time, to grow like the product of the individual search trees’ node counts. [D035 pp. 25–26] They recommend solving the disjoint models individually, even when the copies differ slightly. [D035 p. 25]

**Test it** — *Isolate the effect* (Heuristic 9).

**Not in the record** — How the structure triggering local recomputation is detected.

