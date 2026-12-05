# Edward Rothberg: prior snapshot, written before research

- Researcher: Edward (Ed) Rothberg, DBLP pid 82/5663
- prior snapshot, written before research
- Date: 2026-12-04
- blind: yes

Unaided belief: no search, no files read; unverified, not citable.

## 1. Five characteristic methods and practices

1. **Fit the algorithm to the machine.** Sparse Cholesky recast in supernodal and 2-D block form to exploit caches and parallel machines; judged by measured speed on real hardware and standard matrix collections.
2. **Heuristics judged empirically.** Fill-reducing orderings (nested-dissection/minimum-degree hybrids, approximate local-fill scores) compared by fill, operation count and ordering time over many matrices, not by worst-case theory.
3. **The MIP solver as its own subroutine.** Primal heuristics as sub-MIP neighbourhood search (RINS: fix variables where incumbent and LP solution agree; guided dives; evolutionary polishing that mutates and recombines solutions via restricted sub-MIPs), judged by solution quality over time on hard models.
4. **Benchmark-driven solver engineering.** Problems drawn from real, mostly customer, models the solver handles badly; progress measured as version-over-version speedups on large internal libraries, one component switched off at a time; robust defaults over per-model tuning.
5. **Writing for the field and for users.** Few papers, mostly computational; co-written reports on how far MIP solvers have come; many practitioner talks on modelling and release performance.

## 2. Facts I am most sure of

1. Co-founded Gurobi (2008) with Robert Bixby and Zonghao Gu after years on the CPLEX team; has led the company and is its most visible technical voice.
2. Before MIP: parallel, memory-hierarchy-aware sparse factorization and orderings (Stanford computer-science PhD; work with Anoop Gupta, Bruce Hendrickson, Stanley Eisenstat).
3. Co-author of RINS with Emilie Danna and Claude Le Pape; sole author of the evolutionary solution-polishing method that became a CPLEX feature.

## 3. Unsure, or possibly confused with others

1. Which components were his: I believe he wrote Gurobi's barrier code and worked on CPLEX's (there I may be mixing him up with Irv Lustig); how MIP work split with Gu, Bixby and later Achterberg I do not know.
2. His current title (CEO, chief scientist, or each in turn) and his path from Stanford to CPLEX (possibly Intel's supercomputing division, then Silicon Graphics).
3. Whether the benchmarking conventions of recent Gurobi papers (difficulty brackets, several seeds, per-reduction presolve ablations) are his or Achterberg's; whether he has supervised students.

## 4. The common picture

The Gurobi co-founder and long-time leader who came to MIP from parallel sparse linear algebra, known for RINS and solution polishing and as the public face of commercial MIP performance.
