# Edward Rothberg · Solver developer playbook

> 2026-12-05 · after the deep-reading tier · for developers building or speeding up MIP and LP solvers. It cites 37 cards: 26 papers, reports and preprints (9 by abstract or metadata only), four patent documents, two slide decks and five talks. `[D047 p. 49]` is card D047, file page 49; `TR` and `preprint` name the version read; talks go by recording time, slides H001 by slide; ids without pages are abstract- or metadata-level cards; the [card key](research/09-evidence-ledger.md#card-key) resolves every id.
>
> Voices: *stated* (his own text or talk), *co-signed* (a joint paper, roles unnamed), *team* (closed Gurobi or CPLEX code as a talk or deck describes it; Gurobi's own numbers, mostly on internal sets), *patent* (a claim, not shipped behaviour), *caption* (automatic captions, unchecked), *inferred* (this playbook's reading). [SKILL.md](../SKILL.md) methods decide whether a change ships; this playbook says what was built and what it did.

## How to use this playbook

- Find a component (sections 1–9, solve order) or a [symptom](#symptoms).
- Read **Build it**, then gains, costs and pitfalls; **Test it** names the [SKILL.md](../SKILL.md) method to run first (*inferred*).
- Read **Not in the record** first: the code is closed; a 2000 CPLEX or 2016 Gurobi setting is no current default.

| Component | What it holds |
|---|---|
| [Presolve](component-presolve.md) | Parallel rows and columns, cancellation, bound and coefficient strengthening, dominated columns, probing, clique lifting and component MIPs. The presolve study and its knock-out tests. |
| [LP engines and the root LP](component-lp-engines.md) | Concurrent LP, very sparse FTRAN/BTRAN, sparse Cholesky, fill-reducing ordering, crossover and starting bases, concurrent crossover from PDHG iterates, and PDHG as a warm start for interior point. |
| [The root cut loop](component-root-cuts.md) | Cover, implied-bound, Gomory and clique cuts, plus root passes, reoptimization and when to stop cuts and heuristics. |
| [Conflicts](component-conflicts.md) | Farkas proofs from infeasible node LPs, QuickXplain conflict refinement, and escalation from presolve to an LP IIS to branch-and-cut. |
| [Primal heuristics](component-primal-heuristics.md) | RINS, solution polishing, and a PDHG-based MIP heuristic that swaps the root LP engine under the solver's existing heuristics. |
| [Search control](component-search-control.md) | Node presolve trial windows, root heuristic races and probing gates. The CPLEX rebuild and cooperating defaults in Closing the Gap. |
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

## 11. How the performance work is organised

- *Stated, caption.* A release is 20–30 ideas worth 1–2% each; the work follows the bottlenecks that larger models expose. [T002 26:17–27:50]
- *Co-signed.* Knock-out protocol: §1.1; a surprising small-set speedup, rerun, proved to be performance variability. [D047 p. 40]
- *Team, caption.* Achterberg in 2020: about 3,900 models, five seeds for a 0.5% effect. [T005 19:05–20:04]
- *Team.* Gurobi 1.0 to 5.6: 20.9 times at 4 threads on about 6,000 internal models, each solvable by some version and over 100 s in one [H001 p. 35]; about 53 times by 2019 (*caption*). [T002 23:51–24:49]
- *Stated, caption.* Before an engine swap: per model, factorization flops × about 100 barrier iterations against non-zeros of A × about 10,000 PDHG iterations, 2,576 LPs, a break-even line [T007 7:45–11:23]; kernel saturation curves [T007 17:07–22:55]; rivals on the fastest CPUs too. [T007 12:35–14:02] *Stated.* He built a declared, very biased set so that not using PDHG could not reliably win. [D051 p. 8]

## 12. What did not work

- *Co-signed.* Multi-row redundancy checks and the rank-revealing LU stayed off for MIP [D046 p. 12]; global probing at nodes was neutral with more time-outs (36 against 14) in a test that kept root probing. [D047 p. 65]
- *Stated.* Interior point as a PDHG start showed no consistent advantage; PDHG showed no broad-set advantage "even with very loose convergence tolerances" [D053 p. 12]; the PDHG MIP heuristic had no aggregate advantage. [D055 p. 15]
- *Stated, caption.* Others' parallel simplex codes gained little or nothing. [T004 15:49–16:03] *Team, caption.* Concurrent MIP disappointed. [T004 39:54]

## 13. Limits of this playbook

- **Not in the record** means not on the cards behind the [card key](research/09-evidence-ledger.md#card-key); no entry gives a current Gurobi or CPLEX default.
- T002–T007 are unchecked automatic captions; T001 has uploaded human subtitles (card key).
- Patents are claims [D058 pp. 12–14] [D059 pp. 17–18]; the power-grid patents and paper, customer-side tools, are left out. [D049] [D050 pp. 14–16] [D057 pp. 27–36]
- Read by abstract or metadata only: the RINS and polishing journal papers, the CPLEX progress reports (one by metadata), the parallel barrier and out-of-core papers. [D040] [D042] [D039] [D041] [D026] [D033]
- No design method of his own for branching, cut selection, conflict analysis or symmetry; block factorization methods and his distributed-memory factorization work (1994–96) are not covered. [D014] [D027]
- Five sealed validation items are left out, none of their points appearing, even where another work states it.
