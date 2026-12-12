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
| [Presolve and probing](component-presolve-and-probing.md) | 1. Presolve and probing; 1.1 Find row pairs for cancellation; 1.2 Budget propagation and probing; 1.3 Merge packing cliques; 1.4 Screen substitutions and target bound-tightening LPs |
| [Root LP and reoptimization](component-root-lp-and-reoptimization.md) | 2. Root LP and reoptimization; 2.1 Transport a simplex start through presolve; 2.2 Share preprocessing before racing LP kernels; 2.3 Locate the expensive LP operation |
| [Cutting planes and selection](component-cutting-planes-and-selection.md) | 3. Cutting planes and selection; 3.1 Select and retain LP cuts; 3.2 Filter cuts against two optima; 3.3 Gate flow separation on network fit; 3.4 Reuse MIR aggregates for mixing-path separation; 3.5 Screen RLT row–factor combinations; 3.6 Bound work on binary knapsacks and cover lifting; The Mcf-separator (Math. Program. Comput. 2(2):125–165, 2010, DOI 10.1007/s12532-010-0015-3), with Christian Raack; Efficient separation of RLT cuts for implicit and explicit bilinear terms (Math. Program. 210:47–74, 2025, DOI 10.1007/s10107-024-02104-0), with Bestuzheva and Gleixner *(new)* |
| [Branching](component-branching.md) | 4. Branching; 4.1 Budget reliability and hybrid branching; Branching rules revisited (Oper. Res. Lett. 33(1):42–54, 2005, DOI 10.1016/j.orl.2004.04.002), with Branching on History Information (ZIB-Report 02-32, 2002) |
| [Conflict analysis and restarts](component-conflict-analysis-and-restarts.md) | 5. Conflict analysis and restarts; 5.1 Preserve conflict validity across leaves; 5.2 Match the restart trigger to the state it discards; Conflict analysis in mixed integer programming (Discrete Optim. 4(1):4–20, 2007, DOI 10.1016/j.disopt.2006.10.006) |
| [Primal heuristics](component-primal-heuristics.md) | 6. Primal heuristics; 6.1 Search before the root LP; 6.2 Supply a guide before first feasibility; 6.3 Choose a first-feasible baseline |
| [Node selection and search control](component-node-selection-and-search-control.md) | 7. Node selection and search control; 7.1 Interleave best estimate with best bound |
| [Symmetry](component-symmetry.md) | 8. Symmetry; 8.1 Verify and consume symmetry generators |
| [Parallel search and determinism](component-parallel-search-and-determinism.md) | 9. Parallel search and determinism; 9.1 Order publication by logical work; 9.2 Feed idle workers during ramp-up |
| [Numerics and special constraints](component-numerics-and-special-constraints.md) | 10. Numerics and special constraints; 10.1 Recheck near-integral incumbents; 10.2 Add a constraint handler |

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
