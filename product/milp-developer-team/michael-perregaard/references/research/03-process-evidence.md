# Process evidence · From paper to a debugging session

## Establish the unit of intervention

- The 1997 experiment freezes MIPO except for separation. Its initial 1,000-second cap and later 2,000-second comparison answer different questions. The deeper tree run also differs from one cut-generating LP and from the five outer iterations on one CGLP [R001 pp. 12, 18–22].
- The later survey compares a full versus screened multiplier model without reducing the original variable space. A separate table varies adjacent original LP targets [D008 TR pp. 23–27, 30–32]. The 2003 pivot comparison measures one root round, conditional on a 2,000-iteration selection screen, with different implicit and explicit implementations [D009 pp. 21–23].
- The selector experiment crosses eager and lazy bounding with best-first and depth-first order. Only then does it strip incumbent-dependent operations [D006 pp. 8–10, 12]. Transplanting the final ranking would lose the experiment.
- The public parallel deck varies task count on 123 cases and delay on 117. It reports occupied thread equivalents and relative speed separately [R002 pp. 14–16, 22–23]. The barrier report distinguishes an initial LP gain from first feasibility and overall proof [D012 TR pp. 5–7].

## Suggested incident record

This is an original diagnostic structure assembled from those comparisons. For the failing case, keep its exact model revision, objective, presolve and scaling settings, seed, limits, machine, solver build and worker policy. Capture the first divergence as a single record.

| Family | State to preserve | First falsifiable replay |
|---|---|---|
| Split cut | Target point, basis, split row, zero partition per side, chosen pivot and strengthened coefficient mask | Re-evaluate the simple row at the original point. Check eligible domains before considering efficacy [D009 pp. 3, 16, 18–21]. |
| Subspace filter | Candidate IDs before and after lifting, row scope, dominance reason | Restore the discarded row alone and compare the lifted relaxation [R001 pp. 14–15]. |
| Node order | Parent bound, generation and selection incumbents, fresh bounds, forced assignments | Fix one selector and disable forcing, then reduced-cost tests [D006 pp. 8–10, 12]. |
| Bound | Baseline certificate, eligible depth, incumbent, time to first cutoff, final bound at full effort | Replay to both endpoints and separate quality from solve time [D003 TR pp. 10–13]. |
| Restart | Immutable model, committed work units, in-flight transfers, incumbent and witness | Match restored subdomains before running a node [D001 pp. 5–6] [D005 pp. 7–8]. |
| Tuning | Baseline, all changed controls, repeat identifier, workload selection | Retain every trial and remove one change from the bundle [D010 TR pp. 8–10, 16–17]. |
| Scheduler | Logical task, worker, eligible read point and first event seen in different order | Hold task count and alter the physical worker count under deterministic scheduling [R002 pp. 17–21, 26]. |
| Interior point | Domain, point status, proof of a fixing and consumers | Isolate heuristic uses, then require an independent certificate before a global change [D012 TR pp. 4–6]. |

A [runnable exact regression](../../scripts/check_split_row.py) exercises one pivot and a deliberate invalid strengthening. The fixture is original and depends on no vendor solver. It cannot validate the whole correspondence algorithm or the historical speed measurements.

## Sources

[Bound and tuning comparisons](cards/s2-01.md), [ZRAM study](cards/c2-01.md), [cut implementation and tests](cards/cuts.md), [order, scheduling and interior-point controls](cards/c02.md), [version map](../sources/publications/scholar.md).
