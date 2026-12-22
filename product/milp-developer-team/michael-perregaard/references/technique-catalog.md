# Michael Perregaard · Technique catalog

Choose a move that could falsify your current explanation. These are transferable actions derived from the cited examples. The [card key](research/09-evidence-ledger.md#card-key) fixes versions and attribution. For an implementation follow the [developer playbook](solver-developer-playbook.md).

## Proof devices

- **Two term certificates.** Combine valid inequalities with nonnegative multipliers on each side and compare the common RHS and columnwise upper envelope [D008 TR pp. 14–17].
- **Domain recovery.** Restore omitted coordinates and their original bounds before testing the lifted row in the original relaxation [R001 pp. 4–7] [D008 TR pp. 14–17].
- **Eligibility mask.** Apply the fractional-part strengthening only to eligible other binary variables. Use a negative coefficient and a continuous variable as controls [D009 pp. 3–5].
- **Basis correspondence.** Start with a fractional split, positive split multipliers and the required basic components before inferring a corresponding tableau [D009 pp. 5–9].
- **Composite row.** Eliminate the entering variable by a row combination, retain the departing variable and check the new split RHS remains strictly interior [D009 pp. 18–20].
- **Relative interior.** Use a whole-region point for an exact always-tight argument. Distinguish its domain from the LP optimal face [D012 TR pp. 4–5].
- **Inherited bound.** Use a valid parent bound to reject an unpromising child at selection before recomputing its relaxation [D006 pp. 2–5].

## Design moves

- **Change the information in a subspace.** Compare the best term optimum with all term optima, letting each version iterate on one cut generating LP (CGLP) until it finds no further violated cut [R001 pp. 11, 14, 17–18]. For tree runs, give the versions carried forward the same iteration cap. The report carried forward the version with all term optima, beside one in a common minimal space, each capped at five iterations [R001 pp. 18, 21]. Its reference was one iteration in the common space [R001 p. 21].
- **Screen multiplier columns.** Start with the tableau seed, keep its basis, and compare negative-price additions against a full model with the same variables [D008 TR pp. 23–26, 30–31].
- **Diversify the objective.** Generate another target one original LP pivot away after checking the cost of walking alternate CGLP optima [D008 TR pp. 26–27].
- **Price two zero partitions.** Reassign an exact zero separately for the u and v price of a candidate row [D009 pp. 16, 20–21].
- **Filter on the delivered cut.** Compare dominance in projection with the final lifted result and distinguish angle filtering from dominance [R001 pp. 14–17] [D008 TR pp. 18–19].
- **Separate work queues from work timing.** Change eager versus lazy bounding independently of the queue order [D006 pp. 2–5].
- **Share the interior point.** Track the availability of a barrier output and the downstream tasks authorized to consume it [D012 TR pp. 4–7].
- **Transfer a subtree.** Let the application emit child domains independently of queue policy. Bring the balancer to a known state before persisting work. [Check frontier coverage](solver-developer-playbook.md#checkpoint) after changing worker count [D001 pp. 5–6] [D005 pp. 7–8].
- **Separate logical work from physical execution.** Fix task identities and read eligibility before changing worker count in a deterministic replay [R002 pp. 17–21, 26].

## Experimental protocols

- **Replace one routine.** Retain the original solver and compare the new separator at the same frequency with the old one and with cuts disabled [R001 pp. 12, 21–22].
- **Price the screen.** Report model dimensions and pivots together with the final LP bound, then time a full tree separately [D008 TR pp. 30–32].
- **Replay the losing row.** Compare the implicit and explicit implementations on an instance where fewer pivots took longer [D009 pp. 21–23].
- **Cull intermediate rows.** Compare the last cut per split with the union of initial and intermediate cuts at a matched endpoint [D009 pp. 23–25].
- **Price a second bound.** [Run one quality comparison and one timed trial](solver-developer-playbook.md#bound-screen). Record where the cheap bound would already prune and which later iterations become unnecessary [D003 TR pp. 10–13].
- **Identify the intervention.** Separate [replicates from tuning](solver-developer-playbook.md#tuning). Use a held-out suite to validate whether one setting from a bundle actually pays [D010 TR pp. 8–10, 16–17].
- **Strip pruning tests.** Remove forcing first and reduced-cost exclusion second, then recheck the preference between node selectors [D006 pp. 8–10, 12].
- **Keep paired endpoints.** Distinguish time to first feasible solution, time to proof, proof count and progress over time [D012 TR pp. 5–7].
- **Sweep one parallel variable.** Keep task-count and data-delay experiments separate, each with its sample size, reference speed and worker count [R002 pp. 22–23].

## Writing moves

- **Isolate zero gaps.** If the initial LP already has the reference value, record that fact separately. Dividing by the initial gap cannot credit downstream cuts [D010 TR pp. 5–6].
- **Name the denominator.** Explain whether a gap refers to a disjunctive relaxation or an integer optimum [R001 pp. 17–18] [D009 pp. 23–25].
- **Name the shortcut.** State the omitted perturbation step next to any claim of optimality [D009 pp. 20–21].
- **Publish the altered objective.** Preserve a small reproducible test's model changes beside its comparison [D009 pp. 23–25].
- **Retain censored rows.** Distinguish numerical trouble, internal caps and a time or memory limit [R001 pp. 18–22] [D008 TR pp. 30–32].
- **Explain the tail.** Count the few cases responsible for a large feasibility effect before extrapolating to another population [D012 TR pp. 6–7].
