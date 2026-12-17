# Presolve and probing
Moved verbatim from references/solver-developer-playbook.md (TB); later edits are in the git history.

<a id="presolve-and-probing"></a>

## 1. Presolve and probing

### 1.1 Find row pairs for cancellation

**What and when** — *Co-signed.* Gurobi 5.6.3 multi-row presolve, 2014. [D030 pp. 4–7, 10]

**Build it**

1. Hash support, then max-norm-normalized coefficients, orienting the smallest-index coefficient positively. [D030 p. 5]
2. Lexicographically sort crowded bins and compare neighbors. Mask singleton columns and mark their rows to detect near parallels. [D030 pp. 5–6]
3. Require an equation q. Test s·A[q,S] = A[r,S] on cancellation columns S (corrected scaling). Replace r by r−sq, subtracting s times q’s RHS from each finite side. [D030 pp. 6–7] [R021 p. 32]
4. Cap candidate work to contain quadratic search. Reject |s| > 1,000 for numerical stability. [D030 p. 7]

**What it gained, what it cost** — 2,974 public/commercial models, 10,000 s cap. Bracket by slower run when either solves. [D030 pp. 10–12]

| Gurobi 5.6.3 change | Shift-one geometric mean time, ≥10 s, versus default | Evidence |
|---|---|---|
| All multi-row reductions off | 31% longer, 37 additional models unsolved overall | [D030 pp. 11–12] |
| Disable parallel-row handling | 2% longer | [D030 p. 13] |
| Cancellation off | 5% longer, 11 additional models unsolved overall | [D030 p. 13] |
| Enable dependent-row detection | 5% longer, with larger trees | [D030 pp. 12–13] |

**Pitfalls and interactions** — On the ≥1,000 s bracket the off/default time ratios reverse for parallel rows (0.97) and cancellation (0.99). [D030 p. 13] Retaining dependent rows may give separators useful starting inequalities. [R021 p. 28]

**Test it** — *Inferred.* *Knock-out from the default, read in brackets*. The published knock-outs classify runs as affected when total simplex iterations change [D030 pp. 11–13]. Use that criterion in your runs.

### 1.2 Budget propagation and probing

**What and when** — *Co-signed.* Gurobi 6.5 (2016) budgets propagation and probing by phase. [R021 pp. 4, 11, 49, 66]

**Build it**

1. Visit each row once per pass. Accept a continuous bound change of at least 1,000 feasibility tolerances with new absolute bound below 100 million. [R021 p. 11]
2. Rank root binary probes by directly implied fixings. Budget touched nonzeros by model size, scaling effort by 0.01–100 with observed reductions. [R021 p. 49] *Stated.* If probing x=0 and x=1 gives y ≤ u₀ and y ≤ u₁, return y ≤ max(u₀,u₁). [H002 p. 19]
3. *Co-signed.* Collect lifting candidates in parallel and apply them sequentially using the clique score in 6.5. [R021 pp. 49, 51–53] At nodes, try fractional probes when cutoff fraction s ≥ 2w, where w is probing’s work share. Include integral candidates if w < 0.005 or s ≥ 10w. [R021 p. 66]
4. *Stated.* The 2007 SCIP probe loop stopped after 2,000 useless or 100 totally useless probes and interrupted after 50 fixings. [D004 p. 171]

**What it gained, what it cost** — Probing off cost 17% at ≥10 s (3,600 s cap). [R021 pp. 4–6, 53] Extra global tree probing was time-neutral, with 36 default timeouts versus 14 without. [R021 p. 65]

**Pitfalls and interactions** — Two linear equations, x₁ − ax₂ = 0 and ax₁ − x₂ = 0 with 0 < a < 1, can tighten bounds indefinitely. [R021 p. 11]

**Test it** — *Inferred.* *A proxy is not a payoff — split the time, then budget*. The study budgets root probing in touched nonzeros, uses implied fixings and local cutoffs to guide probing, and leaves sub-MIP presolve active in master-solve knock-outs [R021 pp. 5, 49, 65–67]. Count touches, fixings and cutoffs. Keep sub-MIP presolve active.

### 1.3 Merge packing cliques

**What and when** — *Team.* Gurobi’s 2022 deck builds binary-literal adjacency from shared packing constraints. [H001 pp. 49–54]

**Build it**

1. Seed from a packing row. Mark cliques incident to the newest vertex, filter candidates by marked membership and process 32 starts together with bit operations. [H001 pp. 49–52]
2. Add the largest set of remaining candidates sharing a clique, replace the seed row by the enlarged inequality and discard contained rows. Limit clique-cover counting to the first ten candidates. [H001 pp. 49–52]
3. Store explicit adjacency in one direction per edge for the path limited to rows of length ≤100. For weighted separation, grow on positive LP support by total LP value, then extend with zero-valued literals. [H001 pp. 53–54]

**What it gained, what it cost** — Length-two accesses fell from three average column lengths to one. Nearly 3× faster for this operation, test set unspecified. [H001 p. 53]

**Pitfalls and interactions** — A 50,000-variable row implies over a billion edges. Four million rows on 6,800 variables stress clique-cover counting. [H001 pp. 49–52]

**Test it** — *Inferred.* *Instrument first*. For length-two rows, the deck reports that accesses fell from three average column lengths to one [H001 pp. 51–54]. Measure accesses by row length and total solve time.

**Not in the record** — End-to-end timing by storage path. [H001 pp. 51–54]

### 1.4 Screen substitutions and target bound-tightening LPs

**What and when** — *Co-signed.* Gurobi 6.5 (2016) screened implied-free substitutions for numerical stability and fill. [R021 pp. 20, 25–26]

**Build it**

1. Use an equation to eliminate a variable whose bounds are implied. Require a pivot magnitude at least 0.01 of the row or column maximum and small estimated fill-in. Higher numerical focus raises the pivot test to 0.5 or 0.9. [R021 pp. 25–26]
2. *Team, caption.* Gurobi 10.0 (2022) minimized/maximized variables controlling big-M coefficients, including ReLU variable-upper-bound rows. [T007 21:32–24:23] *Stated, caption.* With Bonami, recover network layers by matrix-block clustering and tighten forward and backward. [T002 59:56–1:01:25]

**What it gained, what it cost** — *Co-signed.* Disabling the aggregator cost 42% in time on the 6.5 ≥10 s bracket. Disable it on numerically difficult models. [R021 pp. 20, 25–26] *Team, caption.* 10.0 reported modest MILP gains. The 14% overall and 33% above 100 s concern internal nonconvex MIQCPs. [T007 21:32–24:23]

**Test it** — *Inferred.* *Instrument first*. Substitution screens use pivot size and estimated fill [R021 p. 25]. Bound tightening solves min/max LPs for variables that determine big-M coefficients [T007 21:32–24:23]. Track fill, numerical failures, tightening LP work and bound changes.

**Not in the record** — Layer-clustering criteria and tightening LP budgets. [T002 59:56–1:01:25] [T007 21:32–24:23]

