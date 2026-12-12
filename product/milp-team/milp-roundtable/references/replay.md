# Replaying a MILP solver claim

Use this as a developer's lab sheet within the MILP Team. These are local experiments and independently derived examples. For each researcher's published results open the corresponding method and evidence. Select one failure and return one decisive replay. Keep the roundtable's existing seats and checkpoints.

## Feasible, optimal or proven?

**[Gleixner, Methods 4–5](../../ambros-m-gleixner/references/solver-developer-playbook.md#symptoms), and Forrest for instance debugging.** Preserve model bytes, objective sense and constant, preprocessing map, bound and tolerance definitions, incumbent vector and the exact build. Read the original file independently. Evaluate all rows, integrality, variable bounds and objective after inverse transformations. A feasible point contradicts an infeasibility claim under the same contract. Two feasible points with different objectives alone do not establish an error. A better verified feasible point contradicts a worse *claimed optimum* beyond the agreed tolerance. A solution checker cannot prove the absence of a better point.

Trace the earliest violated invariant. For a validity-preserving cut, show the witness, derivation assumptions, coefficient vector, activity, violation and whether it was inserted locally or globally. For optimality-preserving dual presolve, prove the replacement argument or reproduce a lost optimum. For a certificate, verify the model mapping, checker version and terminal inference. Run a negative control with a deliberately broken inference on a copy. State exactly which checks were performed. Stop the speed comparison on any unresolved contradiction.

## Can this pricer close a node?

**[Lübbecke, Methods 1, 2 and 5](../../marco-e-lubbecke/references/solver-developer-playbook.md#symptoms).** Enumerate a complete master small enough to compare against each pricing callback. For every node log its branching restrictions, active rows, column bounds, dual vector or Farkas multipliers, candidate, recomputed score and proof of exhaustion. Columns must respect branching restrictions and carry coefficients in **every** affected row, including cuts. A heuristic miss leaves pricing unresolved. When the restricted LP is infeasible, test for a feasibility-restoring column before fathoming.

[Run the fixture](../scripts/check_pricing.py) from the roundtable directory. The first command enumerates the complete integer master. The second uses uv for an isolated run. In an existing PySCIPOpt environment simply add `--scip` to the first command. Both callbacks were exercised on PySCIPOpt 6.3.0 with SCIP 10.0.2.

```bash
python scripts/check_pricing.py
uv run --no-project --isolated --with pyscipopt==6.3.0 python scripts/check_pricing.py --scip
```

Minimize 3A + 4B + 5C subject to A+C = 1 and B+C = 1, with nonnegative integer variables. All feasible values are binary. Starting with A and B, the restricted LP costs 7. Its dual (3,4) gives the missing C a reduced cost 5−3−4 = −2. The full optimum is 5, so 7 would be an invalid lower bound. With A alone the second row is impossible. In the fixture, Farkas pricing can add B, followed by ordinary pricing for C. A different improving column order is acceptable. For this fixture the A-only ray (0,1) has positive product with the right-hand side and zero with A. B breaks that certificate. On the full LP the feasible dual (3,2) and C=1 agree at 5. Check both the priced solution and its bound.

**Early-stop calculation.** For a minimization equality master with nonnegative column weights λ and no explicit column upper bounds, let π be an optimal restricted dual and d a **certified lower bound** on every reduced cost, including the missing columns. Suppose Σλ ≤ κ holds for at least one full optimal solution. Then at that optimum

```text
cᵀλ = bᵀπ + Σ λⱼ(cⱼ − aⱼᵀπ) ≥ bᵀπ + κ min(0,d).
```

A found column gives an upper estimate of the minimum reduced cost. A heuristic miss does not supply d. In the fixture adding the two rows gives A+B+2C=2, so κ=2 works. At (3,4) the pricing scan certifies d=−2, giving 7−4=3. It is safe but weaker than the full value 5. With multiple blocks, account for every block and any rays before using this argument. The derivation illustrates the pricing-bound calculation in [Lübbecke's guide](../../marco-e-lubbecke/references/solver-developer-playbook.md#bounds).

For this model only, the Farkas test for a nonnegative column with no explicit upper bound uses positive multiplier dot product, equivalently negative zero-cost reduced score. Derive signs and bounds for your own formulation. Check the [SCIP 10.0.2 callback contract](https://github.com/scipopt/scip/blob/b8eaf989f9168f966a471b2039ffb75d925d5202/src/scip/type_pricer.h#L103-L174) and [modifiable constraints](https://www.scipopt.org/doc/html/PRICER.php). `SCIP_SUCCESS` here means a column was found or none exists. Aborting without a column or proof requires `SCIP_DIDNOTRUN`. Only hand back a separately justified bound. A restricted optimum, a certified full LP bound and an integer incumbent are different quantities.

## Is the separator weak or is the loop stale?

**[Fischetti, Methods 2–4](../../matteo-fischetti/references/solver-developer-playbook.md#symptoms), and [Achterberg, Methods 2 and 4](../../tobias-achterberg/references/solver-developer-playbook.md#symptoms).** On one fixed instance log the query point, distance to its predecessor, bound, row fingerprints, admission outcome, active nonzeros and reoptimization cost at each round. Replay the old and new generator on the same point. Replay the same rows through both selectors. Then vary the query point with the generator fixed. A difference in a frozen replay isolates a stage, while the live tree tests end-to-end cost. Reject the change on a lost valid witness. Budget or disable a change whose bound gain cannot pay for the extra LP work.

**Counterfactual control.** Pair the unchanged solver with a repeated baseline to measure variability, a harmless perturbation or a shadow scorer to expose path and overhead effects, then the live patch. Ensure the shadow path never applies reductions or publishes results. Distinguish a no-op timing control from a perturbation that changes search order. Keep the affected count, target and other classes, cross-seed signs, lost solves and double timeouts. Show the original-model checks first. The optional sibling `milp-solver-developer` provides a six-binary invalid-cut replay and `scripts/compare_runs.py` for each two-arm comparison.
