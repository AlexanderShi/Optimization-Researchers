# Haihao Lu — sealed validation items

2026-11-30

Sealed until the validation is done: this is test material, not evidence. It must not appear in the Phase 2 record, in SKILL.md or among the Phase 4 exam's questions. To unseal an item after a validation, move it under a heading '## Unsealed (<date>)' at the end of this file.

## H1

**Source** David Applegate, Oliver Hinder, Haihao Lu and Miles Lubin, *Faster First-Order Primal-Dual Methods for Linear Programming using Restarts and Sharpness*, §7. The experiment appears on p. 27 of the May 2021 preprint and p. 29 of the June 2022 revision cited in the notes. [arXiv:2105.12715v1, p. 27](https://arxiv.org/pdf/2105.12715v1#page=27) · [v4, p. 29](https://arxiv.org/pdf/2105.12715v4#page=29)

**Question** In 2021 you and your coauthors wanted to test whether restarts sped up primal–dual hybrid gradient (PDHG) on linear programs. The relative sizes of the primal and dual steps could change the outcome even with the restart schedule fixed. Which problems do you choose? Do you use a common weight, tune it for each schedule, or choose it another way, and why?

**What they actually said or did**

- [Practice and stated rationale] The four authors selected four quadratic-assignment relaxations from Mittelmann’s collection. They tested the predicted acceleration on problems known to challenge traditional solvers and to be “amenable to first-order methods” (v1, p. 27).
- [Practice] On each LP they first ran unrestarted PDHG for “5000 iterations” at each candidate primal weight. The candidates were powers of four with exponents from −5 through 5 (v1, p. 27).
- [Practice] They selected the weight that yielded the smallest Karush–Kuhn–Tucker (KKT) error in that trial. They used that instance’s weight “across all restart schemes” in the comparison of no restarts, fixed intervals and adaptive restarts (v1, p. 27).

**Why this one** The choice of test cases limits the performance claim. Fixing the weight after a pilot run makes it possible to vary the restart schedule while holding the balance of the steps constant.

**Where it appears in the notes** [01-publications.md](01-publications.md), signature work 3, bullet 2, final two sentences (line 44). The final clause of *Differences from the prior*, bullet 3, repeats the instance-specific weight search (line 91).

## H2

**Source** Haihao Lu, *First-Order Methods for Linear Programming*, SIAG on Optimization Views and News 31(1), December 2023, §4.2, printed pp. 8–9 and Table 3 on p. 10. Lu explains an experiment he credits to the earlier seven-author PDLP team. [December 2023 article, p. 8](https://siagoptimization.github.io/assets/views/ViewsAndNews-31-1.pdf#page=8) · [arXiv:2403.14535](https://arxiv.org/abs/2403.14535) · [team’s original formulation, arXiv:2106.04756v2, Appendix D, p. 22](https://arxiv.org/pdf/2106.04756v2#page=22)

**Question** In your 2023 article you consider using PageRank to compare LP solvers. Specialized algorithms can already rank pages, and the usual damping term lets any page jump to any other page even when the link graph is sparse. Would you use this experiment? How would you formulate it, and what could its timings establish?

**What they actually said or did**

- [Stated] Lu valued PageRank as a source of “reasonable LPs of different sizes” (p. 9). He credited the earlier team with varying graph size while keeping the preferential-attachment generator’s degree parameter at three (p. 8). He acknowledged that another method could be preferable for computing the rankings themselves (p. 9).
- [Stated] He posed a feasibility problem for a nonnegative stationary vector. To exclude the zero vector, he replaced the infinity-norm lower bound with a unit-sum equality, “a single linear constraint” (p. 8).
- [Stated] Applying damping directly would create “a completely dense matrix” (p. 9). With the vector summing to one, the all-ones matrix times that vector is the all-ones vector. Each row can therefore use the sparse link-matrix product and add the scalar `(1 − λ)/n`, where λ is the damping factor and n the number of pages (p. 9).
- [Stated] On this family, Lu read the PDLP and matrix-free SCS times as roughly linear in instance size. He attributed the steeper growth for simplex and barrier to the density of their factors (p. 9 and Table 3, p. 10).

**Why this one** A recommendation to use a PageRank eigensolver leaves the experimental question open. Lu’s normalization choice explains how the model can test LP scaling while preserving the graph’s sparsity.

**Where it appears in the notes** [02-methodology.md](02-methodology.md), §2 *Problem choice*, bullet 2, final two sentences on PageRank (line 19). The sparse reformulation is in the cited §4.2.

## H3

**Source** Haihao Lu and Wanyu Zhang, *Enhanced PDHG for Linear Programming with Online Preconditioning*, June 2025, §§3.2, 4.1 and 4.3, pp. 4–7, especially Remark 1 and Tables 1–2. [arXiv:2506.17650v1, p. 5](https://arxiv.org/pdf/2506.17650v1#page=5) · [tables, p. 7](https://arxiv.org/pdf/2506.17650v1#page=7)

**Question** In 2025 you and Wanyu Zhang were testing a learned diagonal preconditioner inside the GPU solver cuPDLP.jl. Updating it can save iterations while adding work to each step. How do you design a comparison to decide when the update pays, and what conclusion about solve time do the results support?

**What they actually said or did**

- [Practice] They compared the existing solver with “four variants” (p. 6). They crossed raw or normalized feedback with updating the preconditioners every iteration or every twentieth iteration (pp. 5–6).
- [Stated] A preconditioner update costs “two vector-vector products” (p. 5). Normalization adds two norm computations. Spacing out the updates was their way of reducing that overhead.
- [Practice] For the GPU comparison they chose the learning rate separately for each LP from 10⁻⁵, 10⁻⁶ and 10⁻⁷, “based on iteration counts” (p. 7). They calculated iteration and time means over the instances all compared methods solved (p. 5).
- [Stated and practice] They described normalization overhead as “leading to increased solving time” (p. 7). With updates every step, normalization lowered the shifted mean iteration count on both collections. The geometric mean solve time rose from 4.86 to 6.47 seconds on Netlib and fell from 4.82 to 4.30 seconds on MIPLIB (Tables 1–2, p. 7).

**Why this one** The crossed settings let a grader check what changed within each comparison. The two timing rows test whether a reader qualifies the authors’ explanation when the direction reverses.

**Where it appears in the notes** [01-publications.md](01-publications.md), *Other decisions that change how to read the papers*, item *Turn a survey question into a test*, the two sentences on Lu and Zhang’s June 21 study (line 66). The note cites S22 at abstract level. The four-way comparison and the timing reversal come from its full text.

## H4

**Source** David Applegate, Mateo Díaz, Oliver Hinder, Haihao Lu, Miles Lubin, Brendan O’Donoghue and Warren Schudy, *PDLP: A Practical First-Order Method for Large-Scale Linear Programming*, March 2026 revision, Appendix F.1.1, p. 31. Hinder’s earlier issue records his own investigation of one instance on October 14, 2025, under *The suspected cause*. [arXiv:2501.07018v2, p. 31](https://arxiv.org/pdf/2501.07018v2#page=31) · [Google OR-Tools issue 4874](https://github.com/google/or-tools/issues/4874)

**Question** In 2026 you and the PDLP team were writing up two feasible LPs, `pds-100` and `a2864`, that PDLP had declared infeasible. You could tighten a termination tolerance or investigate the certificate calculation. What do you try on each instance, and what can you say about the cause?

**What they actually said or did**

- [Joint practice] The false statuses appeared “both with and without polishing” (p. 31). Tightening the infeasibility termination tolerance to 10⁻¹⁰ let both runs solve `pds-100`. Tightening it on `a2864` still left a false declaration.
- [Observed by Hinder] On scaled `a2864`, Hinder reported a dual objective of about 1.68 × 10⁻¹⁵ and questioned that “slightly positive dual objective”. He struck out his earlier diagnosis involving the objective gradient (issue 4874, October 14, 2025, *The suspected cause*).
- [Joint practice] For `a2864` the paper reports a manual change to the sign test on the certificate objective. Requiring a value above 10⁻¹⁴ in place of strict positivity let the solver finish with either polishing setting (p. 31).
- [Joint statement] The authors called it “likely a small numerical error” (p. 31). They left open whether it arose in evaluating the infeasibility criteria or in rescaling the problem.

**Why this one** The pair tests whether a proposed diagnosis explains the different outcomes of the same tolerance change. The issue also identifies who investigated the tiny positive value and which explanation he reconsidered.

**Where it appears in the notes**

- [01-publications.md](01-publications.md), *Contradictions*, bullet 2 (line 77).
- [02-methodology.md](02-methodology.md), §5 *Judging results*, final two sentences of the feasibility-polishing bullet (line 46).
- [03-process-evidence.md](03-process-evidence.md), §5, item *Diagnose two false infeasibility reports separately* (line 40), the brief mention in *Gaps*, bullet 1 (line 61), and the last *Differences from the prior* bullet (line 74).
- [05-peer-critique.md](05-peer-critique.md), *Judging and reporting failures*, bullet 1 (line 30), the references back to incorrect statuses and issue 4874 in *Gaps* (lines 46–47), and the feasible-LP clause in the last *Differences from the prior* bullet (line 54).
- [06-trajectory.md](06-trajectory.md), *Benchmarks, failures and abandoned choices*, item *A withdrawn diagnosis* (line 36), the last sentence of the March–May row under *Latest activity* (line 44), and the case mention in *Gaps*, bullet 2 (line 60).

## H5

**Source** Haihao Lu and Bo Tang, *H-PDLP: GPU-Accelerated Linear Programming via Generalized PDHG and Homogeneous Self-Dual Embedding*, October 2026, §6.1, p. 20, especially the paragraph on unbounded instances. [arXiv:2610.17695v1, p. 20](https://arxiv.org/pdf/2610.17695v1#page=20)

**Question** In 2026 you and Bo Tang wanted unbounded LPs for a solver benchmark. Starting from a feasible, bounded MIPLIB root relaxation, many rows and variable bounds could be relaxed. How do you choose what to change, when is the construction finished, and how do you decide which examples to release?

**What they actually said or did**

- [Joint practice and rationale] They removed one row or finite variable bound at a time, solving again after each removal until the objective was unbounded. Feasibility was preserved because each candidate was “a relaxation of the original feasible LP” (p. 20).
- [Joint practice] Eligible rows had “nonzero optimal dual multipliers” (p. 20). Eligible bounds were active with nonzero reduced cost. They sampled in proportion to the absolute multiplier times the row’s nonzero count, or the absolute reduced cost times the column’s nonzero count.
- [Joint practice] Once they found unboundedness, they revisited the removals individually, “restoring each if the LP remains unbounded” (p. 20).
- [Joint practice] They rejected generated cases caught by either HiGHS or Gurobi presolve, sampled at most one unbounded candidate per source with a fixed seed, and reloaded the released MPS file to verify its status with Gurobi. Two roots already unbounded entered unchanged, “without candidate generation or presolve screening” (p. 20).

**Why this one** Many edits can produce an unbounded LP. The sampling weights, restoration pass and independent check reveal how the authors decided which changes made a benchmark case worth keeping.

**Where it appears in the notes** The collection is identified in [01-publications.md](01-publications.md), *Other decisions*, item *Two recent experiments changed the formulation itself* (line 67), [05-peer-critique.md](05-peer-critique.md), *Judging and reporting failures*, bullet 2 (line 31), and [06-trajectory.md](06-trajectory.md), *Latest activity*, October 13 and 22 row (line 46). Those passages give the collection counts. The unbounded-instance construction and screening rules are in the cited paper’s §6.1.
