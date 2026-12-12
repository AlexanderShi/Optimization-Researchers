---
name: milp-solver-developer
description: |
  Build, debug and test MILP solver internals. Use for wrong results or regressions in presolve, postsolve, conflict learning, separation, branching, primal heuristics or parallel search. Replay reductions, LP proofs and invalid cuts. Run matched SCIP experiments on LP or MPS files and audit solve losses and incumbent trajectories. Triggers: "MILP solver developer", "milp-solver-developer", "MILP 求解器开发", "MIP 求解器开发", "SCIP 插件排错", "求解器组件回归". Use the named roundtable for a panel. Excludes model formulation help and general solver usage.
---

# MILP solver development

Work directly on the user's implementation or evidence. For a requested patch, find the owning routine and test entry point, reproduce the failure, implement the smallest reversible change and run the relevant tests. For a design question, give the insertion point, data read and written, guard, budget, fallback and a failing test the developer can run. Use the user's language. No panel or checkpoints unless requested.

[中文快速上手](references/quickstart-zh.md) includes copyable prompts and a worked comparison. For a user who supplied a case, start directly with that case.

## Start at the symptom

Read only the relevant row and its reference. Paths below start at this skill. The sibling research skills supply dated methods and negative results. Start with the named skill and the symptom table in its `references/solver-developer-playbook.md`. Use its Parts Map when present. If a sibling isn't installed, the local guides and scripts still work. Keep local design choices and test inputs separate from published findings.

| Evidence | First decision | Next resource |
|---|---|---|
| New infeasibility, worse claimed optimum, seed-dependent feasibility | Stop speed comparisons. Replay the first inference that loses the known witness or invalidates a bound. | [Replay a witness log](references/witness.md), [validity conditions](references/diagnosis.md#validity), [cut regression](scripts/check_separator.py) |
| Missing alternative optima, substitution, stale parallel reduction or broken primal postsolve | Check the promised set of solutions and undo each step, including the objective constant. | [Enumerate and lift a small integer trace](references/presolve.md), `edward-rothberg` and `gerald-gamrath` for presolve |
| Infeasible LP, stale cutoff, imported conflict or unexplained prune | Rebuild the inequality from its premises. Separate row scope, box contradiction and objective restrictions. | [Replay a dual proof](references/dual-proof.md), [live SCIP ray](scripts/check_farkas_scip.py), `timo-berthold` for local learning and conflict resolution |
| Exact and floating results disagree, postsolve loses a basis | Identify the original claim and required artifacts. Isolate the first unverifiable inference or transformation. | `ambros-m-gleixner` for numerical checks and proofs, [witness replay](references/witness.md) for primal counterexamples |
| A pricer times out or finds no column | Recompute the score using the right dual or Farkas ray. Require valid bound evidence before pruning. | `marco-e-lubbecke` for restricted masters, `milp-roundtable` for the pricing replay |
| Root bound improves, solve stalls | Hold generators fixed while varying selection, then hold selection fixed while varying generation. Count LP work after admission. | [Separation](references/diagnosis.md#cuts), `matteo-fischetti` for query loops, `michael-perregaard` for split cuts, `tobias-achterberg` for selection |
| Strong branching or reduced pricing prunes a known solution | Separate queue score from certified child and subtree bounds. | [Pruning checks](references/diagnosis.md#validity), [two-child regression](scripts/check_branch_bounds.py) |
| Fewer nodes, more time | Separate branch scores, side effects, selector order and the cost of stronger bounds. | [Branching](references/diagnosis.md#branching), `gerald-gamrath` and `michael-perregaard` |
| Late or poor incumbent, expensive sub-MIPs | Check eligibility before frequency. Compare the entire trajectory at the same horizon. | [Primal search](references/diagnosis.md#primal), [RENS replay](references/scip.md#replay-a-zero-call-count), `timo-berthold` and `edward-rothberg` |
| Added workers idle or diverge | Compare work inflation, idle time and first divergent publication. | [Parallel search](references/diagnosis.md#parallel), `michael-perregaard` and `edward-rothberg` |
| Local LP or MPS and a proposed SCIP setting | Change one parameter, check original-space solutions and keep both arms on the planned schedule. | [Run SCIP on the user's models](references/pairs.md) |
| Default, option or revert | Look at changed answers and lost solves before ratios. Separate target and other classes. | [Run comparison](references/measurements.md) |
| Patching SCIP | Confirm revision and follow the callback in that tree before copying a setting. | [SCIP 10.0.2 source map](references/scip.md) |

For a branch-and-price bound or exact proof, use the installed `milp-roundtable` skill's `references/replay.md` or its repository copy under `product/milp-team/`. Respect explicit requests for a named researcher or team. Read only the skill, the indicated component, and its open evidence. Leave evaluation files, sealed items and private sources closed.

## Run a check

From this skill's directory, start with the matching command. Python 3.10+ is enough for the first two. Use the third to exercise SCIP callbacks in an isolated environment with uv, or add `--scip` in an existing PySCIPOpt environment.

```bash
python scripts/check_separator.py
python scripts/compare_runs.py assets/runs.csv --plan assets/schedule.csv --traces assets/incumbents.csv --brief
uv run --no-project --isolated --with pyscipopt==6.3.0 python scripts/check_separator.py --scip
```

Expect a lost optimum of 2.25 in the intentionally broken cut example. In the synthetic paired example, a time ratio below one hides a lost solve on `edge/0`. Replace the example files only with independently checked data matching the [CSV contract](references/measurements.md#supply-matched-evidence).

For the same [six-binary model](assets/cycle.lp) or the user's files, follow the [paired SCIP runner](references/pairs.md). Add `--stats` for SCIP's native counters including root LP and strong-branching work. Its result directory includes full solution vectors. Keep it private.

## Make the decision reproducible

- Extract the build, regression instance, seed, threads, tolerances, limit and last good result from available artifacts. Pin the objective sense and offset. If evidence is missing, identify the single observation that changes the decision and provide the command or trace point to get it. Never report an unrun test as passed.
- For a replay, freeze the point, candidates and order, model, variable map, scaling, numerical tolerances, and stopping rule. Give the smallest witness or counterexample. Keep the original, failing and repaired outcomes visible.
- Prove scope and correctness before tuning. Log **why** the change ran or was skipped. Count wasted work as well as successful interventions. Budget in an observable unit such as LP iterations, row visits or sub-MIP nodes. Make disabled behavior identical to the old path.
- Read the [measurement contract](references/measurements.md) before using `scripts/compare_runs.py`. Use the supplied synthetic CSVs only to verify the pipeline. Success there establishes no speedup. If the user provides raw logs, retain run keys and the source of each field. Do not infer an original-model check from a solver status.
- End with the disposition justified today, the smallest reproducer or regression test, measured results and one condition that would change the decision. Name unresolved risks. Check API names and defaults against the target build. Treat closed-solver behavior beyond the public record as unknown.
