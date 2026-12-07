# Numerics and accuracy
Moved verbatim from references/solver-developer-playbook.md (TB); later edits are in the git history.

<a id="numerics"></a>

## 9. Numerics and accuracy

### 9.1 Accuracy on the user's model

**What and when** — *Co-signed* (Gurobi 6.5, 2016), *stated* (Gurobi 13, 2025–26), *team, caption* for the 2025 runs. [D047 p. 54] [D053 pp. 6–7]

**Build it**

1. Undo scaling and presolve; take max(‖rP‖∞, ‖rD‖∞, xᵀz/(1+|cᵀx|)) on the original model; rerun with other metrics. [D053 pp. 6–7]
2. Solve presolve's component sub-MIPs without presolve, as their solutions are uncrushed into the master (§1.3); heuristic sub-MIPs keep it: its success there steers heuristic decisions, and removing fixed variables matters in RINS-type sub-MIPs. [D047 pp. 5, 21, 54]
3. *Co-signed* — Gurobi 6.5's row cleanup uses user-adjustable defaults ε = 1e-6 for feasibility and ψ = 1e30 for infinity, discarding a ≤ row when its right-hand side bᵢ ≥ ψ. [D047 p. 9] For a row with s nonzeros, if |aᵢₖ| < 1e-3 and |aᵢₖ|·(uₖ − ℓₖ)·s < 1e-2·ε, subtract aᵢₖ·ℓₖ from bᵢ and set aᵢₖ to zero. [D047 p. 9] Also scan from the first nonzero, zeroing coefficients while the running sum of |aᵢₖ|·(uₖ − ℓₖ) stays below 1e-1·ε. [D047 p. 9] Finally, set coefficients with |aᵢₖ| < 1e-10 to zero. [D047 p. 9]
4. *Co-signed* — For implied-free substitution in Gurobi 6.5, require estimated fill-in below its threshold and a pivot magnitude of at least 0.01 times the largest coefficient magnitude in the pivot row or in the pivot column. [D047 p. 25] At higher numerical focus settings, the Markowitz-style multiplier rises to 0.5 or 0.9. [D047 p. 25]

**What it gained, what it cost** — On pilot87, PDHG at 1e-6 left a violation of 4e-3, dual simplex 5e-18. [D051 p. 3]

**Pitfalls and interactions** — Termination is tested on the presolved, scaled model [T007 33:03–33:49]; mapping back almost always enlarges violations. [D053 p. 3]

- *Stated* — Scaling multiplies the rows and columns of the constraint matrix by constants to improve conditioning. [D053 p. 3] Rothberg describes it as useful for interior-point methods, important for simplex and essential for PDHG. [D053 p. 3]
- *Stated* — In his 2013 Simons Institute talk, Rothberg recalled a handful of customer LPs that Gurobi could not solve. [T001 4:34–4:42] He said numerical issues were the typical cause and described a failure to make consistent progress. [T001 6:58–7:12]

**Test it** — *Accuracy is part of the result* (Method 5): trace the residual through each step (on pds1 100 a 1e-4 relative PDHG point grew from 1e-1 absolute to over 10) [T007 34:05–35:57]; build an extreme case, then find real violations (22% and 4%). [T007 38:03–40:18]

**Not in the record** — How much accuracy users need; he leaves it to them (*stated, caption*). [T007 37:20]

### 9.2 Each phase's tolerance set by its consumer

**What and when** — *Stated* (Gurobi 13 and his builds of it, 2025–26); *team, caption* for the 2025 runs. [D051 p. 5] [D053 p. 8] [D055 p. 13]

**Build it**

1. Set each phase's tolerance by its consumer: 1e-6 before crossover, balancing PDHG and crossover time (§2.6); 1e-4 before the interior-point warm start (§2.7); 1e-6 in a PDHG cut loop (§5.3); where models disagree, race. [D051 pp. 4–5]
2. Stop an auxiliary solve on what its consumer uses, such as the primal residual, after at least 100 iterations. [D052 p. 6]
3. *Stated, caption* — In the 2025 Gurobi webinar, Rothberg described 1e-6 as the traditional absolute termination tolerance for barrier and simplex, in use for an estimated 40–50 years. [T007 36:14–37:06] He illustrated the primal test with ‖b − Ax‖∞ ≤ 1e-6, which bounds the largest absolute row violation, and also mentioned dual constraints and complementarity. [T007 36:14–37:06] He described a relative 2-norm test as the emerging PDHG convention, illustrating it with ‖b − Ax‖₂/‖b‖₂ and noting that it can allow much larger absolute violations. [T007 36:14–37:06]
4. *Stated* — In his 2026 preprint, Rothberg describes barrier falling back to relative residual tests if the absolute simplex feasibility tolerances appear unattainable. [D054 p. 4] A typical fallback uses ε = 1e-8 and requires ‖rP‖₂ ≤ ε(1 + ‖b‖₂), ‖rD‖₂ ≤ ε(1 + ‖c‖₂) and average complementarity xᵀz/n ≤ ε. [D054 p. 4]

**What it gained, what it cost** — On zib 01 crossover never finished from 1e-4 but finished quickly from 1e-5. [T007 47:36–48:11]

**Pitfalls and interactions** — With crossover in the loop, the user effectively picks crossover's tolerance (*stated, caption*). [T007 50:32–51:15]

**Test it** — *Accuracy is part of the result* (Method 5), design side: time each upstream tolerance with its consumer per model; the best point differed by model. [T007 43:30–48:47]

**Not in the record** — Tolerances for node LPs.

