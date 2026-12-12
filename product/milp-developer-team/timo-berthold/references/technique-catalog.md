# Timo Berthold · Technique catalog

Use the first matching row to design a test. The moves are transferable readings of the record. For the historical settings, evidence limits and component order see the [developer playbook](solver-developer-playbook.md). Resolve citations in the [card key](research/09-evidence-ledger.md#card-key).

## Proof devices

| Device | How to use it | Basis |
|---|---|---|
| Reason reduction | Verify global implication on the parent domain, then maximize the ≥ row over the earlier local box. If cancellation loses violation after integer rounding, try a valid reason reduction or graph fallback. | [R009 pp. 8–12, 17–19] |
| One-point rounding test | Keep the MIP and continuous domains, intersect each discrete domain with the floor/ceiling interval, and label any certificate with the point and any extra restrictions. | [H001 pp. 37–40] [H002 pp. 107–110] |
| Ternary row events | Group all repair and violation events at each integer threshold before inspecting the total, including the last group. | [R002 pp. 10–12] |
| Conditional dominance | A prior offspring plus all but one parent preserves every previous unanimous fixing. Only a completely optimized old neighborhood warrants the corresponding dominance claim. | [H001 pp. 70–73] |
| Scope of centrality | Separate the whole relaxation, the optimal face and an approximate interior guess before turning a preference into a fixing. | [R004 pp. 4–7] |

## Design moves

| Move | How to use it | Basis |
|---|---|---|
| Pre-root start | Shift from transformed lower bounds, propagate, backtrack one level and test the continuous completion. | [R002 pp. 8–14] |
| Cheap repair before a dive | Use directional locks on rows in the stated orientation, then reoptimize only on a promising unresolved assignment. | [H001 pp. 11–13, 23–29] |
| Multi-reference pump | Give integer targets separate weighted distance terms. Use extrema of LP-feasible histories for a rounding box. Keep the initial point to guarantee containment of the initial RENS box. | [R008 pp. 7–10] |
| Local information | Gate a short CP search. Track scope and pay for node switching. Suppress primal transfers and learned constraints independently. | [R005 pp. 9–17] |
| Pump cycle key | Track the rounded target and objective weight together. Test immediate repetition and deterioration from slow decay. | [H001 pp. 31–36] |
| Two size gates | Screen discrete fixings first. Check the whole model after child presolve to expose continuous work. | [H002 pp. 111–112, 117, 123–124] |
| Two stop limits | Charge each copy and cumulative child work, then bound both total nodes and nodes since an improvement. | [H002 p. 112] |
| Improvement references | Compare agreement with a relaxation, a radius around one incumbent and consensus across feasible parents under a work cap. | [H001 pp. 62–63, 67–76] |
| Shared setup | With several center users, charge the producer once and evaluate each marginal consumer. | [R004 pp. 5–7] |
| Typed exchange | Keep LP snapshots, repair candidates and incumbents in separate pools. Test repair without speculative bound changes. | [D002 pp. 3–4, 8–9] |

## Experiment and evaluation

| Experiment | How to use it | Basis |
|---|---|---|
| Eligibility audit | Report candidate cases, calls, valid transfers, improving calls and affected instances with separate denominators. | [H001 pp. 74–76] [H002 pp. 123–124] |
| Hard-set reversal | Remove the named plugin, then its family. A reversal motivates a scheduling experiment. | [H001 pp. 77–83] |
| Root complementarity | Compare existing, proposed alone and both. Keep coverage, final quality and total root time together. | [R002 pp. 16–17] |
| Diagnostic versus deployment | Use one-point searches before and after cuts, then test off, root and repeated policies with normal competition. | [H002 pp. 113–119, 123–125] |
| Replay on matched infeasibilities | Generate explanations with feedback suppressed, then compare their use and the integrated combination in distinct trials. | [R009 pp. 19–22] |
| Decision after root | Regress the shifted log time ratio for two fixed policies. Evaluate a conservative deployment policy separately and hold out model families for a transfer claim. | [R007 pp. 3–9] |
| Discounted area | Fix terminal importance and deadline, discount the previous gap on each interval, include the tail, and check sign changes by direct summation. | [R006 pp. 4–8, 16] |
| Area replay | Use a frozen reference, the previous gap on every interval, a shared horizon, and a separate proof report. | [R003 pp. 4–9] |
| Risk gate | Count disagreements by problem across seeds, inspect original-space violations, and suspend speed claims when answers are unreliable. | [D001 pp. 3, 6–7] |

## Writing moves

- Walk through one small model where a simultaneous row event changes the greedy decision [R002 pp. 11–13].
- Show which component provided each bound event before claiming who made the solve faster [R001 pp. 5–6].
- Describe the three experimental questions ahead of their tables. Put the child comparison and the complete solve on separate lines [H002 pp. 113–116, 123–125].
- Present the proxy loss and the resulting decision quality separately when choosing a model [D001 pp. 4–5].
