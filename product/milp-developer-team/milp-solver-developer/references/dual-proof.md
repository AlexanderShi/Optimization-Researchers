# Replay an LP conflict before pruning or sharing it

Use a [known witness](witness.md) to refute an enforced row. Use this check when you have the **source rows and multipliers**. Distinguish the scope in which an aggregate holds, the box where it proves a contradiction, and any incumbent threshold it needs. These can all differ.

## From an LP ray to a regression

```bash
python scripts/check_dual_proof.py assets/dual-proof.json
uv run --no-project --isolated --with pyscipopt==6.3.0 python scripts/check_farkas_scip.py
```

The [first command](../scripts/check_dual_proof.py) uses only Python 3.10+. In [the fixture](../assets/dual-proof.json), x + y ≥ 3 and y − z ≤ 1 imply x + z ≥ 2. At L, the additional row z ≤ 0 implies x ≥ 2. For minimization, imposing x + 5 ≤ 6 makes this impossible. The original problem at L remains feasible at (2,1,0).

| Target | What the replay establishes |
|---|---|
| original | The logged combination yields 0 ≤ −1. Only the objective-restricted subproblem is ruled out. |
| sibling | The row local to L is unavailable. Rebuilding without it allows (1,2,1), which reaches 6. |
| relaxed | At L with limit 7 the rebuilt row is 0 ≤ 0. Equality gives no contradiction. |
| without_incumbent | Dropping the cutoff leaves x ≥ 2. The old prune requires reconsideration. |
| infeasible_child | At L with x ≤ 1, even the rows without a cutoff contradict the box. |

The [second command](../scripts/check_farkas_scip.py) solves two tiny continuous LPs with the same two global rows, 0 ≤ x ≤ 1, 0 ≤ y ≤ 2 and 0 ≤ z ≤ U. At U = 0 a pricing callback records [Farkas values](https://pyscipopt.readthedocs.io/en/v6.3.0/api/model.html#pyscipopt.Model.getDualfarkasLinear) on the transformed modifiable rows. All columns are present. At U = 1 the solution is (1,2,1). On PySCIPOpt 6.3.0, SCIP 10.0.2 and SoPlex 8.0.2, the first ray was (1,−1). After orientation the weights are (1,1). The margins are 1 and 0. Other valid rays can have other scales. Add `--trace` to emit just the reusable JSON. Presolving, separation and heuristics are disabled to isolate this callback. The fixture observes a ray, not the internal admission of a conflict constraint.

## Replay a solver trace

Export one LP in a single variable space, undo row scaling consistently and account for any nonzero row constants. Hold matrix, pricing completeness, cutoff units and numerical policy fixed. These scripts use exact arithmetic on the **encoded** numbers. Fractions such as `"2/3"` work. A rounded decimal export can change the result.

- `variables` gives each column's global [lb, ub]. Use null on an infinite side. Include every column that can affect the proof. For a restricted LP first verify the ray against missing columns or keep the conclusion restricted to that LP.
- `rows` maps stable IDs to a sparse coefficient map `a`, finite `b`, `side` (<= or >=), and `path` where the row became valid. Split ranged rows or equalities into individually named sides. `weights` supplies one **nonnegative** multiplier per side after orientation. Zero ignores a row. Do not take absolute values to fix a sign error.
- Paths are arrays of branch labels from one root, with [] global. A row applies only along its exact prefix. Include inherited premises when assigning paths. Equal depths do not imply a common subtree. Never reuse a path across a different tree, restart, transformed model or changed objective without a separate proof.
- Optional `cutoff` supplies `sense`, `a`, additive `offset`, original inclusive `limit` and positive `weight`. Encode the actual comparison threshold. Min uses f ≤ limit and max uses f ≥ limit. Do not supply a raw incumbent where the solver uses an adjusted or scaled threshold. Derived rows with hidden cutoff dependencies must be expanded first.
- Each member of `targets` has unique `id`, `path`, `bounds` and optionally a current inclusive `limit` when using a cutoff. Include **all** node bounds that differ from global intervals. Missing columns inherit global bounds. Omitting the limit or setting it to null withdraws the cutoff.

For the normalized inequality a·x ≤ b, take each positive coefficient at its lower bound and each negative one at its upper bound. Cancel exact zeros first. Only min(a·x) − b > 0 proves a contradiction. An unbounded minimizing term gives no finite proof. This is the sign-reversed form of [Witzig, Berthold and Heinz, ZIB 19-54, pp. 6–8, (5)–(6)](https://optimization-online.org/wp-content/uploads/2019/12/7502.pdf#page=8). Their treatment of local rows sets unsupported weights to zero and checks again. [Proposition 6, pp. 14–15](https://optimization-online.org/wp-content/uploads/2019/12/7502.pdf#page=16) explains the cutoff dependence and strengthening after an improved incumbent.

`as_logged` is null when a row or cutoff premise is lost. `without_cutoff` uses applicable source rows only. `rebuilt` also substitutes the current limit if present. Rebuilding never restores the validity of a stale stored row. A free column, zero margin or failed combination means **unproved** and does not establish feasibility. Exit 0 requires the logged proof to apply and contradict every requested target. Exit 1 flags at least one failed reuse, as intended in the fixture. Exit 2 blocks malformed input. Trust in the source rows, their scopes and the exported bounds remains the caller's responsibility.

## Patch and measure

- On the [SCIP 10.0.2 proof path](https://github.com/scipopt/scip/blob/b8eaf989f9168f966a471b2039ffb75d925d5202/src/scip/conflict_dualproofanalysis.c#L1709-L1746) compare minimum activity, infinity flag, feasibility tolerance and validity depth. Even a constant contradiction cuts at a specific ancestor. Examine the [local insertion path](https://github.com/scipopt/scip/blob/b8eaf989f9168f966a471b2039ffb75d925d5202/src/scip/conflict_dualproofanalysis.c#L1127-L1142) before sharing. Keep logical scope and storage location separate.
- For updates, inspect [the eligibility gate, scaling and objective correction](https://github.com/scipopt/scip/blob/b8eaf989f9168f966a471b2039ffb75d925d5202/src/scip/conflictstore.c#L1422-L1476). If the old cutoff or path no longer applies, suppress the cached inference and revalidate dependent prunes or restart from a valid state. The exact screen here does not emulate SCIP tolerances or certify a full solve.
- Compare updates enabled and disabled at identical budgets. Log eligible proofs, attempted and successful updates, propagation work, actual deductions and first affected incumbent. [Table 5, p. 26](https://optimization-online.org/wp-content/uploads/2019/12/7502.pdf#page=28) reports a time ratio of 1.005 on 161 affected observations and 1.044 on the ≥1000 s subset of 80, with updates enabled versus disabled. [The setup, pp. 20–21](https://optimization-online.org/wp-content/uploads/2019/12/7502.pdf#page=22) counts model-seed pairs, using a 1 s shift. Keep that historical comparison separate from a new default decision.
