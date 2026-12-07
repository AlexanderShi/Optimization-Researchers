# Symmetry
Moved verbatim from references/solver-developer-playbook.md (TB); later edits are in the git history.

<a id="symmetry"></a>

## 7. Symmetry

### 7.1 Detect at the root, fix orbits in the tree

**What and when** — *Team* (2013) and *co-signed* (Gurobi 6.5). [T001 43:40–45:17] [D047 pp. 62–63]

**Build it**

1. Detect automorphisms of matrix, objective and right-hand side once, at the root, since detection is not cheap; the 2016 report names Saucy. [T001 43:40–45:17] [D047 p. 47]
2. Recompute local symmetry only when a structure is found. [D047 p. 62]

**What it gained, what it cost** — Orbital fixing off ×1.20 (6.5). [D047 p. 63]

**Pitfalls and interactions** — CPLEX 6.5 left symmetry to modelling; noswot took 22,445 s at default. [D035 pp. 25–26]

**Test it** — *Isolate the effect* (Heuristic 9).

**Not in the record** — How the structure triggering local recomputation is detected.

