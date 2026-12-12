# Find a lost feasible point

Use [check_witness.py](../scripts/check_witness.py) when a new separator, exported bound or conflict inequality should preserve **every feasible point in its stated scope**. Start with a known feasible point from a prior build. A single counterexample refutes a validity claim. Keeping this point does not establish validity or optimality.

## Replay

From the skill folder, with Python 3.10+ and no packages, run

```bash
python scripts/check_witness.py assets/witness.json
python scripts/check_witness.py my-replay.json --row-tolerance 1e-7
```

The [fixture](../assets/witness.json) intentionally exits **1**. The checked objective is 9/4. Event 1 is local to z=0 and cannot exclude this z=1 witness. The lifted global row in event 2 accepts it. The unlifted row in event 3 is now marked global. Its activity 3 exceeds the right-hand side 2 by 1. Change only the last scope to `local` in a copy to test the repair. The [SCIP separation fixture](../scripts/check_separator.py) independently solves three versions of this model.

## Input contract

Export original-model rows and a chronological log with stable identifiers. Reconcile any presolved variables, aggregations, signs and objective offset before using this representation. The checker treats every finite decimal exactly as written. Use strings like `"1/3"` for recurring fractions. Duplicate JSON keys, undeclared variables and misspelled fields block scoring.

| Object | Meaning |
|---|---|
| `variables` | Map each name to `type` (B binary, I integer, C continuous), `lb`, `ub` and exact `value`. Use null for an infinite variable bound. Include fixed variables too. |
| `objective` | Provide `sense` (min or max), sparse coefficient map `a`, additive `offset` and independently expected `value`. No sign conversion. |
| `rows` | Map original row names to objects containing `a` and one or both of `lhs` and `rhs`. Each row means lhs ≤ a·x ≤ rhs. Omit an infinite side. Move row constants to the sides. |
| `events` | A nonempty ordered list. Each entry needs a unique `id`, the **applied** `scope` (local or global), named `premises` in row format and the submitted `row`. A bound change is a one-variable row. |
| `premises` | For a local event supply its entire applicability domain, including inherited restrictions. At least one premise is required. For a global event these record provenance only. No premise limits where a global row is applied. Use `{}` if there are none. |

The code checks domains, objective and original feasibility exactly before evaluating any event. It checks every event against the same original point, including the suffix after a conflict. It does not infer missing premises from the previous event. Keep only rows that were actually enforced. Run a separate replay on candidates to examine a generator.

## Interpret the exit

- **0** means this witness survived the applicable events. Inspect `applicable` and `outside_local_scope`. An empty applicable set tests no row.
- **1** means `first_exact` identifies the earliest exact exclusion in input order. `first_above_tolerance` is the earliest violation strictly larger than the chosen absolute row screen. It may be null. The optional tolerance is diagnostic and never changes the exit code. Preserve row units, scaling and actual solver tolerances in the report.
- **2** means the data or witness failed validation. No result is emitted on stdout. A floating-point point that fails an exact check may reflect export precision. Do not silently round it or relax the model.

Do not use this schema to reject a strong dual reduction, objective cutoff, symmetry representative, incumbent-improvement subproblem or other operation allowed to exclude feasible points. For those, check the promised replacement, equivalence or proof. A non-linear or special constraint requires a separate original-model check unless a faithful linear representation is available. Keep a record of exact input bytes and any missing model features.
