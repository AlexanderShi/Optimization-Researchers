# Tobias Achterberg · Solver developer playbook

> 2026-12-04 · Solver-developer pilot after T4. [Source inventory](research/09-evidence-ledger.md#card-key) · 13 research papers/reports including the thesis, nine recordings, two patents, four decks. Locators give file pages or elapsed time.
>
> *Stated* means Achterberg’s account, *co-signed* joint authorship, *team* vendor reporting, *patent* a claimed design, *caption* unchecked automatic captions. Vendor measurements include internal and public inputs. [H003 pp. 25–26] [T005 9:11–10:53] [T005 47:27–49:11]

## How to use this playbook

- Start with a component or the [symptom table](#symptoms).
- Check the solver, year, inputs and failure paths before implementing a step.
- Match benchmark populations, baselines and endpoints before comparing gains.
- **Test it** gives *inferred* experiments using the [skill methods](../SKILL.md). Check **Not in the record** before choosing defaults.

| Component | What it holds |
|---|---|
| [Presolve and probing](component-presolve-and-probing.md) | Cancel rows, budget propagation, merge cliques or screen substitutions |
| [Root LP and reoptimization](component-root-lp-and-reoptimization.md) | Reuse a basis after presolve, share preprocessing or isolate LP cost |
| [Cutting planes and selection](component-cutting-planes-and-selection.md) | Choose or filter cuts, separate flows, reuse MIR aggregates or limit RLT and cover work |
| [Branching](component-branching.md) | Budget strong branching or combine reliability and history scores |
| [Conflict analysis and restarts](component-conflict-analysis-and-restarts.md) | Keep conflicts valid across leaves or decide which state to discard |
| [Primal heuristics](component-primal-heuristics.md) | Find a first feasible solution or supply a guide before the root LP |
| [Node selection and search control](component-node-selection-and-search-control.md) | Interleave best estimate and best bound |
| [Symmetry](component-symmetry.md) | Verify and use symmetry generators |
| [Parallel search and determinism](component-parallel-search-and-determinism.md) | Order publications by logical work or feed idle workers during ramp-up |
| [Numerics and special constraints](component-numerics-and-special-constraints.md) | Recheck near-integral solutions or add a constraint handler |

## 1. Presolve and probing
Moved verbatim to [Presolve and probing](component-presolve-and-probing.md#presolve-and-probing); open it before using its steps, quotations or numbers.

## 2. Root LP and reoptimization
Moved verbatim to [Root LP and reoptimization](component-root-lp-and-reoptimization.md#root-lp-and-reoptimization); open it before using its steps, quotations or numbers.

## 3. Cutting planes and selection
Moved verbatim to [Cutting planes and selection](component-cutting-planes-and-selection.md#cutting-planes-and-selection); open it before using its steps, quotations or numbers.

## 4. Branching
Moved verbatim to [Branching](component-branching.md#branching); open it before using its steps, quotations or numbers.

## 5. Conflict analysis and restarts
Moved verbatim to [Conflict analysis and restarts](component-conflict-analysis-and-restarts.md#conflict-analysis-and-restarts); open it before using its steps, quotations or numbers.

## 6. Primal heuristics
Moved verbatim to [Primal heuristics](component-primal-heuristics.md#primal-heuristics); open it before using its steps, quotations or numbers.

## 7. Node selection and search control
Moved verbatim to [Node selection and search control](component-node-selection-and-search-control.md#node-selection-and-search-control); open it before using its steps, quotations or numbers.

## 8. Symmetry
Moved verbatim to [Symmetry](component-symmetry.md#symmetry); open it before using its steps, quotations or numbers.

## 9. Parallel search and determinism
Moved verbatim to [Parallel search and determinism](component-parallel-search-and-determinism.md#parallel-search-and-determinism); open it before using its steps, quotations or numbers.

## 10. Numerics and special constraints
Moved verbatim to [Numerics and special constraints](component-numerics-and-special-constraints.md#numerics-and-special-constraints); open it before using its steps, quotations or numbers.

<a id="symptoms"></a>

## 11. Symptom → first move

First measurements are *inferred*.

| Symptom (in a developer's words) | Likely component | First measurement (*inferred*) | His documented move | Evidence |
|---|---|---|---|---|
| Presolve finds dependencies but the solve slows down | Row reduction | Tree size with the test enabled | Compare detection on/off | *Co-signed* [D030 pp. 12–13] |
| Bounds keep moving by tiny amounts | Propagation | Change per row visit | Limit rounds and require meaningful improvement | *Co-signed* [R021 p. 11] |
| One long packing row would require over a billion explicit edges | Clique merging | Implied edges per row | Traverse long-row memberships | *Team* [H001 pp. 49–54] |
| Supplying a basis bypasses useful presolve | LP start | Start type and presolve path | Transform vectors and rebuild the basis | *Team, caption* [T006 17:24–21:08] |
| Concurrent LP workers repeat the same reductions | Root LP | Preprocessing time by worker | Share transformations before racing | *Team, caption* [T007 7:07–11:08] |
| RLT spends most of the solve separating | RLT | Separation share with marking off | Mark eligible row–factor combinations | *Co-signed* [D023 pp. 10–11, 17–18] |
| Probes repeat on symmetric candidates | Branching | Previously tested representatives | Skip duplicates and propagate before pivots | *Team, caption* [T007 12:51–15:28] |
| Conflict learning halves nodes but takes longer | Conflict analysis | Basic, switching and analysis time | Identify the continued LP solves | *Stated* [R004 pp. 16–18] |
| RINS has no incumbent to start from | Primal heuristics | Fractionality across root iterates | Use an infeasible integer target | *Team* [H003 pp. 19–24] |
| Workers take too long to stop racing | Parallel search | Delay to next message poll | Poll within node processing | *Co-signed* [D017 TR pp. 9, 11] |
| A binary is nearly zero yet flow is positive | Integrality | Linear-row feasibility after rounding | Reject and branch again | *Team, caption* [T005 3:25–9:11] |
| Barrier times out on a smaller input | Factorization | Factor nonzeros and completed iterations | Inspect factor growth after presolve | *Team* [H001 pp. 5–8] |
| A node LP gives an unstable result | Numerical fallback | Status after retry | Retry other LP settings, then discard an unreliable bound and process the node without it | *Stated* [R003 p. 20] |
| Finding an irreducible infeasible subsystem takes too long | IIS computation | Estimated constraint removability | Use the size estimate to choose among three necessity tests | *Team, caption* [T009 13:33–15:28] |

*Team, caption.* The IIS estimate began as a 9.1 log field and used maximum likelihood in 10.0. Gurobi 13’s 67.8% improvement over 12 includes general MILP gains. The captions omit the test population, three primitive definitions and switching thresholds. [T009 13:33–15:28]

## 12. How the performance work is organised

- *Team, caption.* Gurobi 13, 10,000 internal models, 10,000 s cap. Against the complete solver, cuts off cost nearly 5× in geometric mean time, presolve off ~4×, random branching ~3×, all restarts off >2×. Conflicts off cost about 10%. Brackets, shift and timeout treatment unspecified. [T001 43:47–44:58]
- *Inferred.* Use removal costs to locate dependencies. Estimate a proposed improvement with its own switch against the complete solver, since cut families can depend on one another. [T001 43:47–44:58] [T001 52:31–54:08]
- *Stated, caption.* Read geometric mean time on common solves, exclusive solves per side and bounds or gaps on double timeouts. The historical version comparison charged PAR10 for timeouts. [T001 45:01–45:32] [T001 54:31–57:03]
- *Team, caption.* Gurobi’s 13 beta selected about 4,600 internal models unsolved in 100 s on its default seed. The 12-versus-13 primal-quality comparison ran for 60 s on five seeds. [T009 11:49–13:33]
- *Team, caption.* The 2020 panel described roughly 3,900 MIPs, five seeds, and a 2% gain on one seed turning into a 1% loss on another. [T003 18:23–20:58] Sample five to ten different sizes from a heavily repeated customer family. [T001 57:31–58:53]

## 13. What did not work

- *Stated, caption.* Pseudocost carryover failed across restarts in SCIP, CPLEX and Gurobi, reportedly by suppressing fresh strong-branching deductions. [T001 48:31–49:27]
- *Co-signed.* Adding CPLEX flow-cover and knapsack-cover separators to MCF aggregates failed to improve performance. [D011 p. 28]
- *Co-signed.* Fractional Euclidean GCDs caused numerical trouble and slowed presolve. The report scales by the smallest coefficient or multiplies by 600. [R021 p. 15]

## 14. Limits of this playbook

**Not in the record** refers only to these [cards](research/09-evidence-ledger.md#card-key). Thesis coverage is partial. [D004 pp. 75–96] Patents document claims and embodiments without shipment or benchmark evidence. [D031 pp. 10–16] [D032 pp. 7–13] Workshop figures come from slides. [H003 pp. 24–26] The 9.1 webinar card covers automatic captions with audio and slides unread. [T005 47:27–49:11] Closed code and unpublished data were outside scope.
