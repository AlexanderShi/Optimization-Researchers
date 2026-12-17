# Is the patch worth shipping?

Run from this skill directory with Python 3.10+ (standard library). This is a two-arm diagnostic. It does not certify a model or choose a release default.

```bash
python scripts/compare_runs.py assets/runs.csv --plan assets/schedule.csv --traces assets/incumbents.csv --brief
python scripts/compare_runs.py my-runs.csv --plan schedule.csv
python scripts/compare_runs.py branching.csv --sb-mode current --node-shift 10
```

Use `--brief` for a terminal summary. Omit it for JSON containing every metric by subgroup. The [example schedule](../assets/schedule.csv) is the list of expected pairs.

**Sanity check.** The bundled data are invented to test interpretation. The total capped time ratio is about 0.828, yet the test loses `edge` at seed 0. Both arms time out on the same two pairs. The 10-second bracket has four pairs and only three pairs support the node comparison. Look at the group called `other` before claiming a general gain. On `hard` the candidate finds solutions but positive values against reference zero still score a unit gap.

If you have LP or MPS files and one SCIP setting to test, the [paired runner](pairs.md) generates the run table and independent schedule, including an arithmetic recheck of each returned solution.

## Supply matched evidence

Use a build and configuration identifier for each arm outside the CSV. Keep the input bytes, machine, LP engine, clock, threading, tolerances, objective offsets, termination test and seed schedule paired. Interleave order to expose host drift. For a main-solve knock-out, verify where the switch propagates into subsolvers. Report every other changed setting. Use a separate invocation for different limits or experiments.

[Run CSV](../assets/runs.csv) has one row for each instance × seed × arm. A seed can be a permutation or replicate ID. Supply an independent, pre-run schedule via `--plan schedule.csv`, with columns `instance,seed` and one row per planned pair. The tool checks both arms for every planned pair and rejects duplicates and extras. Without a plan it requires a complete rectangle over the **observed** keys and reports `observed_grid_only`. It then cannot detect an entirely missing model or seed.

| Field | Meaning |
|---|---|
| `instance,seed,arm` | Stable model identity, paired repeat ID, and exactly `base` or `test`. Use distinct instance IDs when changing input data. |
| `limit_s,seconds,nodes` | One positive time budget, measured nonnegative wall seconds, raw nonnegative integer node count. A time-limit event must have reached its limit. Early stops, crashes and node limits are separate outcomes. |
| `sense,status` | `min` or `max`. Supported statuses are `optimal`, `infeasible` and `timeout`. Do not convert an unresolved, gap-limited, ambiguous or failed run to one of these. |
| `primal,dual` | Finite incumbent objective and valid global bound in **original units**. Leave unknowns empty. An optimum requires a primal value, an infeasibility verdict leaves both blank. No infinity sentinels or local estimates. |
| `check` | `ok` only after independent validation of the incumbent on the original problem or of the infeasibility verdict. `none` only on timeout without an incumbent. An unchecked or rejected result blocks scoring. This is a caller attestation. |
| Optional `group,lp_iterations` | Predeclared class and cumulative integer LP iterations. Omit an unused column entirely. A change in iterations is an affected-run proxy. Equal counts do not prove identical paths. |

Before any summary, compare every available feasible objective with every global bound and claimed optimum across arms **and seeds** on that instance. A conflicting verdict, missing pair, bad trace, inconsistent units such as a changed sense, or failed check stops the command (exit 2, stderr, no score). Fix or isolate it and retain it in the release report. Objective decimals are parsed as exact fractions. The comparison screen allows `max(atol, rtol × max(|a|, |b|))` with `--atol 1e-6 --rtol 1e-9` unless specified. Choose a justified budget **before** looking at discrepancies. These are comparison settings, not solver feasibility tolerances. Agreement cannot detect two identical mistakes.

## Read the output

1. Inspect `lost_solves`, `gained_solves` and `unsolved_both`. Treat capped timeout durations as optimistic estimates of time to completion. Examine bounds and primal quality separately on double timeouts.
2. `all` includes all pairs. `one_solved_by_slower_s` retains pairs solved on at least one side and uses cumulative thresholds on the slower capped time (0, 1, 10, 100, 1000 s). Missing thresholds have zero pairs. `common_s` and `common_nodes` use only joint solves. Examine `by_instance`, `by_group`, `by_seed` and both LP-iteration subsets. Do not add overlapping rows. Counts are pairs, not independent models.
3. For each side, compute `exp(mean(log(x+s))) - s`. Divide test by base **after** subtracting the shift. Less than one favors the test. Defaults are `--time-shift 1` second and `--node-shift 100` nodes. Record both, change explicitly for a different protocol. Empty samples and ratios with zero baseline return null. Counts at ±10% compare capped time to a positive baseline using inclusive thresholds.
4. Inspect `zero_time_runs` for timer resolution problems. Check `total_capped_s` for the total wall time charged to this sample. A total weights longer runs more heavily. The brief flags a direction change between the total and shifted mean, and names up to five instances, groups or seeds that move against the overall shifted mean. These flags describe the sample only. Try the [measured example](pairs.md#measured-example).
5. Re-run the baseline against itself and a perturbation with no intended algorithmic gain (e.g. execute scoring in shadow mode). Separate added overhead from changes to the search path. Compare each with the same baseline and key set. Report seed reversals, affected counts and losses, especially outside the target class. A tiny or cherry-picked sample supports a follow-up test. A class-specific improvement may justify an opt-in or a detector whose false positives and cost have also been tested.

### Optional incumbent traces

Add one fixed feasible `reference` objective per instance to every run and supply [event CSV](../assets/incumbents.csv) via `--traces`. Each event represents an accepted, validated incumbent, in nondecreasing seconds for its run. Include the first and last and every improvement. Omit events for runs without a solution. The final trace value must equal the run's incumbent exactly, even near zero. Export both with the same precision. The comparison tolerances do not relax this identity or allow beating a stale reference. If a new incumbent beats the reference, refresh it and recompute both sides.

Integrate the **step** gap to the common limit, including the tail. Gap is 1 before the first solution and for strictly opposite signs, 0 at two zeros, otherwise `abs(p-ref)/max(abs(p),abs(ref))`. This is the Berthold primal integral, not the solver's primal-dual gap. Each arm reports arithmetic mean area in seconds, mean capped first-solution time and no-solution count. Smaller area rewards earlier good solutions. A constant offset can change this measure. Preserve identical objective conventions and inspect the actual trajectories around zero.

To express a preference for early improvements, add `--terminal-importance 0.5` to a trace comparison. Declare the value before observing the trajectories. This retains ordinary area and adds `mean_confined_integral_s` to each arm. Following [Berthold and Csizmadia, Definitions 1–3, pp. 4–6](https://optimization-online.org/wp-content/uploads/2020/07/7910.pdf#page=4), integrate each gap with weight exp(log(ι) t/T), where T is the common limit and 0 < ι < 1. A unit gap throughout costs T(ι−1)/log(ι). Holding ι fixed while moving T changes the entire weighting. Keep the ordinary integral visible and report any ranking reversal.

Check the [two-hour example on p. 7](https://optimization-online.org/wp-content/uploads/2020/07/7910.pdf#page=7). Both traces reach gap 0.1 at 1 s. A reaches 0.01 at 10 s. B reaches 0.01 at 120 s and 0.008 at 1800 s. At T = 7200, A costs 1 + 9 × 0.1 + 7190 × 0.01 = **73.8 s** from the stated times, differing from the printed 73.99. B costs 72.9 s. With ι = 0.5 the same steps give A 53.7365 and B 56.4928 s. The preference reverses. These are constructed trajectories, with no claim about a solver default.

### Optional isolated strong branching

Only use `--sb-mode` in a binary split experiment with the other side effects controlled, a fixed valid cutoff, heuristics off and no learned conflicts from probes. Supply two nonnegative integer columns on both sides. `sb_cutoffs` counts current nodes closed because both trial children were ruled out, `sb_reductions` counts enacted one-sided reductions. Never substitute the number of propagation events, touched variables, trial LPs or unsuccessful scores. For raw nodes η, cutoffs ν and reductions ξ, `current` adds 2ν + 2ξ if changes are applied at the current node, `child` adds 2ν + ξ if a surviving child is created. Require one accounting convention across both arms. Read fair nodes only alongside raw nodes, scoring iterations and time. Omit for multilevel lookahead or uncontrolled side effects.

## Basis and scope

The CSV contract, validation thresholds, grouping and example are engineering choices. The bracket and affected-run design follows Achterberg et al., *Multi-Row Presolve Reductions in Mixed Integer Programming* (2014), file p. 11 in the Achterberg playbook record (D030). Fair-node conventions follow [Gamrath, 2020](https://doi.org/10.14279/depositonce-10710), Lemma 2.1. The trajectory metric follows [Berthold, ZIB-Report 13-17](https://webdoc.sub.gwdg.de/ebook/serien/ah/ZIB/ZR-13-17.pdf), definitions 2.1–2.3. Use the Fischetti skill's Methods 2–4 for loop controls, perturbations and benchmarking.
