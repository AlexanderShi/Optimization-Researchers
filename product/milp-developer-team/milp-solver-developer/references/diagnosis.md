# Which component failed?

These are proposed engineering tests. Use the named member's records for the historical settings and measurements. Use [the source map](scip.md) for one open implementation. Start with one replay, then widen the experiment.

<a id="validity"></a>
## A result changes

**Freeze the first disagreement.** Archive the original bytes, objective sense and constant, build, parameters, threads, seed and incumbent vector. Recompute original bounds, integrality, row activities and objective from those bytes. Report the row or variable, activity, limit, residual and tolerance in original units. Distinguish a tolerance pass, an exact feasibility check and an optimality proof. Rechecking the returned primal point alone misses valid solutions removed earlier.

**Localize the first destructive event.** Replay single-threaded, feature off and on. Trace the sequence number, node and ancestors, local bounds, inference reason, cutoff at the time, before/after state and witness in the current variable space. If deterministic, bisect a replayable prefix. If switching changes the path, replay the recorded state before one event instead of aligning unrelated node numbers. Preserve the failing test while shrinking the model.

| Event | Required check | Safe fallback |
|---|---|---|
| Row substitution, variable deletion or bound tightening | Store inverse data. Map the witness forward, lift the reduced solution back and recompute rows and objective including constants. For a dual reduction identify exactly which optima must survive. Losing a nonoptimal witness alone need not refute an optimality-preserving reduction. | Skip the unproved reduction, test reductions individually and in composition. |
| New cut or conflict | Trace local bounds, rows, disjunctions and objective cutoff used. An aggregate can arise from several combinations. Retain ordered row IDs, multipliers, coefficient changes and compensating bounds before rounding or dropping a term. Check the witness only where those assumptions hold. Try a sibling or a relaxed cutoff before promoting or reusing the result. | Keep the inference in the proven scope. Suppress it if no proof is available. |
| Bound used to prune | Record LP status, dual-bound validity, missing columns, numerical retry and proof mode. An estimate can rank a node without licensing a prune. | Keep the previous valid bound, retry the solve or pricing, leave the node open until justified. |
| Incumbent returned by a heuristic | Translate variables into the parent. Recheck constraints and integrality before tightening its cutoff. Check residuals after any rounding and postsolve. | Reject the point, retain the previous incumbent and record a reason. |

**For a trace from the user's solver**, [test a witness against the applied rows](witness.md). Treat an out-of-scope local event differently from the same row promoted globally. Require the exact original point first.

**If the claim is different**, match the test to it. For a many-to-one presolve change [enumerate before and after, then lift](presolve.md) under the correct preservation contract. For an LP ray [rebuild the row and its minimum activity](dual-proof.md) at the failing node and at a sibling. For a propagated bound inspect the pre-inference box. A valid resolvent may lose the local contradiction. The optional sibling `timo-berthold/scripts/check_conflict_resolution.py` demonstrates that distinction. Trace each child import back to its starting assumptions even if the recorded reason omits them.

**For a branching error**, run `python scripts/check_branch_bounds.py --sweep`. The [example](../scripts/check_branch_bounds.py) minimizes an integer cost. The inherited lower bound is 3 and the incumbent is 11. One branch has a certified bound of 11. The other has only a restricted-column result of 14. That branch still contains a solution of cost 5. A score of 14 can order its place in the queue. Its usable bound here remains 3. Keep a separate validity bit in **each direction**.

For this two-way split the subtree lower bound is the minimum over both certified or inherited child bounds, including a direction removed by the current cutoff. Recovering a pruned direction after a cutoff is withdrawn is a separate search obligation. A valid full-space pricing certificate can justify a stronger bound even with absent columns. The fixture has no such certificate. Its finite sweep tests the queue and bound contract in isolation. Check the real [probe, LP error and child-creation paths](scip.md#strong-branching) before using it on production code.

**Run the cut counterexample.** From the skill directory, `python scripts/check_separator.py` enumerates all binary assignments and `python scripts/check_separator.py --scip` also runs three isolated solves on its own fixed model. For five binaries on a path, adjacent pairs sum to at most one. A binary z controls the closing edge through x₄+x₀ ≤ 1+z. Maximize Σx − 0.75z. With z=0, summing the five edges and rounding down gives Σx ≤ 2. With z=1, two disjoint path edges and the last variable give Σx ≤ 3. Thus Σx − z ≤ 2 is valid globally. Promoting the first inequality unchanged loses (1,0,1,0,1,1), the optimum at 2.25. The invalid variant can return a perfectly feasible 2.0. Test both the missing witness and the objective. Forced submission is for this isolated regression only.

<a id="cuts"></a>
## Cuts close more gap, time increases

1. Split the funnel at generated, numerically acceptable, submitted, selected, inserted, active after reoptimization, and aged out. Tag rows by generator and scope. Count bound changes and forced rows separately. Record nonzeros, separation time, LP iterations and re-solve time by round. Include rounds yielding zero rows.
2. Replay the **same** candidate rows at one frozen LP to compare admission policies. A change in this replay identifies a selection difference. It does not measure the downstream tree. With the selector fixed, compare generation cost and marginal usefulness of the new family. Then run both changes together in a live solver.
3. If bound and point repeat, record distance between query points and duplicate rows. Try moving the query point while keeping the oracle fixed (Fischetti, Method 2). If LP time dominates, cap added nonzeros or rounds rather than just row count. Set the cap against observed reference work, declare it before validation and revert when marginal progress disappears or total time worsens outside the class.
4. Separate **where a row was generated** from **where it is valid**. To decide whether to separate beyond the root, compare two fixed policies before fitting a predictor. Record only features available by the decision point. Keep all permutations of each model together in a held-out comparison. Count prediction and feature costs, root-only solves and failures. See Berthold's playbook §6A.1 for the study and its narrower split.

<a id="branching"></a>
## Branching shrinks the tree

Keep one record per probe with candidate, fractional value, both statuses, validity flags, gains, iterations, propagations, cutoffs, and the reduction actually committed. Keep probes distinct from processed children. Restore transient LP, bound and propagation state on every exit. Log what is intentionally learned.

Compare the default with the new score at the same trial budget. In a separate controlled experiment split decision quality from side effects using [fair nodes](measurements.md#optional-isolated-strong-branching). For example, 15 → 9 nodes with two extra cutoffs and two extra current-node reductions gives 15 → 17 fair nodes if the old run had neither. The raw count alone cannot establish better choices. Restore production components and measure time, losses and LP work before changing a default. If probing runs out of work, return to the existing score, preserving only independently valid inferences.

**If choices still diverge**, freeze open nodes, bound provenance, estimates at creation, rescore time and tie keys. Compare three decisions separately. Did a plunge stop, which child was preferred, and which queued node was selected next? Record the event that increments a periodic selector's counter. For a heuristic fixing, undo it and dependent reductions before using the result to close a real node. See Gamrath's node processing §§2.2–2.3.

**If an expensive bound shrinks the tree**, first measure its strength on frozen nodes at full effort. Then restore the cheap screen and early cutoff. Log avoided calls, extra time for surviving calls, incremental cutoffs and effects on branch scores. Do not count avoided work as incurred. See Perregaard's bound comparison in the playbook under `#bound-screen`.

<a id="primal"></a>
## No early incumbent, or an expensive neighborhood

- Route by available state. With a solved relaxation but no incumbent, try a rounding neighborhood (RENS) or a guided construction. With an incumbent, test an agreement neighborhood (RINS). Separate scheduling opportunities, eligibility, attempts, accepted solutions and actual improvements. A missing prerequisite will not be fixed by increasing call frequency.
- For RENS, distinguish an empty rounding neighborhood **at this point**, a feasible rounding with proof unfinished, and no answer before the cap. None proves the parent infeasible. For RINS, verify agreement under the configured integrality test. Count remaining discrete variables, not only the fixing percentage.
- Charge copying, presolve, LP work, recursion and parent validation to the attempt. Bound subsolve work with a shared ledger and suppress recursive copies. Compare an earlier call with a later one at equal total budget. Track gap trajectories, [primal integral](measurements.md#optional-incumbent-traces), time to target and proof losses separately. If setup eats the improvement, skip before copying.
- If RINS never reaches a known better point, compare its actual fixing mask with that point offline. Count which fixings block it, how often, and the LP cost of obtaining them. An excluded reference does not rule out other improvements. Keep the reference out of live scoring. Compare less restrictive masks and incumbent-based neighborhoods at the same total cost. See Rothberg's primal heuristics under `#fixing-test`.

<a id="parallel"></a>
## More workers, less progress

Pin build, mode, cores, affinity and per-process threads. Distinguish a portfolio race from one shared tree. At each worker count record elapsed and CPU time, per-worker useful work and idle time, queue depth, copied state, memory peak, total LP iterations and exchange events. Contrast one worker with many, then change only task granularity or synchronization. Increased utilization can mean redundant work. Short jobs can finish before a queue fills.

For replay guarantees compare repeated runs with the **same** worker count and deterministic work budget. Trace the first divergent published event by logical epoch, worker, local sequence, payload and tie break. Compare publication order with execution order. Test stale incumbent and local-cut scope on receipt. If results depend on message arrival, restore deterministic publication or run the reference path. A reproducible objective is weaker than a reproducible search.

**After a checkpoint**, pause mutation and reconcile queued, owned and in-flight subtrees by ID and domain. Verify coverage and any permitted replication, the incumbent vector and its objective. Equal queue lengths can hide a missing subtree. With the sibling installed, run `python ../michael-perregaard/scripts/check_frontier.py` from this skill. Its disjoint binary fixture detects a missing optimum after redistribution even though the surviving incumbent is feasible. For overlapping search verify the union instead of assuming unique ownership.
