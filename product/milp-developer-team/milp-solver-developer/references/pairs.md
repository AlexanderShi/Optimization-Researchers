# From a model to a paired SCIP run

Use this when the proposed change is a single numeric or boolean setting in one SCIP build. For a source patch or different binaries use their native harnesses and [compare the paired tables](measurements.md). Use existing logs first. Check the user's time budget before starting a large grid.

## One runnable experiment

From the skill directory, use a fresh output directory. This runs a six-binary [model](../assets/cycle.lp) four times with a 10-second limit per solve. It prints the actual default and the proposed value.

```bash
uv run --no-project --isolated --with pyscipopt==6.3.0 python scripts/run_scip_pair.py assets/cycle.lp --out cycle-pair --param separating/maxroundsroot --value 0 --seeds 0,1 --seconds 10
python scripts/compare_runs.py cycle-pair/runs.csv --plan cycle-pair/schedule.csv --brief
```

If PySCIPOpt is already installed in the target environment, run `python scripts/run_scip_pair.py` with the same arguments. Use the build under investigation for a regression. The example wheel tests the harness. Verify the [cycle optimum](diagnosis.md#validity) of 2.25 in each arm. Small examples test the plumbing and can have noisy timing.

Replace the example file with one or more trusted local files, for example `case.lp batch/p0201.mps.gz`. Each needs a distinct stem. Plain linear LP and MPS with continuous, integer and binary columns are supported. Python handles gzip in a temporary directory. Files and solutions stay local. Results contain **variable names and solution values**. Keep them with the user's model data. No existing output directory is overwritten.

- Each seed is a SCIP `randomization/randomseedshift`. The default is `0,1`. The runner snapshots each input, records the SHA-256 of the decompressed bytes, writes the full schedule, alternates base-first and test-first pairs and creates a fresh model per solve. Runs are sequential. The default wall limit is 30 seconds per solve. Plan for twice the number of models times the number of seeds, plus setup and checking.
- The base uses the linked solver's defaults with common controls, including one LP thread, one parallel thread, wall clock, no reading time, the same time limit and a feasibility tolerance of 1e-6. It calls `optimize()`. The test changes one parameter after reading. Supported families are `branching`, `conflict`, `cutselection`, `heuristics`, `nodeselection`, `presolving`, `propagating` and `separating`. Use a JSON number or `true` / `false`. A no-op, unknown setting or change to another parameter at that point blocks comparison.
- `separating/maxroundsroot=0` changes the cap on root separation rounds. It does not isolate every row source, establish which plugin ran, or measure the effect of one selector. Check the callback counters in the target solver before attributing the result. Subsolvers can inherit options. A one-parameter comparison alone cannot show where a difference arose.

## Interpret the evidence

1. Inspect `manifest.json` for dimensions of the comparison and `schedule.csv` for the planned keys. Keep the exact build, linked LP library, hardware and host load in the investigation notes as well. The manifest records engine and package versions. It cannot identify every local build flag or machine condition.
2. `attempt-*.json` records the point when available, raw SCIP time, measured solve interval, objective offset and validation results after a solve. A read or model-type failure can occur before an attempt exists. Timing uses [Python's performance counter](https://docs.python.org/3/library/time.html#time.perf_counter_ns) around `optimize()` alone. The [SCIP 10.0.2 Windows wall clock](https://github.com/scipopt/scip/blob/b8eaf989f9168f966a471b2039ffb75d925d5202/src/scip/clock.c#L329-L331) reads whole seconds. A timeout earlier than the external limit or a completion after it blocks the score. Keep the attempt and investigate both clocks.
3. Before presolve, the script freezes the reader's original variable domains, objective coefficients, offset and linear rows. After each solve it recomputes bounds, integrality, row activities and objective with rational arithmetic on the binary floats returned by [PySCIPOpt](https://pyscipopt.readthedocs.io/en/v6.3.0/api/model.html). It uses absolute tolerance 1e-6 and permits relative tolerance 1e-9 for the objective. A failure blocks scoring. The screen shares SCIP's parser, so it cannot detect a misread file, certify exact decimal input, verify a dual proof or establish optimality. Use an independent parser or certificate checker for those claims.
4. Only optimal or time-limited runs can enter the table. An infeasibility claim requires separate verification and blocks this runner. A timeout without a point is allowed with `check=none`. On success, inspect `runs.csv` and `summary.json` using the [measurement contract](measurements.md#read-the-output). Exit 2 means no usable summary. Keep the partial evidence. Never drop the failed pair or turn a missing attempt into a timeout.
5. Look at changed answers, lost solves, seed reversals, LP iterations and nodes before total time. Retain the control if the evidence is narrow. Confirm a performance claim with a separately selected test set and an appropriate instrumented build.

The [runner](../scripts/run_scip_pair.py) and its checks are engineering aids. Version-specific behavior was tested with PySCIPOpt 6.3.0 and SCIP 10.0.2. Recheck settings on the user's build.

## Where did work move?

For a diagnosis add `--stats` to the runner. After each timed solve, it calls [writeStatisticsJson](https://pyscipopt.readthedocs.io/en/v6.3.0/api/model.html#pyscipopt.Model.writeStatisticsJson). Join `counters.csv` to `runs.csv` by instance, seed and arm. The statistics column identifies the corresponding raw `stats-*.json`. A reader-supplied path or problem name that needs JSON escaping gets a stable temporary label in SCIP. The tested Windows build wrote backslashes from an LP path into the JSON verbatim. Use the schedule for the original keys. Missing compact fields stay blank. Different builds may have different tables.

- Start with [first and final root iterations](https://github.com/scipopt/scip/blob/b8eaf989f9168f966a471b2039ffb75d925d5202/src/scip/scip_solvingstats.c#L5429-L5433). A change after the initial LP is a clue to investigate round by round. Several components can change that work.
- Keep the [LP iteration counter](https://github.com/scipopt/scip/blob/b8eaf989f9168f966a471b2039ffb75d925d5202/src/scip/scip_solvingstats.c#L493-L510) and [strong-branch probes](https://github.com/scipopt/scip/blob/b8eaf989f9168f966a471b2039ffb75d925d5202/src/scip/scip_solvingstats.c#L4524-L4528) separate. Check which operations the build charges to each counter. Do not add them blindly or infer an LP time from iterations. Neither count gives the number of enacted one-sided reductions needed for fair-node accounting.
- In [separator.plugins](https://github.com/scipopt/scip/blob/b8eaf989f9168f966a471b2039ffb75d925d5202/src/scip/scip_solvingstats.c#L3610-L3684) inspect root calls for a named separator, cuts found, cuts added to the separation storage from the cut pool (`cuts_added_via_pool`) or directly (`cuts_added_direct`), and cuts applied. SCIP's [source comment](https://github.com/scipopt/scip/blob/b8eaf989f9168f966a471b2039ffb75d925d5202/src/scip/scip_solvingstats.c#L3495-L3503) defines these counts. A pooled row counts again [each time it is added](https://github.com/scipopt/scip/blob/b8eaf989f9168f966a471b2039ffb75d925d5202/src/scip/cutpool.c#L915-L971), so the via-pool count can exceed the cuts found. It can also be zero while the pool holds rows. Rows entering the global cut pool have a count of their own only in the `cut_pool` entry, as its total `cuts_found`. With `separating/gomory/delayedcuts` and `separating/lagromory/delayedcuts` off, the default, a top-level separator's own `cuts_found` minus its `cuts_added_direct` estimates its share of that total (this skill's inference from the same comment). Nested families can overlap. In [cutsel.plugins](https://github.com/scipopt/scip/blob/b8eaf989f9168f966a471b2039ffb75d925d5202/src/scip/scip_solvingstats.c#L3753-L3777) distinguish selected, forced and filtered rows. See [the source map](scip.md) before interpreting a zero.
- In [heuristics.plugins](https://github.com/scipopt/scip/blob/b8eaf989f9168f966a471b2039ffb75d925d5202/src/scip/scip_solvingstats.c#L4098-L4138) compare counted calls, solutions found and improvements. A zero count can follow an early eligibility check. Verify the first guard in a targeted replay.

## Measured example

**Keep the baseline for now.** In one local run with the same root-round change, a shifted time ratio of 0.963 coexisted with an increase from 60.33 to 67.13 total solve seconds. Two pairs in the 10-second bracket worsened by a factor of 1.124. Both came from the same model. An aggregate gain alone would hide the loss. Recompute the result from the [measured CSV](../assets/root-rounds/runs.csv) and [schedule](../assets/root-rounds/schedule.csv) with standard Python.

```bash
python scripts/compare_runs.py assets/root-rounds/runs.csv --plan assets/root-rounds/schedule.csv --brief
```

The [manifest](../assets/root-rounds/manifest.json) gives the input digests and controls. The models are from the MIPLIB 2017 collection. The selection was convenient for a functional check, with two seed shifts per model and one run per arm. The machine was shared. The numbers are observations from 2026-12-12. The public links give the published objective values used for comparison.

| Model | Objective in all four runs | Base → test nodes at seeds 0 and 1 | Base → test seconds at seeds 0 and 1 |
|---|---:|---|---|
| [flugpl](https://miplib.zib.de/instance_details_flugpl.html) | 1,201,500 | 1 → 96, 1 → 159 | 0.016 → 0.030, 0.015 → 0.042 |
| [p0201](https://miplib.zib.de/instance_details_p0201.html) | 7,615 | 17 → 38, 30 → 66 | 0.558 → 0.234, 0.640 → 0.346 |
| [air05](https://miplib.zib.de/instance_details_air05.html) | 26,374 | 327 → 426, 325 → 569 | 28.410 → 31.250, 30.690 → 35.231 |

All twelve runs reported optimal. The largest bound, integrality or row violation in the independent arithmetic screen was below 4 × 10⁻¹³. On p0201, LP iterations fell from 2,041 to 1,641 and from 2,496 to 2,298 while the tree grew. On air05 both LP work and elapsed time increased. A useful next test would measure the initial LP, rounds, rows added and downstream LP iterations separately on a larger, disjoint sample. These three cases cannot identify a responsible separator or estimate a population speedup.

To repeat with downloaded local MPS files, use the [runner](../scripts/run_scip_pair.py) on the same build. The models and solution vectors are excluded from this example.

```bash
python scripts/run_scip_pair.py flugpl.mps.gz p0201.mps.gz air05.mps.gz --out root-check --param separating/maxroundsroot --value 0 --seeds 0,1 --seconds 90
```

A separate [repeat with native statistics](../assets/root-rounds/repeat.csv) used the same schedule and flags plus `--stats`. The shifted ratio was 0.961, while total solve time increased from 59.81 to 66.28 seconds. All non-time run fields matched the first run. The [counter extract](../assets/root-rounds/repeat-counters.csv) replaces the raw file names with two named separators' root call counts from the JSON. For p0201, seed 0, the first LP took 135 iterations in each arm. Final root LP iterations were 609 and 135 respectively, while strong branching took 12,256 and 8,147 iterations. These are measurements of separate counters. The next causal question is which root actions changed subsequent search work.
