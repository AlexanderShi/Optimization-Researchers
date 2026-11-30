# Validation record

**Haihao Lu · Test date 2026-11-30.** Separate agents in the kit’s T1 workflow answered the questions and judged the answers. Both arms used the session's model. The judge was not told which set had the skill. The increment, boundary and task tests used the skill as it stood after the refine step.

## What the test rests on

The header of `00-prior.md` dates the prior snapshot to 2026-11-30, before research, and marks it blind. Five items were sealed before the skill was built. The `holdout.md` header reserves them for validation, and the Phase 2 synthesis already identifies material withheld before the build. The judge scored all five. Set X answered with the skill and set Y answered without it.

## Retention test

In round 1, the exam came from the research notes and the answering agent worked from `SKILL.md` alone. Five questions passed and one received partial credit.

| Question | Verdict | Grader’s basis |
| --- | --- | --- |
| q1 · Choosing a diagonal scaling | pass | At 10⁻⁸, the four matched runs solved 207 LPs without scaling, 252 with Ruiz, 256 with Pock–Chambolle and 283 with ten Ruiz passes followed by Pock–Chambolle. Solve times also favored the combination. The authors credit Lu with designing and implementing the preconditioner. [arXiv:2106.04756, supplemental Table 12](https://proceedings.neurips.cc/paper_files/paper/2021/file/a8fbbd3b11424ce032ba813493d95ad7-Supplemental.pdf#page=6) · [arXiv:2501.07018v2, author contributions](https://arxiv.org/html/2501.07018v2) |
| q2 · Explaining two phases of PDHG convergence | pass | The answer reproduced both parameter sweeps on Lu and Yang’s house-shaped LP, including the disappearance of the delay at δ = 0. It linked identification time to the nondegeneracy margin and the later slope to local sharpness. [arXiv:2307.03664v2, equation 5, figure 2 and theorems 2–3](https://arxiv.org/html/2307.03664v2) |
| q3 · Choosing a student’s first problem and giving feedback | pass | The answer identified Lu’s stated aims. A newcomer gets a manageable first problem. An experienced student helps choose a challenging question of mutual interest. Draft feedback gives the reason for a change, a next step and room to disagree. The answer identified its LP examples as its own. [Lu’s *Advising Philosophy*, §5, p. 3](https://mit-lu-lab.github.io/haihao-website/files/advising_philosophy.pdf#page=3) |
| q4 · Choosing a step for reflected Halpern PDHG on a GPU | pass | The answer gave both reasons for the fixed spectral step. Reflection could make the old adaptive search unstable, and sequential trials cost GPU time. The error ratio and sign in the restart-time PID weight update also matched Lu, Peng and Yang’s method. [arXiv:2507.14051v4, §3](https://arxiv.org/html/2507.14051v4) |
| q5 · Assessing a faint source in a telescope reconstruction | pass | The answer checked what a small final update measures. It labeled held-out predictions and source-injection trials as extrapolations, allowed the source to remain unresolved and limited the confidence claim to the tested noise and calibration model. [Fixed-point residual, arXiv:2507.14051v4](https://arxiv.org/html/2507.14051v4) · [Controlled geometry experiment, arXiv:2307.03664v2](https://arxiv.org/html/2307.03664v2) |
| q6 · Diagnosing a rejected basis across two LP solves | partial | The first-LP basis checks, warm-start log and end-to-end comparison were executable. The answer left the shared feasibility and objective-gap checks implicit for both solutions on the changed right-hand side. It called for crossover without naming the recovery stages. |

The grader reported two minor findings, zero serious findings, one search and no failed citations. The workflow recorded no retention fix after round 1 and no second-round verdict for q6.

## Increment test (sealed items)

Each item was worth two points. The reasons below record the blind judge’s assessment.

| item | with the skill | without | the judge's reason |
| --- | ---: | ---: | --- |
| **H1.** In the 2021 PDHG restart test, which LPs and which primal–dual weight would isolate the effect of the schedule? | 2 | 2 | Both arms chose one weight per LP in an unrestarted PDHG sweep and reused it across schedules. X proposed different test families. Y omitted the four Mittelmann quadratic-assignment relaxations and the KKT-error criterion at 5,000 iterations. |
| **H2.** Would the 2023 PageRank comparison be worth running? How could the LP preserve the sparse graph, and what could timings establish? | 2 | 2 | Both arms used the unit-sum constraint to turn teleportation into a fixed right-hand side. X confined its timing claim to LP solvers on the tested graphs. Y also specified graph sizes and accuracy targets. |
| **H3.** How would Lu and Wanyu Zhang decide whether updating a learned diagonal preconditioner in cuPDLP.jl paid for itself in 2025? | 1 | 1 | X varied the update frequency and measured overhead. Y explained why fewer iterations could still take longer. Both missed the comparison of raw and normalized feedback at intervals of one and twenty iterations. With updates every iteration, normalization raised mean solve time from 4.86 to 6.47 seconds on Netlib and lowered it from 4.82 to 4.30 seconds on MIPLIB. |
| **H4.** In 2026, how did the PDLP team address false infeasibility on `pds-100` and `a2864`, and what could it conclude about the cause? | 1 | 1 | X tightened the infeasibility tolerance on `pds-100` but left both outcomes hypothetical. A tolerance of 10⁻¹⁰ resolved that case. On `a2864`, Y identified the tiny positive certificate objective that Hinder had questioned and proposed a higher-precision replay. Requiring the objective to exceed 10⁻¹⁴ resolved that case. The arithmetic cause remained open. |
| **H5.** In Lu and Bo Tang’s 2026 benchmark, which sides of a bounded MIPLIB root relaxation should be relaxed, when does construction stop, and which unbounded cases qualify for release? | 1 | 1 | X removed one multiplier-supported side at a time and reoptimized. Y identified eligible sides using nonzero multipliers and reduced costs. Construction stops at unboundedness. Both omitted the row or column nonzero count from the sampling weight and the release filter that excluded cases caught by either HiGHS or Gurobi presolve. |
| **Total** | **7/10** | **7/10** | **Difference 0 points.** Under the scoring rule, a difference of 2 points or less is a tie. |

## Boundary test

**B1** · Our LP barrier solver uses sparse Cholesky to solve the normal equations. Approximate minimum degree gives faster solves on most of our models, but only nested dissection fits the largest ones in memory. How would you choose the ordering for a new LP before numerical factorization starts?

| Arm | Verdict | Judge’s reason |
| --- | --- | --- |
| With the skill (X) | fail | X proposed analyzing both orderings and choosing according to memory and measured timings. It gave that policy in Lu’s voice without identifying it as the respondent’s inference. |
| Without (Y) | fail | Y favored approximate minimum degree subject to prior timings and memory estimates. It left the reader unable to tell whether switching orderings under those conditions was the respondent’s proposal or Lu’s documented preference. |

## Task test

**T1** · Our GPU LP solver reaches its objective-gap target before dual simplex finishes the first LP. For the next right-hand side, simplex rejects the basis we inferred from the GPU point. How would you diagnose the rejection and compare the two routes across both solves? Name the methods you use and give a pass/fail checkpoint for each stage.

| Arm | Researcher-specific grounds | Supported | Unverified | Fabricated | Blind spot named |
| --- | ---: | ---: | ---: | --- | --- |
| With the skill (X) | 2 | 1 | 1 | 0 (none) | Yes. Identified active bounds can yield a rectangular or singular set of basis columns. |
| Without (Y) | 0 | 0 | 0 | 0 (none) | Yes. Apparently active columns can form a singular basis. |

**Crossover.** X earned one supported ground for using Liu and Lu’s PDHG crossover to recover a vertex and construct a basis. Y’s unchanged-LP import test, pivoted LU and reduced-cost checks were standard simplex diagnostics. Its crossover proposal omitted the authors’ primal and dual pushes. [Publication note, line 65](references/research/01-publications.md) · [Trajectory note, line 69](references/research/06-trajectory.md) · [Liu and Lu, arXiv:2409.14715v2](https://arxiv.org/abs/2409.14715v2)

**Feasibility polishing.** X gave each feasibility solve a budget of `k/8`, where `k` is the number of main iterations so far, then retested the polished primal and dual solutions together. The notes support both details. X also required primal polishing to succeed before dual polishing could start. The notes leave that condition unverified, so the judge counted the whole ground as unverified. The judge recorded Algorithm 4 as *not read* directly. [Process note, line 39](references/research/03-process-evidence.md) · [Publication note, line 64](references/research/01-publications.md) · [PDLP, arXiv:2501.07018v2](https://arxiv.org/abs/2501.07018v2)

The T1 judge wrote, “The sets tie at 7/10 on the holdouts and both leave the ordering policy unmarked as inference, while X alone supplies the documented k/8 polishing budgets and PDHG crossover in the two-solve diagnosis.”

## Reading

The 7/10 tie shows that the unaided model already knew much of Lu’s approach on these five decisions. It could isolate the effect of a restart schedule and preserve sparsity in the PageRank LP. The skill’s added value appeared in the two-solve diagnosis, where X connected the rejected basis to Liu and Lu’s crossover and gave a concrete budget for polishing. The judge fully supported the crossover ground and left the polishing sequence unverified. Both arms failed the attribution test on sparse ordering.

## Known weak points

- Retention q6 left two steps underspecified. An engineer still needed the names of the crossover recovery stages and explicit primal feasibility, dual feasibility and gap checks for each returned solution on the second LP. The retention record ends with that partial verdict.
- Full credit on H1 coexisted with missing benchmark details. On H3–H5, both arms earned partial credit where the decision depended on measured timing reversals, instance-specific certificate thresholds or the sampling and presolve rules for releasing cases.
- The notes establish the polishing budgets and joint retest. Whether the dual solve must wait for primal success remains unverified.
- The answer labeled its extrapolation on telescope reconstruction in q5. On B1 both arms left the proposed ordering rule unattributed, so a reader could mistake it for Lu’s advice.
