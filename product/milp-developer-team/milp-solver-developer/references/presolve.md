# Audit a presolve reduction and its inverse

Use this when a solver returns the old optimum yet misses alternative optima, reports infeasibility after aggregation, or lifts a reduced point incorrectly. If the only evidence is one point excluded by a globally valid row, start with the [witness replay](witness.md).

## Decide what must survive

Fix the objective units, optimization sense, enumeration request and any later change to the objective **before** inspecting results. [SCIP's two permission checks](https://github.com/scipopt/scip/blob/b8eaf989f9168f966a471b2039ffb75d925d5202/src/scip/scip_var.h#L3563-L3585) distinguish keeping every optimum from keeping at least one. Both may remove feasible points. A reduction valid for the present objective can become wrong in a reoptimization.

Run the [integer trace checker](../scripts/check_presolve.py) with Python 3.10+.

```bash
python scripts/check_presolve.py assets/presolve.json
```

The [example](../assets/presolve.json) minimizes x + 2y + 5 with x + y = 2, integer x,y in [0,2] and binary z. Eliminating x gives y + 7. All six feasible assignments lift correctly. Fixing z to zero keeps the best value 7 but loses (x,y,z) = (2,0,1). The second step promises every optimum, so expect exit 1 and `first_failure = fix_z`. In that step's input space the missing point is (y,z) = (0,1).

- For a run enumerating optima, disable that fixing or retain a reconstruction mechanism that emits both values of z. A single affine lift cannot certify a multivalued reconstruction.
- For an ordinary optimization requiring only one optimum, test a copy with `preserve` set to `one_optimum` on that step. It passes. Do not silently weaken the user's contract.
- Replace 7 with 5 in the first reduced objective. The first error now moves to `substitute_x`. Inspect the constant contribution before blaming the fixing.

A different fault can escape **both** optimum checks. Minimize 3x + 2y + 1 with 2x + y = 4 and integer x,y in [0,2]. Naive substitution leaves y in {0,1,2} with cost 7 + y/2. At y = 1 both objective calculations give 15/2, but the lift gives x = 3/2. The unique optimum is unchanged. Preserve the parity restriction, for example by using binary t with y = 2t, x = 2 − t and cost 7 + t. Otherwise keep the original equation.

## Export an isolated trace

The input is a JSON object with `sense` (min or max), `original` and nonempty chronological `steps`. Use exact decimals or quoted fractions. Extract both models and the actual inverse from the implementation. Independently recompute what the substitution should produce. For x = d + w·y, a term a x contributes a w to coefficients, subtracts a d from each finite row side and adds a d to the objective constant when a is the objective coefficient. Carry x's bounds and integrality through the substitution.

| Field | Meaning |
|---|---|
| Each model | `variables` maps every integer variable to inclusive finite [lb, ub]. Use [0,1] for binaries. `rows` maps names to sparse coefficient maps under `a` with `lhs`, `rhs` or both. Omit infinite sides. The `objective` has `a` and additive `offset`. The empty variable map has one assignment. |
| Each step | Unique `id`, `model` after this operation, `preserve`, and `lift`. Map **every previous variable** to an affine expression with `a` on new variables and `offset`. Include identities for retained variables. |
| Preservation | `all_feasible` requires the entire previous feasible set in the lift image. `all_optima` requires all previous minimizers or maximizers. `one_optimum` permits ties to disappear. Every mode checks feasibility and objective equality for **each** lifted point, equal optimum and matching feasibility status. |

The checker enumerates each snapshot once. A finite optimum is attained in these domains. Thus matching best values and a valid lift cover at least one optimum. Two infeasible models pass vacuously. Exit 0 means all step contracts passed on this finite trace. Exit 1 gives the earliest failed step, a failed lift or a missing preimage, with missing optima shown first. Subsequent reports compare adjacent snapshots even after a failure. Exit 2 blocks malformed data or a budget overrun. `--max-points` defaults to 100000 total assignments before row filtering. Shrink large examples with the offending variables and their dependencies intact.

This tests the supplied linear integer snapshots and deterministic lift. It cannot verify omitted rows, unbounded directions, continuous domains, LP bases, dual solutions, or a general rule on unseen problems. For a mixed model, test the actual inverse on chosen points in original precision, then recheck the continuous completion with discrete choices fixed. Do not replace continuous columns with an integer grid and claim equivalence.

## Locate the first implementation error

- At the [two-variable call site](https://github.com/scipopt/scip/blob/b8eaf989f9168f966a471b2039ffb75d925d5202/src/scip/cons_linear.c#L9498-L9523), distinguish infeasibility, a performed aggregation, and permission to delete the equality. [SCIPaggregateVars](https://github.com/scipopt/scip/blob/b8eaf989f9168f966a471b2039ffb75d925d5202/src/scip/scip_var.c#L10534-L10596) can return successfully without aggregating. Log both original and active IDs, resolved scalars, constants and all three flags. Check [two names resolving to one variable](https://github.com/scipopt/scip/blob/b8eaf989f9168f966a471b2039ffb75d925d5202/src/scip/scip_var.c#L10637-L10663).
- Save the inverse at commit time. Unwind accepted steps in reverse order. Compare the lift against the previous row system **before** a later repair can hide the defect. [SCIPcheckSolOrig](https://github.com/scipopt/scip/blob/b8eaf989f9168f966a471b2039ffb75d925d5202/src/scip/scip_sol.c#L4387-L4422) requires a complete point and checks bounds, integrality and nonmodifiable constraints. Recompute the original objective separately.
- For failures specific to parallel presolve, replay the **same proposed transactions** in commit order. Gleixner, Hoen and Gottwald's [PaPILO paper, §2.2, pp. 6–7](https://arxiv.org/pdf/2206.10709v3#page=6) describes read-only proposals with validity dependencies checked against the changed matrix. Fig. 3 needs both a row and column bounds intact for a singleton substitution. [Table 7 and discussion, pp. 17–18](https://arxiv.org/pdf/2206.10709v3#page=17) distinguish competing substitutions from work made obsolete by row deletion. A rejected transaction may be redundant or may need another round.
- As a local regression, have two proposals eliminate the same variable from different equations. Capture the row and bound versions each read. Commit the first, then reject or recompute the second if a premise changed. Never append undo entries for rejected work. Count proposals, rejected duplicates, delayed reductions, actual commits, extra rounds and total time. When legality is unclear, leave the original equation active and rerun with that transformation disabled.
