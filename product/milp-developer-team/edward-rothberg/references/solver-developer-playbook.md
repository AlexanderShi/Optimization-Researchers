# Edward Rothberg · Solver developer playbook

> 2026-12-05 · after the deep-reading tier · for developers building or speeding up MIP and LP solvers. Initial scope was 37 cards (26 papers, reports and preprints, four patent documents, two slide decks and five talks). The 2026-12-12 update adds a first-person retrospective [X001 pp. 2–3]. `[D047 p. 49]` is card D047, file page 49; `TR` and `preprint` name the version read; talks go by recording time, slides H001 by slide; ids without pages are abstract- or metadata-level cards; the [card key](research/09-evidence-ledger.md#card-key) resolves every id.
>
> Voices: *stated* (his own text or talk), *co-signed* (a joint paper, roles unnamed), *team* (closed Gurobi or CPLEX code as a talk or deck describes it; Gurobi's own numbers, mostly on internal sets), *patent* (a claim, not shipped behaviour), *caption* (automatic captions, unchecked), *inferred* (this playbook's reading). [SKILL.md](../SKILL.md) methods decide whether a change ships; this playbook says what was built and what it did.

## How to use this playbook

- Find a component (sections 1–9, solve order) or a [symptom](#symptoms).
- Read **Build it**, then gains, costs and pitfalls; **Test it** names the [SKILL.md](../SKILL.md) method to run first (*inferred*).
- Read **Not in the record** first: the code is closed; a 2000 CPLEX or 2016 Gurobi setting is no current default.

| Component | What it holds |
|---|---|
| [Presolve](component-presolve.md) | Parallel rows and columns, cancellation, bound and coefficient strengthening, dominated columns, probing, clique lifting and component MIPs. The presolve study and its knock-out tests. Additional reductions include modular-inverse substitution, dual fixing, implied integers, complementary slackness, SOS, semi-continuous and semi-integer bounds, and penalty-variable fixing. |
| [LP engines and the root LP](component-lp-engines.md) | Concurrent LP, very sparse FTRAN/BTRAN, sparse Cholesky, fill-reducing ordering, crossover and starting bases, concurrent crossover from PDHG iterates, and PDHG as a warm start for interior point. PDHG as an LP engine. |
| [The root cut loop](component-root-cuts.md) | Cover, implied-bound, Gomory and clique cuts, plus root passes, reoptimization and when to stop cuts and heuristics. |
| [Conflicts](component-conflicts.md) | Farkas proofs from infeasible node LPs, QuickXplain conflict refinement, and escalation from presolve to an LP IIS to branch-and-cut. |
| [Primal heuristics](component-primal-heuristics.md) | RINS, solution polishing, and a PDHG-based MIP heuristic that swaps the root LP engine under the solver's existing heuristics. Guided dives. |
| [Search control](component-search-control.md) | Node presolve trial windows, root heuristic races and probing gates. The CPLEX rebuild and cooperating defaults in Closing the Gap. Integral-objective stopping at the root, dynamic branching, heuristic and node LP choices, and root LP solves and child-node reoptimization. |
| [Symmetry](component-symmetry.md) | Root automorphism detection with Saucy, local symmetry and orbital fixing in the tree. |
| [Parallelism and determinism](component-parallelism.md) | Parallel tree search, spare-core root helpers, concurrent and distributed MIP, and the cost of determinism. |
| [Numerics and accuracy](component-numerics.md) | Residuals on the user's original model, undoing scaling and presolve, and setting each phase's tolerance by what consumes its output. |

## 1. Presolve
Moved verbatim to [Presolve](component-presolve.md#presolve); open it before using its steps, quotations or numbers.

## 2. LP engines and the root LP
Moved verbatim to [LP engines and the root LP](component-lp-engines.md#lp-engines); open it before using its steps, quotations or numbers.

## 3. The root cut loop
Moved verbatim to [The root cut loop](component-root-cuts.md#root-cuts); open it before using its steps, quotations or numbers.

## 4. Conflicts
Moved verbatim to [Conflicts](component-conflicts.md#conflicts); open it before using its steps, quotations or numbers.

## 5. Primal heuristics
Moved verbatim to [Primal heuristics](component-primal-heuristics.md#primal-heuristics); open it before using its steps, quotations or numbers.

## 6. Search control
Moved verbatim to [Search control](component-search-control.md#search-control); open it before using its steps, quotations or numbers.

## 7. Symmetry
Moved verbatim to [Symmetry](component-symmetry.md#symmetry); open it before using its steps, quotations or numbers.

## 8. Parallelism and determinism
Moved verbatim to [Parallelism and determinism](component-parallelism.md#parallelism); open it before using its steps, quotations or numbers.

## 9. Numerics and accuracy
Moved verbatim to [Numerics and accuracy](component-numerics.md#numerics); open it before using its steps, quotations or numbers.

<a id="symptoms"></a>

## 10. Symptom → first move

Voices as in the entries cited; † marks an *inferred* first measurement.

| Symptom | Likely component | First measurement | His documented move | Evidence |
|---|---|---|---|---|
| Barrier gains little from 16 cores | Crossover | Phase shares by core count | Crossover named the bottleneck (2020); PDHG crossover races; earlier crossover-cost work: basis selection (5.5) | [T004 22:05–24:26] [D051 pp. 2, 4–5] [D045 pp. 4, 24] |
| Factorization dominates barrier on few cores | Ordering | Flops and ordering time, presolved matrices | Vertex-separator dissection with AMF | [D032 preprint pp. 1, 3–7] [T004 22:05–24:26] |
| More threads barely help MIP | Tree search | Speedup against nodes and root share | Root helper and seeds | [H001 pp. 27–30, 37–38] [T004 32:16–33:26] |
| A seed change makes a model 20x faster | Variability | Reruns with several seeds† | Read as noise; seeds raced | [H001 pp. 29, 37–38] |
| Presolve is slow on a few models | A quadratic reduction | Touched non-zeros per reduction† | Per-instance work limits | [D046 pp. 7, 10] [D047 p. 49] |
| Removing redundant equations slowed the solve | Dependent rows | Node beside time ratio | Keep dependent equations | [D046 pp. 3–4, 12–13] |
| Solutions violate the user's model after postsolve | Scaling, presolve, an inexact engine | Violation after each transformation | Residual chain; component sub-MIPs without presolve; presolve pivot tolerance | [T007 34:05–35:57] [D047 pp. 25, 54] |
| A new LP engine beats its own baseline, but the default LP is far ahead | Baseline | Default LP against the same baseline | Test where the family is the user's best choice | [D051 pp. 6–8] |
| Crossover after PDHG does not finish | Upstream tolerance | Crossover time per tolerance | Ladder of concurrent crossovers | [T007 47:36–48:11] [D051 pp. 4–5] |
| A heuristic wins on a few models, loses on average | Optional heuristic | Incumbent against time per model | Judge by the frontier; count anecdotes both ways | [D055 pp. 2, 15] [D053 p. 12] |
| Propagation makes a long chain of tiny updates or proposes an extreme continuous bound | Presolve domain propagation | Log the change, proposed bound magnitude and passes per constraint† | *Co-signed.* In Gurobi 6.5 domain propagation, tighten a continuous variable’s bound only if the change is at least 10³·ε and the absolute new bound is below 10⁸, where ε is the feasibility tolerance. Run one round of domain propagation per constraint per presolve pass. | [D047 pp. 9, 11] |
| MMD ordering is slow on an LP | Sparse ordering | Inspect full adjacency-list traversals for high-degree vertices and time AMD on the same matrix† | *Co-signed.* Traced MMD's cost to repeated degree updates and fewer independent eliminations, with AMD taking 0.07× MMD's geometric-mean ordering time on 22 LP matrices on an SGI `R8000` Power Challenge | [D032 preprint pp. 4–7] |
| Search node counts can grow multiplicatively when disjoint copies of a MIP are combined | Disconnected components or symmetry | Check for disjoint blocks and compare separate and combined node counts†. Also check for variable permutations with corresponding row permutations that preserve the MIP formulation†. | *Co-signed.* Separate solves for disjoint copies, symmetric aggregation for non-overlapping generators, and orbital fixing in the tree | [D035 pp. 25–26] [D047 pp. 46–48, 62–63] |
| Interior point stalls after a PDHG warm start | Starting-point centring | Measure the first step length and compare solve time and completion with cold interior point† | *Stated.* Centred on the scaled model and, in the tests, multiplied the initial 10⁻⁶ variable floor by 10 as needed until interior point could take a step of at least 10⁻⁶. Compared with cold interior point (35 hybrid solves and 42 cold solves on 43 Mittelmann LPs on Grace Hopper). | [D053 pp. 4–5, 9, 12] |
| A large GPU factorization gain yields a much smaller speedup for the full barrier solve | LP phase shares and hardware saturation | Measure whole-solve phase shares and kernel throughput as CPU core count grows† | *Team, caption.* Profiled barrier phases on 16 AMD cores and compared Hopper, its Grace host and a 96-core AMD EPYC using 64 cores on five models chosen for difficult factorizations. On rwth timetable, GPU factorization was about 11× as fast as on the Grace CPU, and the full barrier solve was about 2.5–3× as fast. | [T007 5:16–7:45] [T007 17:07–22:55] [T007 23:25–25:23] [T007 45:02–45:31] [T004 50:35–51:41] |
| The first-order root cut loop stops early after adding violated cuts | PDHG stopping tolerance | After each cut round, compare the normalized primal 2-norm residual ‖rP‖₂/(1 + ‖b‖₂) with εrel† | *Stated.* Used the default εrel = 10⁻⁶ in the experiment with a modified version of Gurobi Optimizer 13. A looser tolerance such as εrel = 10⁻⁴ often left the aggregate violation within tolerance after new cuts were added, causing the loop to terminate early. | [D055 pp. 3, 5, 13] |
| RINS never reaches a known better point | [Neighborhood fixings](component-primal-heuristics.md#fixing-test) | Time the relaxation and test whether the mask excludes the point† | RINS fixes agreeing entries [D037 pp. 5–6]. He recalls persistent LP zeros on t1717 and limited broad payoff for polishing. | [X001 p. 3] |
| RINS raises mean proof time on easy random job-shop instances that every MIP variant solves to optimality | Sub-MIP overhead | Compare time to prove optimality with and without RINS on the easy subset† | *Co-signed.* In the modified CPLEX 8.1 job-shop test on a 1.5 GHz Pentium IV, RINS ran every 100 nodes with a 1,000-node sub-MIP limit and increased mean proof time from 4.83 s with default CPLEX to 8.26 s on the 13 looseness-1.5 instances proved optimal by all four MIP variants; at looseness 1.3 the ranking was reversed. | [D037 pp. 7–9] |
| Lifting during probing forces candidate evaluation to run serially | Probing and clique lifting | Trace candidate evaluations that read the slack definition changed by a previous lift† | *Co-signed.* In Gurobi 6.5, collect lifting opportunities in parallel as implied bounds and apply the lifts in a sequential pass after probing. | [D047 p. 52] |
| The initial crossover basis has κ > 10⁸ | Crossover basis selection | Estimate κ for the starting basis† | *Team.* Gurobi 5.5 used left-looking LU for initial crossover basis selection, with a reported 36-fold reduction in estimated κ on the ill-conditioned subset | [D045 pp. 24–25, 30–31] |
| Early crossover threads contend with the main PDHG solve | CPU core allocation for concurrent crossover | Count wins by starting violation and inspect slower runs for contention† | *Stated.* In the 43-model Mittelmann CPU test with pre-release Gurobi 13.0, used 12 PDHG threads and reserved 4 for crossover on a 16-core AMD EPYC 7313P, tracked winning starts, and attributed the losses to unproductive early crossover threads competing for resources with the winning main thread. | [D051 pp. 5–7] |

## 11. How the performance work is organised

- *Stated, caption.* A release is 20–30 ideas worth 1–2% each; the work follows the bottlenecks that larger models expose. [T002 26:17–27:50]
- *Co-signed.* Knock-out protocol: §1.1; a surprising small-set speedup, rerun, proved to be performance variability. [D047 p. 40]
- *Team, caption.* Achterberg in 2020: about 3,900 models, five seeds for a 0.5% effect. [T005 19:05–20:04]
- *Team, caption.* In 2020, the Gurobi panel described benchmarking on in-house machines checked for equivalence and running the same BIOS version across the fleet. [T005 21:55–23:21]
- *Team, caption.* An unnamed Gurobi developer reported in 2020 that a bug report on a tiny nonconvex MIQCP led a colleague to inspect its presolved model and find a missing presolve reduction. [T005 26:07–27:34] The developer estimated a 5% improvement on Gurobi's nonconvex MIQCP test set after implementing the reduction. [T005 26:07–27:34]
- *Team.* Gurobi 1.0 to 5.6: 20.9 times at 4 threads on about 6,000 internal models, each solvable by some version and over 100 s in one [H001 p. 35]; about 53 times by 2019 (*caption*). [T002 23:51–24:49]
- *Team.* On that four-thread internal MIP test, Gurobi's 2013 slides reported geometric-mean speedups of 2.4× from 1.0 to 2.0, 2.2× from 2.0 to 3.0, 1.3× from 3.0 to 4.0, 2.0× from 4.0 to 5.0, 1.3× from 5.0 to 5.5, and 1.3× from 5.5 to 5.6. [H001 p. 35]
- *Stated, caption.* Before an engine swap: per model, factorization flops × about 100 barrier iterations against non-zeros of A × about 10,000 PDHG iterations, 2,576 LPs, a break-even line [T007 7:45–11:23]; kernel saturation curves [T007 17:07–22:55]; rivals on the fastest CPUs too. [T007 12:35–14:02] *Stated.* He built a declared, very biased set so that not using PDHG could not reliably win. [D051 p. 8]
- *Stated, caption.* Rothberg traced the solvable-only scope of Gurobi's 2025 LP test-set plot to users generally formulating models they can solve and Gurobi generally retaining models it can solve. [T007 11:40–12:22]
- *Stated.* In §3.4 of his 2026 LP study, Rothberg reported that Gurobi rarely receives large families of related instances. [D054 p. 9] Different modellers' formulations of the same application can also have very different performance characteristics. [D054 p. 9]
- *Stated.* In the 2026 LP study, Rothberg generated 100 instances per application family by linearly interpolating the generator's inputs between the two endpoints. [D054 p. 7] For the small endpoint, he looked for instances that could be solved within about 100 s. The large endpoint was the largest instance found that two LP algorithms could solve within 10,000 s. [D054 p. 7]
- *Stated.* Rothberg's 2026 LP phase account describes presolve as usually quick, with substantial sequential work that can matter alongside a highly parallel LP engine. [D054 p. 3] Simplex solves a slightly changed, extremely sparse linear system at each pivot, and each pivot depends on its predecessor. [D054 p. 3] Barrier does one fill-reducing ordering for the fixed sparsity pattern, then uses sparse Cholesky factorization and two triangular solves for the normal equations at each iteration. [D054 pp. 3–4] Ordering has limited parallelism, and sparse Cholesky makes effective use of multiple cores. [D054 p. 4]
- *Stated.* The 2026 study used Gurobi 13.0 and ran most tests on 8-core AMD EPYC 4364P systems with 128 GB RAM. [D054 p. 11] Across the six generated LP families, presolve time grew nearly linearly with the number of constraint-matrix nonzeros. [D054 pp. 13–14] The predicted growth rate for crossover was often higher than for the interior-point iteration phase. [D054 pp. 13–14]
- *Stated.* Across the six application-inspired LP test sets, Rothberg generally predicted the slowest runtime growth for PDHG, followed by interior point, then simplex and crossover. [D054 pp. 18–19] The accuracy order from lowest to highest was PDHG, interior point, then the basic solutions from simplex and crossover. [D054 p. 18]

## 12. What did not work

- *Co-signed.* Multi-row redundancy checks and the rank-revealing LU stayed off for MIP [D046 p. 12]; global probing at nodes was neutral with more time-outs (36 against 14) in a test that kept root probing. [D047 p. 65]
- *Co-signed.* The 2016 Gurobi 6.5 presolve study tested master-MIP reductions on public and commercial instances, with a 3,600 s limit per run on a 4-core Intel i7-3770K at 3.5 GHz with 32 GB RAM. [D047 pp. 4–5] Disabling Chvátal–Gomory strengthening returned a shifted geometric-mean time ratio of 1.00 over the 3,176 models in Table 6. [D047 pp. 6, 14] The reduction remained enabled by default in that version. [D047 pp. 4, 14]
- *Co-signed.* In the same Gurobi 6.5 study, disabling simple probing on single equations returned a shifted geometric-mean time ratio of 1.00 over the 3,180 models in Table 8. [D047 pp. 4–6, 18] The authors reported that the reduction fired on about 20% of models and pointed to overlap with later probing as a partial explanation for the neutral result. [D047 p. 18]
- *Co-signed.* In that Gurobi 6.5 study, enabling clique subsumption and enabling inequality subsumption each returned an all-model shifted geometric-mean time ratio of 1.00, on 3,178 and 3,179 models respectively. [D047 pp. 4–6, 29] In the ≥1,000 s bracket for inequality subsumption, the time ratio rose to 1.07 on 187 models. [D047 p. 29]
- *Stated.* Interior point as a PDHG start showed no consistent advantage; PDHG showed no broad-set advantage "even with very loose convergence tolerances" [D053 p. 12]; the PDHG MIP heuristic had no aggregate advantage. [D055 p. 15]
- *Stated, caption.* Others' parallel simplex codes gained little or nothing. [T004 15:49–16:03] *Team, caption.* Concurrent MIP disappointed. [T004 39:54]
- *Team.* The 2014 Gurobi crossover slides followed the left-looking LU result for crossover with a fill comparison on simplex bases, pairing Gurobi's right-looking Markowitz method with UMFPACK's multifrontal method using COLAMD preordering. [D045 p. 30] UMFPACK produced under 5% fewer nonzeros in the factors overall. [D045 p. 30]
- *Co-signed.* In the 1990 SGI 4D/380 Cholesky study, none of the fixed piece sizes tested improved parallel runtime over splitting supernodes by height in the elimination tree. [D003 TR pp. 5, 10–11] Splitting by the amount of factorization work below a supernode in the tree also gave no improvement. [D003 TR p. 11]
- *Stated.* In Rothberg's 1992 sparse Cholesky thesis, initial experiments with panel-task stealing on DASH found that added interprocessor communication outweighed the load-balance benefit. [D009 p. 111]
- *Co-signed.* The 1999 out-of-core sparse Cholesky abstract reports excessive disk I/O in straightforward implementations of all three panel-based candidates on large problems arising in interior-point LP solves. [D033]
- *Stated, caption.* Rothberg argued in 2020 that different LP bases and bound changes give branch-and-bound nodes different work, making it hard to have many GPU lanes execute the same instruction. [T004 50:35–51:41] Later in the webinar, he identified barrier factorization as a GPU candidate and referred back to the CPU phase profile. [T004 51:27–51:41] *Team, caption*: in that profile, crossover had the largest share of barrier runtime on 16 cores. [T004 22:05–24:26]

## 13. Limits of this playbook

- **Not in the record** means not on the cards behind the [card key](research/09-evidence-ledger.md#card-key); no entry gives a current Gurobi or CPLEX default.
- T002–T007 are unchecked automatic captions; T001 has uploaded human subtitles (card key).
- Patents are claims [D058 pp. 12–14] [D059 pp. 17–18]; the power-grid patents and paper, customer-side tools, are left out. [D049] [D050 pp. 14–16] [D057 pp. 27–36]
- Read by abstract or metadata only: the RINS and polishing journal papers, the CPLEX progress reports (one by metadata), the parallel barrier and out-of-core papers. [D040] [D042] [D039] [D041] [D026] [D033]
- No design method of his own for branching, cut selection, conflict analysis or symmetry; block factorization methods and his distributed-memory factorization work (1994–96) are not covered. [D014] [D027]
- Five sealed validation items are left out, none of their points appearing, even where another work states it.
