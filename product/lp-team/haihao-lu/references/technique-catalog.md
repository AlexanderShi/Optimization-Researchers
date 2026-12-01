# Haihao Lu · Technique catalog

2026-12-01

Use a device when its assumptions and work fit the decision. Transfers to a new solver or proof are proposed experiments. The evidence ledger gives the card-backed source applications, editions and credit. [Evidence ledger](research/09-evidence-ledger.md#card-key)

## Proof devices

- **Recover the metric from the update.** Rearrange a step as P(z − T(z)) ∈ F(T(z)), locate the witness at T(z), and show that the map and the bound are well-defined on the quotient if P is singular. List the coordinates a zero seminorm can hide. [H018 pp. 3–5] [H019 pp. 8–10] [D037 pp. 7–10] [H008 pp. 23–29, 36–38]
- **Turn an inner estimate into an epoch contraction.** Upper-bound the progress statistic after a window, lower-bound it by distance on the relevant region, and show that the restart image inherits contraction. [D022 pp. 13–19] [D032 pp. 22–24] [H013 pp. 8–11, 26–28]
- **Translate the approach and tail systems separately.** Protect strict signs with margins, rule out a late crossing, then remove the identified zero columns and use the reduced homogeneous error bound. [D033 pp. 13–24] [H013 pp. 12–19] [H008 pp. 10–13, 36–42]
- **Prove retention before using a local bound.** For a close start, control the whole iterate or restart path by small movement, a gap ball or a geometric sum of anchor displacements. [D015 pp. 10–17] [H007 pp. 13–21] [D036 pp. 7–8, 11–12]
- **Pass to a moving frame.** Derive the displacement of the implemented map, match translated projection branches to a feasible auxiliary iteration and check the final ray in original coordinates. [D029 pp. 10–24] [H013 pp. 19–26]
- **Use affine-branch drift to recover a basis.** With an exact primal–dual optimal pair in standard form and a full-row-rank constraint matrix, use signed null-space directions and ratio tests to shrink the primal support until its columns are independent. Let D index the dual-tight columns. For a dual push, take the paper’s perturbed direction d with Aᴅᵀd = 0, sign it to reduce an inactive slack, and ratio-test to the next tight constraint. Repeat within the dual optimal face until Aᴅ has full row rank. Complete the basis with independent tight columns after eliminating the primal support. [H002 pp. 8–13, 20–23] [D033 pp. 20–24]
- **Price the reference step with the curvature bound.** Verify Lh − f is convex and derive the actual minimization and gradient costs for the chosen h. [D007 pp. 4–11, 19–23] [D008 pp. 14–18] [H022 pp. 76–78, 90–94]
- **Isolate a term in a rate.** Use an exactly soluble bilinear mode or an independent hard quadratic block to test each claimed dependence under the stated method class. [D022 pp. 19–25] [D036 pp. 20–23]

## Design moves

- **Keep native constraints with cheap projections.** Expose box or sign projections and sparse products before introducing slacks. Test a joint projection when a block has exploitable structure. [D041 pp. 5–6, 26–27] [H003 pp. 10–18] [H005 pp. 7–14]
- **Make the transformed state exact.** Derive an affine recurrence for what the next step consumes, reuse products already formed, and compare with direct recomputation on identical inputs. [D014 pp. 4–5, 9–12] [D037 pp. 6, 17–18, 29] [H013 pp. 8–11, 26–28]
- **Choose where sparse work runs.** Price CPU shards balanced by nonzeros, a resident device loop or batched compiled execution. Count transfers, vector kernels and reductions at their actual frequency. [D041 pp. 12–13] [D032 pp. 8–11] [D030 pp. 6–11]
- **Give restart and output checks explicit schedules.** Name the progress statistic, measured iterate, reset state, weight action and final acceptance test. Record which checks share products. [D016 pp. 4–7, 18–19] [H009 pp. 4–7] [D037 pp. 14, 17–20]
- **Separate common step from primal weight.** After changing the map, compare fixed spectral and adaptive steps to a common tolerance while logging the primal weight and the cost of its update. [D016 pp. 3–7] [H009 pp. 4–6] [H013 pp. 26–29]
- **Gate a bounded recovery on a qualifying object.** Trigger feasibility repair when the gap qualifies, cap each subsolve and verify the assembled output, or run crossover when the caller needs a basis. [D041 pp. 10–12] [H002 pp. 10–16] [H001 pp. 7–8, 17–19]
- **Split a costly prox into explicit updates.** Introduce a block whose inclusion gives cheap projections or a sparse product, then price the extra state and exploit diagonal structure separately. [D037 pp. 4–10, 15–18] [H003 pp. 10–18]

## Experiment and evaluation protocols

- **Reproduce the destination baseline.** Warm both builds on one device and match input, presolver, accuracy and timed work for a porting claim. [H015 pp. 4–5] [D032 pp. 11–14]
- **Ablate event dependencies.** Write which updates a removed event also controls. Preserve their clock if feasible, keep the restart grid when varying exit checks, or cross the switches. [D016 pp. 18–19] [D036 pp. 23–25] [D037 pp. 14, 18, 20]
- **Validate the requested output.** Store native solver tests and retest in original units. Include recovery for a basis or a normalized margin and residual for a ray, with the achieved error. [D032 pp. 11–14] [D041 pp. 15–18] [H002 pp. 24–30] [D029 pp. 24–26]
- **Publish two denominators.** Give all-instance caps, times and completion counts beside the common-solve iteration or product statistics, with inclusion rules for each. [D032 pp. 11–18, 24–26] [H003 pp. 13–20] [D037 pp. 19–25]
- **Record an activity marker as well as a residual.** Pick a high-accuracy reference and locate the last identifiable-coordinate change. Keep traces that stall within the plot horizon. [D033 pp. 25–27] [H008 pp. 14–16] [H011 pp. 31–33]
- **Match the application’s objective and clock.** Compare tying decisions and keeping them individual at a similar solve cost. Show the restriction’s predicted objective cost separately and keep the incumbent’s best row. [D034 pp. 31–42] [H003 pp. 13–20]
- **Freeze a deployable choice before evaluation.** Use disclosed development instances and show hindsight-selected settings only as an oracle. [D016 pp. 15–17] [H003 p. 30]

## Writing moves

- **Draw a discriminating example before the theorem.** Use a shared start or a pair of independently variable geometric quantities, then explain the first meaningful divergence. [D042 pp. 3–4] [D033 pp. 2–6] [H013 pp. 6–7] [H008 pp. 12–16]
- **Give implementation and proof their own specifications.** Put the production update, stopping test and data movement next to the theorem’s controlled iterate, metric and parameter conditions. [D032 pp. 8–11, 22–24] [D041 pp. 6, 10–12, 27–29] [D037 pp. 4–18]
- **Let the table delimit the claim.** Put the test set, acceptance, clock, denominator and a losing row in reach of the comparison. [D032 pp. 11–18] [H003 pp. 13–20] [D041 pp. 15–18]
- **Attribute the operation, not just the paper.** Name the contribution or code action that the public record assigns, and preserve joint credit for designs without individual attribution. [D041 p. 19] [H015 pp. 1–2, 7] [H009 pp. 1, 4–6]

