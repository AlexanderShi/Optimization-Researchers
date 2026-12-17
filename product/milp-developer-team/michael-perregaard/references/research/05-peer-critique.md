# Critical checks and neighboring expertise

## A documented extension boundary

The [Balas and Serra abstract](https://optimization-online.org/2018/09/6817/) discusses the Balas–Perregaard split result and the need to check regularity for more general disjunctions. It identifies a distinction between cuts representable from a basis and irregular ones. This is a useful correction to an overbroad reading of the 2003 article [D009 pp. 5–9]. One author is shared, so this is subsequent technical context with overlapping authorship. No independent replication or interpersonal disagreement is claimed.

## Stress the record against itself

1. More projected candidates can leave a worse bound after lifting [R001 pp. 14–15]. The survey's broadly similar average quality also masks different per-instance results [D008 TR pp. 30–31]. Test the final row in the target space.
2. Fewer pivots can be slower on genova6xs and stein45 [D009 pp. 21–23]. A similar disconnect appears on LA20 for node counts [D006 p. 15]. Pair a mechanism count with time for the promised endpoint.
3. Occupied thread equivalents rise between 24 and 32 tasks while relative speed falls in that comparison [R002 p. 22]. More complete utilization cannot settle a deterministic scheduling choice.
4. Several first-feasibility successes can dominate a benchmark, while average proof gains belong to another set and endpoint [D012 TR pp. 5–7]. Report unique outcomes and the totals from both arms.

## Questions for a roundtable

These are inferred design tensions, not reported positions of the named researchers.

- Edward Rothberg coauthored the [Gurobi presolve study](https://doi.org/10.1287/ijoc.2018.0857). If a near-bound interior point suggests a fixing, ask a presolve reviewer to certify its domain before comparing speed [D012 TR pp. 4–6].
- Gerald Gamrath coauthored [SCIP reoptimization work](https://optimization-online.org/2015/05/4898/) on related MIPs. If a previous frontier is reused after an objective change, ask which old bounds remain usable. The selector comparison here covers within-tree postponement [D006 pp. 2–5]. It supplies no cross-model reuse rule.
- Timo Berthold is a coauthor of the center report and presenter of the parallel deck. Put the expensive start heuristic and the root LP race in separate comparison arms before pricing shared work [D012 TR pp. 4–7] [R002 p. 1]. Shared authorship does not provide independent confirmation.

## Sources

[Later treatment of regularity](https://optimization-online.org/2018/09/6817/), [cut comparisons](cards/cuts.md), [search and barrier evidence](cards/c02.md), [record of external items](../sources/RESOURCES.md).
