# Trace a RENS stall allowance

Use this when a plugin is eligible in principle but never reaches child search, or cumulative child work looks too high. The test vectors below are original arithmetic examples. They are suitable for testing instrumentation. They are not solver measurements.

## Which implementation is under test?

The [SCIP 10.0.2 file reference](https://www.scipopt.org/doc-10.0.2/html/heur__rens_8c.php) credits Timo Berthold. The [tagged source](https://github.com/scipopt/scip/blob/v10.0.2/src/scip/heur_rens.c) and the [pinned file](https://github.com/scipopt/scip/blob/b8eaf989f9168f966a471b2039ffb75d925d5202/src/scip/heur_rens.c) had identical SHA-256 `7cc87684b46856689690247c8c13dc94a398624ba66f0165b5e89d54c9099c89` in the 2026-12-12 check. All line numbers below refer to GitHub source lines. This is a static reading of one file. Check your build, caller, invocation frequency and live parameters before predicting any calls. The companion skill `milp-solver-developer/references/scip.md` covers broader SCIP integration.

Distinguish three experiments.

- The diploma study uses a fixed 500 stall limit and a 10,000-node hard cap [H001 p. 41].
- The doctoral study allows 5,000 total nodes and computes a stall allowance of `0.3 N (I+1)/(C+1) + 500 − 100 C − U` [H002 pp. 112, 123–124]. Here N is parent nodes, I improving contributions, C previous calls and U prior cumulative child nodes. Its sufficient launch threshold is unspecified on that page.
- The [tagged callback](https://github.com/scipopt/scip/blob/b8eaf989f9168f966a471b2039ffb75d925d5202/src/scip/heur_rens.c#L747-L810) has cutoffs, counters, two casts, a clamp and a minimum. The [source constants](https://github.com/scipopt/scip/blob/b8eaf989f9168f966a471b2039ffb75d925d5202/src/scip/heur_rens.c#L65-L96) need not equal your active parameters.

## Reproduce the gate before profiling the child

1. Capture callback entry, timing, depth and parent LP status. In the tagged LP path the callback starts delayed and returns early for an infeasible node, nonoptimal LP, LP objective reaching the cutoff or no LP branching candidates [lines 747–783](https://github.com/scipopt/scip/blob/b8eaf989f9168f966a471b2039ffb75d925d5202/src/scip/heur_rens.c#L747-L783). Count opportunities excluded by the scheduler outside this callback separately.
2. Sample N, C, I and U **at the callback**, recording the exact values returned by the parent node, call and best-solution counters and the local work field. Copy the active quotient, offset, minimum and maximum to the same record [lines 783–807](https://github.com/scipopt/scip/blob/b8eaf989f9168f966a471b2039ffb75d925d5202/src/scip/heur_rens.c#L783-L807). Do not increment C yourself before reconstruction.
3. For these nonnegative synthetic inputs and the displayed constants, use the following independent arithmetic translation of [lines 785–801](https://github.com/scipopt/scip/blob/b8eaf989f9168f966a471b2039ffb75d925d5202/src/scip/heur_rens.c#L785-L801). The last Boolean covers only the allowance.

```python
def allowance(N, C, I, U):
    base = int(0.1 * N)
    credit = int(base * 3.0 * (I + 1.0) / (C + 1.0))
    stall = min(5000, credit - 100*C + 500 - U)
    return stall, stall >= 50
```

| N | C | I | U supplied | Thesis expression | Tagged arithmetic | Passes allowance |
|---:|---:|---:|---:|---:|---:|:---|
| 9 | 0 | 0 | 0 | 502.70 | 500 | yes |
| 109 | 1 | 0 | 0 | 416.35 | 415 | yes |
| 109 | 1 | 0 | 365 | 51.35 | 50 | yes |
| 109 | 1 | 0 | 366 | 50.35 | 49 | no |
| 109 | 1 | 1 | 365 | 67.70 | 65 | yes |
| 20000 | 0 | 0 | 0 | 6500.00 | 5000 | yes |

**Falsification test.** In this file the only `usednodes` occurrences are its [declaration](https://github.com/scipopt/scip/blob/b8eaf989f9168f966a471b2039ffb75d925d5202/src/scip/heur_rens.c#L117), [initialization](https://github.com/scipopt/scip/blob/b8eaf989f9168f966a471b2039ffb75d925d5202/src/scip/heur_rens.c#L739) and [subtraction](https://github.com/scipopt/scip/blob/b8eaf989f9168f966a471b2039ffb75d925d5202/src/scip/heur_rens.c#L794). This file alone does not show it accumulating. Run a controlled repeat in an eligible solve. Record the same heuristic data object's identity, initialization events, child nodes consumed, and U before and after each call. Maintain a separate sum by solve. If U stays zero while the sum grows, report the observed discrepancy with that build and reproducer. Do not assert that setting U to the external sum would improve performance without a paired run. Rows above with positive U exercise the formula even if the callback never observes them.

## If the arithmetic agrees but the count does not

- [Initial fixings](https://github.com/scipopt/scip/blob/b8eaf989f9168f966a471b2039ffb75d925d5202/src/scip/heur_rens.c#L213-L246) use feasibility-tolerant integrality and store exact integral values. [Caller checks](https://github.com/scipopt/scip/blob/b8eaf989f9168f966a471b2039ffb75d925d5202/src/scip/heur_rens.c#L641-L674) include copy resources before entering the child. Log all-integral, too few fixes and insufficient resources separately. Preserve copied variable identities.
- After [presolving](https://github.com/scipopt/scip/blob/b8eaf989f9168f966a471b2039ffb75d925d5202/src/scip/heur_rens.c#L509-L532), compute the drop in child variable count divided by its original count, clamped below at zero. This proxy includes presolve effects. The threshold is half the minimum integer fixing fraction. A rejected copy can already have incurred substantial work.
- [Stall and total limits](https://github.com/scipopt/scip/blob/b8eaf989f9168f966a471b2039ffb75d925d5202/src/scip/heur_rens.c#L430-L438) coexist with an [LP event stop](https://github.com/scipopt/scip/blob/b8eaf989f9168f966a471b2039ffb75d925d5202/src/scip/heur_rens.c#L319-L337) using a strict greater-than comparison against a multiple of the hard node limit. Count solved LPs separately from simplex iterations. Record which stop fired first.
- [Objective restriction](https://github.com/scipopt/scip/blob/b8eaf989f9168f966a471b2039ffb75d925d5202/src/scip/heur_rens.c#L485-L507) is conditional on an available solution. With finite lower bound L, upper bound B and improvement factor f, use the smaller of `B − sum_epsilon` and `(1−f)B + fL` in that code's minimization convention. Without finite L the scaling factor is `1−f` for nonnegative B and `1+f` for negative B, still subject to the strict cap. Example with B = −100 and f = 0.01 gives −101 before the strict cap, where a blind multiplication by 0.99 admits −99.
- [Candidate transfer](https://github.com/scipopt/scip/blob/b8eaf989f9168f966a471b2039ffb75d925d5202/src/scip/heur_rens.c#L568-L586) can try several child solutions after translating them. Log attempted, accepted and improved independently. For an accepted candidate re-evaluate original variables, domains, objective and every original feasibility condition. Treat this last check as a proposed independent validation step. A failed transfer does not establish absence of a feasible rounding.

For the experimental baselines use [the playbook](solver-developer-playbook.md#rens). The [card key](research/09-evidence-ledger.md#card-key) resolves both historical studies.
