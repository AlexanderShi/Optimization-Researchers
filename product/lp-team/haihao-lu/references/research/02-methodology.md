# Haihao Lu — Stated methodology for first-order linear programming

| Researcher | Dimension | Research date | Sources consulted | Verified publications | Web searches |
| --- | --- | --- | --- | --- | --- |
| Haihao Lu, MIT Sloan, LP Team | 02 · Stated methodology | 2026-11-30 | 21 distinct sources, 20 primary and 1 secondary | 11 distinct works with a checked arXiv ID or DOI | 5 |

Unquoted findings are faithful paraphrases. Each one names the speaker or the group making the claim. Repetition counts use distinct talks or documents. The source total covers the evidence cited below, with revisions grouped by work. The member’s public source folders contained placeholders only.

[stated] [primary] Lu’s November 2026 CV dates his MIT doctorate in Mathematics and Operations Research to 2019 and names Robert M. Freund as advisor. He lists a visiting position on Google Research’s large-scale optimization team in 2019–20, a part-time Google research role from December 2022, and his MIT Sloan appointment from September 2024. [S04, p. 1][s04] [observed] [secondary] DBLP record 195/5538 lists the matching LP paper with Applegate, Hinder and Lubin. [S20][s20]

## 1. Research taste

- [stated] [primary] In September 2026 Lu gave students three tests for a question worth pursuing. Could the theoretical insight be taught in a doctoral course? Could solver developers use the method or change their practice because of the finding? Could a user implement the result and demonstrate a benefit? He called these ambitions and allowed that a project which fell short could still contribute. [S01, p. 2][s01]
- [stated] [primary] Lu wants theory to help design a solver and to explain the performance already visible in experiments. His December 2023 example was a restart bound that matched a lower bound for a class of primal–dual methods. Its global Hoffman constant could still be too pessimistic to explain why primal–dual hybrid gradient (PDHG) was fast on a particular linear program (LP). He asked which geometric quantity could explain the speed. [S03, theoretical foundations][s03] [S06, §5][s06] [S11, abstract][s11]

## 2. Problem choice

- [stated] [primary] In **four personal statements** Lu argued for revisiting LP because sparse matrix–vector products suit parallel hardware. He made the case in a March 2022 seminar, a December 2023 article, June 2025 workshop slides, and an October 2026 colloquium abstract. In the article he also explained that the factors of a sparse matrix can be much denser than the model and exhaust memory. In 2026 he described first-order methods as a complement to simplex and interior-point algorithms, especially at very large scale. [S05][s05] [S06, §1][s06] [S07, slides 3–5][s07] [S08][s08]
- [stated] [primary] Lu and David Applegate gave an application-level reason to try a larger LP. Google had partitioned data-center traffic routing into smaller LPs to finish on time, sacrificing network-wide optimality. Their 2024 account dated deployment of a network-wide PDLP solve to May 2023. Lu gave PageRank a different role in his own article. Its size is easy to vary, which makes it a useful scaling experiment even when another algorithm would be preferable for computing PageRank itself. [S09, Applications][s09] [S06, §4.2][s06]

## 3. Generating ideas

- [stated] [primary] In his 2023 tutorial Lu compared three updates on the saddle problem `min_{x ≥ 0} max_y (x − 3)y`. From the same starting point, simultaneous gradient descent–ascent spiralled outward. The proximal point method converged but required an implicit subproblem. PDHG kept the cheap projection and used an extrapolated primal point in the dual update. Lu presented the example as a way to see what each change bought. [S06, §2.1, Fig. 1][s06]
- [stated] [primary] Lu and Jinwen Yang started their geometric analysis from the change of pace in PDHG trajectories. They asked which variables the iterates identify first and which geometry controls the subsequent linear rate. Their answer distinguished how close the nondegenerate variables are to degeneracy from the local sharpness governing the second stage. Some degenerate coordinates can remain unidentified. Lu separately posed recovery of an optimal basic feasible solution as a question for using these LP solutions in branch-and-bound. [S13, §§1.1 and 3][s13] [S06, §5][s06]
- [stated] [primary] In 2024 Lu and Yang identified a specific limitation of restarting from an average. The available guarantee did not control the fixed-point residual at that average, a quantity they needed for both the refined rate and infeasibility analysis. They chose the Halpern update, which mixes the PDHG step with the starting point of the current restart period. Their analysis also covered a reflected update. [S14, §§1–2][s14]

## 4. Experiments and execution

- [stated] [primary] The seven PDLP authors restricted preconditioning to diagonal scaling to avoid factorization. Their 2021 default applied ten Ruiz equilibration passes followed by Pock–Chambolle scaling. They tested each component alone and together. At `10^-8` the combination solved 283 instances in the scaling experiment, up from 207 without scaling. They used 383 MIPLIB 2017 relaxations for development and held out a separate 56-model LP benchmark. In their single-thread runs, they reported elapsed time and counted a product with the matrix and one with its transpose as one Karush–Kuhn–Tucker (KKT) matrix pass. [S10, §§3.5, 4.1 and Appendix C.5, Table 12][s10]
- [stated] [primary] Lu and Yang explained why the GPU port changed the restart calculation. The CPU algorithm’s normalized duality gap takes linear time to compute, but its trust-region calculation is sequential. For cuPDLP.jl they used a KKT error that could be evaluated on the device. They transferred the scaled model to the GPU and returned the final solution, keeping iteration vectors there between those transfers. [S12, §§3.2–3.4][s12] [S15, practical enhancements][s15]
- [stated] [primary] For cuPDLPx in 2025, **Lu, Zedong Peng and Yang** measured how far one ordinary PDHG step would move the current iterate. They used the decay of that fixed-point residual to decide when to reset the anchor of the reflected Halpern iteration. At restarts a proportional–integral–derivative (PID) controller adjusted the relative weight of primal and dual steps. The July name cuPDLP+ and the September name cuPDLPx belong to versions of the same paper. [S16, July v1][s16v1] [S16, September v4, §3][s16]
- [stated] [primary] The nine-author cuPDLP-C team reported why it stopped pursuing a Julia comparison further in that report. It reran the comparison on its own hardware, found the C implementation faster, then concentrated on C. Its `H100` GPU and Ryzen 9 5900X CPU tests also recorded a loss. With the COPT presolver cuPDLP-C solved 369 of 383 relaxations at the stated `10^-8` setting, while COPT solved all 383. This was a collaboration with Cardinal Operations, including Qi Huangfu and Dongdong Ge. The paper lists Huangfu at Cardinal and Ge at Shanghai University of Finance and Economics. Ge also identifies himself as Cardinal’s co-founder. [S18, title page, §3.1 and Table 1][s18] [S19, profile][s19]

## 5. Judging results

- [stated] [primary] Lu reported a loss on a robust production-inventory LP with 19 million nonzeros. Gurobi primal simplex reached optimality in 11,800 seconds. PDLP took 26,514 seconds to reach `10^-4` accuracy. Barrier and dual simplex exceeded one day. Lu suggested that primal simplex could readily reach one extreme point of a large optimal face. He presented degeneracy on this instance as a possible explanation. [S06, §4.3][s06]
- [stated] [primary] Lu and Yang compared cuPDLP.jl on an 80 GB `H100` with Gurobi 11.0 primal simplex, dual simplex and barrier on a Xeon Gold 6248R with 16 threads, 160 GB and crossover disabled. They allowed one hour for small and medium MIPLIB models and five for large ones. Unsolved runs entered the 10-second-shifted geometric mean at the time limit. They evaluated the relative primal residual, dual residual and gap in the original LP’s units. They noted that the same numeric tolerances have different definitions in Gurobi’s stopping tests. [S12, §4.1 and footnote 6][s12]

  | MIPLIB relaxations, nominal tolerance `10^-4` | cuPDLP.jl solved | cuPDLP.jl mean seconds | Gurobi barrier solved | Gurobi barrier mean seconds |
  | --- | ---: | ---: | ---: | ---: |
  | Without presolve | 377/383 | 12.02 | 374/383 | 14.92 |
  | With Gurobi presolve | 381/383 | 7.37 | 383/383 | 4.65 |

  [stated] [primary] Both columns of times use the shifted mean above. The authors reported the 49 public Mittelmann models separately. [S12, Tables 4–5 and §4.3][s12]

- [stated] [primary] The Google PDLP team gave feasibility its own accuracy target. Starting from a nearly optimal pair, it polished primal and dual feasibility separately. On eleven large LPs the team allowed a 1% relative gap, required `10^-8` primal and dual feasibility on the scaled models, and retained Gurobi’s defaults. Eight polished runs finished within six days. Barrier exceeded 1 TB on eight instances. On the separate Mittelmann set, tightening the infeasibility tolerance to `10^-10` corrected a false declaration on `pds-100`. The same approach failed on `a2864`, where the authors reported success after changing a strict positivity check to `> 10^-14`. [S15, feasibility polishing][s15] [S17, §§4, 7 and Appendix F.1.1][s17]
- [stated] [primary] In the four-author infeasibility paper, the authors treated divergent PDHG iterates as evidence to examine. They described extracting a certificate from successive differences, normalized iterates, or normalized averages. The later PDLP paper explicitly limited that guarantee to the method analyzed, with restarts outside the infeasibility proof. It also reported no convergence proof for the implemented adaptive step-size and primal-weight rules. [S21, abstract and §4][s21] [S17, §3][s17]

## 6. Writing and talks

- [stated] [primary] **Three personal documents** ask for explanations that make the essential idea clear. Lu’s research page asks for concise theory that illuminates an algorithm. His advising statement asks students to convey its logic intuitively. His teaching statement gives a test he learned from reading Feynman. Explain the idea to a novice, find where the explanation breaks down, return to the material, then simplify and try again. For slides he credits Freund with using data and pictures to introduce one difficult step at a time. [S03, theoretical foundations][s03] [S01, p. 2][s01] [S02, pp. 1–3][s02]
- [stated] [primary] “Writing helps me turn ambiguity into clarity.” Lu wrote this about setting down his advising principles after experiences of friction or poor fit, and keeping the document available to revise as he learned. [S01, p. 1][s01]

## 7. Research organisation

- [stated] [primary] In September 2026 Lu distinguished two starting points for advising. A newcomer should receive a bounded first problem and close guidance. With an experienced student he would identify a difficult question they both cared about. He asked advisors to explain the reasoning behind feedback and invite students to challenge it. Early in his advising career he thought a combined group of at most four or five doctoral students and postdocs would leave enough time for each. This was his stated preference. [S01, pp. 1–3][s01]
- [stated] [primary] The PDLP authors’ account spans the 2018 Google collaboration, the Julia prototype and Google’s multithreaded C++ OR-Tools code. They credited Lu’s internship with the initial code, Lu and Brendan O’Donoghue with proposing PDHG, and Lu with designing and implementing the preconditioner in Julia and C++. Lu contributed to restart and infeasibility theory. Oliver Hinder devised the restart and primal-weight schemes and proposed polishing. Warren Schudy designed the adaptive step size, and Mateo Díaz implemented and evaluated it against another line search. David Applegate and Schudy designed the polishing implementation. Miles Lubin led the early project and open sourcing. [S03, GPU-accelerated optimization][s03] [S09, project history][s09] [S17, Author contributions, p. 19][s17roles]

## Contradictions

- [stated] [primary] **Step size.** In September 2024 Lu and Applegate advocated adapting the step to reduce manual tuning. In June 2025 Lu and Yang described the usual fixed spectral step as often conservative. In September 2025 Lu, Peng and Yang chose a fixed `0.998 / ‖A‖₂` for reflected Halpern PDHG. They said reflection could make the older adaptive rule overshoot and its sequential search cost time on a GPU. The recommendations belong to the named algorithms. [S09, PDLP][s09] [S15, adaptive step-size][s15] [S16, §3][s16]
- [stated] [primary] **GPU factorization.** In March 2022 Lu described sparse factorization as something that could not be applied directly on GPUs. In June 2025 he showed NVIDIA cuDSS as a way to do sparse solves on GPUs and said its speedup was smaller than that of sparse matrix–vector products. [S05, abstract][s05] [S07, slide 5][s07]
- [stated] [primary] **Solves without polishing.** The January 2025 PDLP abstract said three of eleven, while its results section said two. The March 2026 revision said two in both places. Both versions gave eight with polishing. [S17, v1 abstract][s17v1] [S17, v1 §7][s17v1text] [S17, v2 abstract and §7][s17]

## Gaps

- [inferred] [primary] The sources document discarded algorithm choices and failed solves. No public first-person account of a rejected or retracted LP paper, or a rule for abandoning a whole project, was found.
- [inferred] [primary] Lu gave guidance on first projects and feedback. A requirement to reproduce a benchmark before proving a result, a regular meeting schedule, and a procedure for drafting or rebutting research papers remain unverified. [S01, §§4–5][s01] [S02, §5][s02]
- [inferred] [primary] Individual credit for the cuPDLPx restart metric and controller remains unverified. The three authors present them jointly. The October 2026 Stanford abstract was read. Its linked slide deck exceeded the viewer’s size limit and was **not read**. [S16, §3][s16] [S08][s08]

## Differences from the prior

- **Overturned** [inferred] [primary] The prior expected common stopping tests. Lu and Yang documented different residual definitions at matched numeric settings. The large-instance PDLP comparison also used different optimality targets. [S12, §4.1, footnote 6][s12] [S17, §7][s17]
- **Deepened** [stated] [primary] The signed contribution statement resolves the prior’s uncertainty about the adaptive rules. It distinguishes Lu’s preconditioner and theoretical contributions from Hinder’s and Schudy’s solver rules. [S17, p. 19][s17]
- **Deepened** [stated] [primary] The prior raised possible confusion about identifying a face and recovering a basis. Lu and Yang specified which coordinates PDHG identifies. Lu explicitly posed obtaining an optimal basic feasible solution as a further problem in 2023. [S13, §3][s13] [S06, §5][s06]
- **New** [stated] [primary] The GPU work changed what it measured at a restart, first to avoid a sequential trust-region calculation and later to track the PDHG fixed-point residual in a Halpern iteration. [S12, §3.4][s12] [S14, §2][s14] [S16, §3][s16]
- **New** [stated] [primary] Lu specified a different first project for a beginner and an experienced student, and supplied explicit standards for a theoretical, computational or applied contribution. [S01, pp. 2–3][s01]

## Sources

- **S01** · Haihao Lu, September 2026. Primary, personal statement. [Advising Philosophy][s01]
- **S02** · Haihao Lu, undated, accessed 2026-11-30. Primary, personal statement. [Teaching Philosophy][s02]
- **S03** · Haihao Lu, undated, accessed 2026-11-30. Primary, personal research statement. [Research][s03]
- **S04** · Haihao Lu, updated November 2026. Primary, author’s CV. [Curriculum vitae][s04]
- **S05** · Haihao Lu, MIT Operations Research Center, 2022-03-17. Primary, speaker’s written abstract. [First Order Methods for Linear Programming: Theory, Computation, and Applications][s05]
- **S06** · Haihao Lu, SIAG on Optimization Views and News 31(1), December 2023. Primary for Lu’s own explanations. [First-Order Methods for Linear Programming][s06] · [arXiv 2403.14535, 2024-03-21][s06arxiv]
- **S07** · Haihao Lu, MIP Workshop, University of Minnesota, 2025-06-04. Primary, speaker’s slides, using printed slide numbers. [GPU-Accelerated Linear Programming and Beyond][s07]
- **S08** · Haihao Lu, Stanford ISL Colloquium, 2026-10-22. Primary, speaker’s written abstract. [GPU-Accelerated First-Order Methods for Linear Programming and Beyond][s08]
- **S09** · Haihao Lu and David Applegate, Google Research, 2024-09-20. Primary, joint retrospective. [Scaling up linear programming with PDLP][s09]
- **S10** · David Applegate, Mateo Díaz, Oliver Hinder, Haihao Lu, Miles Lubin, Brendan O’Donoghue and Warren Schudy, NeurIPS 2021, arXiv 2106.04756. Primary, joint report. [Practical Large-Scale Linear Programming using Primal-Dual Hybrid Gradient][s10]
- **S11** · David Applegate, Oliver Hinder, Haihao Lu and Miles Lubin, May 2021 preprint, Mathematical Programming 201 (2023), arXiv 2105.12715. Primary, joint analysis. [Faster First-Order Primal-Dual Methods for Linear Programming using Restarts and Sharpness][s11]
- **S12** · Haihao Lu and Jinwen Yang, November 2023 preprint, v4 2024-06-07, arXiv 2311.12180. Primary, joint report. [cuPDLP.jl: A GPU Implementation of Restarted Primal-Dual Hybrid Gradient for Linear Programming in Julia][s12]
- **S13** · Haihao Lu and Jinwen Yang, online 2024-07-17, Mathematical Programming 212 (2025), DOI 10.1007/s10107-024-02109-9. Primary, joint analysis. [On the geometry and refined rate of primal–dual hybrid gradient for linear programming][s13]
- **S14** · Haihao Lu and Jinwen Yang, 2024-07-23, v2 2024-09-09, arXiv 2407.16144. Primary, joint analysis. [Restarted Halpern PDHG for Linear Programming][s14]
- **S15** · Haihao Lu and Jinwen Yang, 2025-06-02, arXiv 2506.02174. Primary for the authors’ design rationale. [An Overview of GPU-based First-Order Methods for Linear Programming and Extensions][s15]
- **S16** · Haihao Lu, Zedong Peng and Jinwen Yang, arXiv 2507.14051. Primary, joint report. [cuPDLP+, v1, 2025-07-18][s16v1] · [cuPDLPx: A Further Enhanced GPU-Based First-Order Solver for Linear Programming, v4, 2025-09-23][s16]
- **S17** · David Applegate, Mateo Díaz, Oliver Hinder, Haihao Lu, Miles Lubin, Brendan O’Donoghue and Warren Schudy, arXiv 2501.07018. Primary, joint report. [PDLP: A Practical First-Order Method for Large-Scale Linear Programming, v1, 2025-01-13][s17v1text] · [v2, 2026-03-18][s17]
- **S18** · Haihao Lu, Jinwen Yang, Haodong Hu, Qi Huangfu, Jinsong Liu, Tianhao Liu, Yinyu Ye, Chuwen Zhang and Dongdong Ge, 2023-12-22, v2 2024-01-07, arXiv 2312.14832. Primary, joint report. [cuPDLP-C: A Strengthened Implementation of cuPDLP for Linear Programming by C language][s18]
- **S19** · Dongdong Ge, Shanghai Jiao Tong University, undated, accessed 2026-11-30. Primary for Ge’s Cardinal Operations role. [Faculty profile][s19]
- **S20** · DBLP Computer Science Bibliography, accessed 2026-11-30. Secondary, identity and publication cross-check only. [Haihao Lu, PID 195/5538][s20]
- **S21** · David Applegate, Mateo Díaz, Haihao Lu and Miles Lubin, 2021-02-09 preprint, SIAM Journal on Optimization 34 (2024), arXiv 2102.04592. Primary, joint analysis. [Infeasibility detection with primal-dual hybrid gradient for large-scale linear programming][s21]

[s01]: https://mit-lu-lab.github.io/haihao-website/files/advising_philosophy.pdf
[s02]: https://mit-lu-lab.github.io/haihao-website/files/teaching_philosophy.pdf
[s03]: https://mit-lu-lab.github.io/haihao-website/research/
[s04]: https://mit-lu-lab.github.io/haihao-website/files/HaihaoLu_CV_Nov_26.pdf
[s05]: https://calendar.mit.edu/event/first_order_methods_for_linear_programming_theory_computation_and_applications
[s06]: https://siagoptimization.github.io/assets/views/ViewsAndNews-31-1.pdf
[s06arxiv]: https://arxiv.org/abs/2403.14535
[s07]: https://www.mixedinteger.org/2025/slides/2025-06-04%20-%20Talks%20-%20Haihao%20Lu.pdf
[s08]: https://isl.stanford.edu/talks/talk-schedule/fall-2026-haihao-lu/
[s09]: https://research.google/blog/scaling-up-linear-programming-with-pdlp/
[s10]: https://arxiv.org/html/2106.04756
[s11]: https://arxiv.org/abs/2105.12715
[s12]: https://arxiv.org/html/2311.12180v4
[s13]: https://doi.org/10.1007/s10107-024-02109-9
[s14]: https://arxiv.org/html/2407.16144v2
[s15]: https://arxiv.org/html/2506.02174v1
[s16]: https://arxiv.org/html/2507.14051v4
[s16v1]: https://arxiv.org/abs/2507.14051v1
[s17]: https://arxiv.org/html/2501.07018v2
[s17roles]: https://arxiv.org/pdf/2501.07018v2#page=19
[s17v1]: https://arxiv.org/abs/2501.07018v1
[s17v1text]: https://arxiv.org/html/2501.07018v1
[s18]: https://arxiv.org/html/2312.14832v2
[s19]: https://acem.sjtu.edu.cn/en/faculty/gedongdong.html
[s20]: https://dblp.org/pid/195/5538.html
[s21]: https://arxiv.org/html/2102.04592
