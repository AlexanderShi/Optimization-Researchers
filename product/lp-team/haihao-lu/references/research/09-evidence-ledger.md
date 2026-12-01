# Haihao Lu · Evidence ledger

2026-12-01

The ledger follows the skill’s decisions. Page numbers refer to the extracted editions identified in the card key. Statements by Lu, joint practice, third-party observations and transfers proposed by the skill carry distinct attributions. Method totals count digest relations across the corpus. One paper may support several methods, and several papers on one solver do not establish independent recurrence.

<a id="method-1"></a>
## Method 1: Replace the restart statistic when the machine or iteration changes

**Statement and practice.** Lu and Yang’s explanation of the sequential trust-region work matches their device-side KKT implementation. Their reflected Halpern algorithm tests the ordinary PDHG residual at z and resets to T(z). The Lu–Peng–Yang cuPDLPx paper specifies the ordinary-map residual. Hinder devised the practical CPU restart and primal-weight rules. [D032 pp. 7–11, 22–24] [H013 pp. 6, 8–11, 26–28] [H009 pp. 4–6] [D041 p. 19]

| Evidence | What changed and what to check |
|---|---|
| CPU restart theory | The normalized local saddle gap divides a maximized local improvement by the radius. LP sharpness relates it to distance, while an inner gap estimate supplies progress. A bound-constrained trust-region subproblem evaluates the statistic. Pin the map, candidate and metric in the bound. [D022 pp. 13–19, 26–28] |
| CPU PDLP practice | Both papers compare current and step-weighted averaged candidates. A maximum epoch length maintains opportunities for weight updates. The 2021 and 2026 analyses state their own implementation settings. The tested adaptive step and weight combination is outside the guarantees for the simplified fixed-parameter algorithms. [D016 pp. 4–7, 18–19] [D041 pp. 6–9, 19, 27–29] |
| GPU Julia and C port | Julia replaces the sequential statistic with E = √(ω²Rₚ² + Rᴅ²/ω² + g²). Pick the average on a tie. The threshold fractions 0.2, 0.8 and 0.36 govern sufficient decay, deterioration after necessary decay and maximum epoch length. This rule appears in the later joint C/CUDA report too. The Julia proof uses a fixed-step unweighted KKT test on averages in a standard-form feasible LP. [D032 pp. 6–11, 22–24] [H015 pp. 2–3] |
| Reflected Halpern LP | With the proximal inclusion at T(z), the reflected map’s residual is twice the ordinary residual in the same norm at z. Lu and Yang’s Algorithm 2 starts the next epoch from T(z). The cuPDLPx paper uses the ordinary-map test with a fixed spectral step and adaptive weight. The v0.4.0 C source copies the ordinary primal and dual PDHG images into the new anchor. The exact benchmark build remains unverified. [H013 pp. 6, 8–11, 26–29] [H009 pp. 4–7] · [Halpern Algorithm 2, p. 27](https://arxiv.org/pdf/2407.16144v2#page=27) · [cuPDLPx v0.4.0 restart source](https://github.com/MIT-Lu-Lab/cuPDLPx/blob/d17f53e0c8579dad0de3f8ba964765d3ff027229/src/solver.cu#L931-L951) |
| Transfer to other implemented maps | The quadratic split again measures the ordinary-image residual and projects the seminorm analysis to a quotient. The dedicated LP reformulations reuse the plain image in two structured kernels. The feasibility-pump LP and HSD solver choose their own projections and apply the residual to their own maps. [D037 pp. 7–13] [H003 pp. 5–7, 12, 17] [H004 pp. 7–11] [H005 pp. 11, 17–18, 22–23] |
| Survey synthesis | The survey distinguishes the CPU normalized gap, Julia KKT restart and fixed-point residual forms by iterate and implementation. It is corroborating exposition of the solver line. [H011 pp. 13–14, 23–24, 29–31] |

**Variants.**

- With a known strict floor fₛₗᵦ, test objective improvement relative to f − fₛₗᵦ in convex minimization. The dissertation develops that design and records fixed-length and loss-increase restarts in a separate boosting chapter. The boosting rate is for the fixed-length choice. [D006 pp. 8–14, 17–23] [H022 pp. 31–40, 44–54, 183–184] [D009 p. 6]
- In stochastic primal–dual work, the fixed prior budget selects the averaged extragradient anchor while the normalized gap supports contraction in the proof. The targeted-marketing solver measures the gap on the epoch average and adapts the error-bound argument to native boxes. Lu’s tutorial gives a simplified half-gap illustration. [D015 pp. 8–17] [D034 pp. 21–26, 50–55] [D042 pp. 5–7, 9]
- Smooth minimax analysis selects a metric that fits alternating updates and tests it on a bilinear trajectory. The conic Halpern result sizes a fixed epoch from a residual estimate and local modulus. These are proof-domain choices. [D021 pp. 6–8, 17] [H007 pp. 19–21]
- The compiled MPAX LP and QP branches use different restart candidates. PDQP’s smoothed gap supplies its fixed-window proof, while its adaptive prototype selects by current versus averaged relative KKT error. The transport solver also compares current and averaged errors with an LP-specific output recovery step. [D030 pp. 4–7] [D036 pp. 6–12, 23–27] [H001 pp. 6–9, 15–16]
- Infimal subdifferential size is a last-iterate diagnostic derived from the PDHG metric. Its evaluation can cost a projection. In the semidefinite QP metric the quotient argument has to preserve the observed coordinates. [H019 pp. 6–9, 15–17] [D037 pp. 7–10, 19–20]

**Four-way check.** CPU gap evaluation, a device KKT replacement and a reflected-map update give recurring cases. The papers specify the operation and implement it, with Hinder, Lu–Yang and Lu–Peng–Yang credited at the level the records support. An executable replay records the base map, argument, check and new anchor. These choices distinguish this method from applying the same restart test to each port. The digests identify 12 evidence cards, all full, 12 variants and zero contradictions. [D041 pp. 6–9, 19] [D032 pp. 7–11] [H013 pp. 26–29] [H009 pp. 4–6]

<a id="method-2"></a>
## Method 2: Define completion by the LP output the caller needs

**Statement and practice.** Lu and Yang distinguish point solving from a basis-dependent workflow. The joint CPU, GPU, certificate and crossover studies specify separate outputs, tests and assumptions. [H011 pp. 15–16, 34–36, 39] [D032 pp. 11–14] [D041 pp. 10–12, 15–18] [D029 pp. 24–26] [H002 pp. 10–16, 24–30]

| Evidence | What the timed output has to pass |
|---|---|
| LP points | CPU PDLP reconstructs reduced costs and applies its point tests. Julia evaluates termination in the solver input’s unpreconditioned coordinates and disables barrier crossover. Its presolved input is the reduced LP. For comparisons that include presolve and postsolve, lift the point and check the original model separately. cuPDLPx checks row feasibility, stationarity, reduced-cost domain and relative gap on the original interval LP. The restart paper illustrates an independent KKT endpoint alongside its restart statistic. [D016 pp. 7–9, 11, 28] [D032 pp. 11–14] [H009 pp. 6–7] [D022 pp. 30–31] · [Julia point tests, p. 12](https://arxiv.org/pdf/2311.12180v4#page=12) |
| Large CPU point study | The test uses scaled absolute ℓ∞ primal and dual violations of at most 10⁻⁸ and a relative gap of at most 1%, from the signed gap divided by the sum of the absolute objective values. Equation (10) gives the mapping of feasibility tolerances to original units. Gurobi 11.0.2 uses native defaults and disables crossover. The wall-time cap is 144 hours. Two of eleven finish at baseline and eight with polishing. [D041 pp. 15–18] |
| Bounded feasibility repair | At k = 100, 200, 400, … main iterations, check the gap on the average since the last restart. If it qualifies, start primal feasibility at (x̄, 0) with current step and weight, capped at k/8 iterations. If that succeeds, start dual feasibility at (0, ȳ) for its own k/8. Retest the combined pair on the original LP. Resume the main run on failure. In the proof, fixed parameters and equality-form feasibility yield the residual estimate and bound on movement away from the average. [D041 pp. 10–12, 27–29] |
| Ray or embedding endpoint | Normalize the Farkas margin and test the ray on the original LP. Lu–Tang’s explicit certificate test requires a positive margin and bounds the residual divided by that margin. Their benchmark counts status-consistent detections separately from numerical optimal exits. The detection count includes consistent infeasible-or-unbounded reports and presolver detections. [D029 pp. 14–15, 24–26] [D042 pp. 7–8, 12–13] [H011 pp. 22, 34–36] [H005 pp. 22–23, 24–25] · [Ray acceptance, pp. 22–23](https://arxiv.org/pdf/2610.17695v1#page=22) · [Benchmark counts, p. 24](https://arxiv.org/pdf/2610.17695v1#page=24) |
| Basis recovery | The exact guarantee assumes a full-row-rank standard-form LP and an exact optimal primal–dual pair. A signed null-space direction and ratio test shrink primal support until its columns are independent. Push within the dual optimal face, maintaining feasibility and all existing tight constraints, until the tight columns have full row rank. After eliminating the primal support, select independent tight columns to complete the basis. [H002 pp. 10–16, 22–23, 24–30] · [Crossover Algorithm 2, p. 12](https://arxiv.org/pdf/2409.14715v2#page=12) |
| Recovery and tolerances in adjacent solvers | The transport solver repairs marginals before scoring the returned plan. Dedicated LP reformulations recover eliminated quantities. PDQP checks a gap on the OSQP point. cuPDQPx evaluates feasibility and the Wolfe gap at the ordinary image in original units, with output checks on a clock distinct from the restart grid. MPAX assigns polishing its own tolerance and measures downstream regret in its separate predict-then-optimize experiment. [H001 pp. 7–8, 17–19] [H003 pp. 8–9, 12, 17] [D036 p. 28] [D037 pp. 3, 14, 18–20] [D030 pp. 6, 13–15, 20] |

**Variants.**

- The C port applies relative Euclidean feasibility and objective scale tests, with preprocessing outside the clock. Halpern LP separately controls displacement error in its ray proof and relative KKT error for a feasible point. [H015 pp. 2, 4–6] [H013 pp. 19–21, 25–29]
- The feasibility pump must round, test and deliver an integer-feasible incumbent. The adjacent nonconvex QP uses projected stationarity and feasibility in original units. The low-rank SDP checks original slack eigenvalues as well as feasibility and gap. The portfolio benchmark discloses native tests and slow-progress statuses, which bound the comparison. [H004 pp. 16–20] [H006 pp. 16–18, 23–27] [H012 pp. 24–27] [D039 pp. 6–7]
- In the early convex methods, an ellipsoid candidate needs the original violation check. An unbounded-domain conditional-gradient method checks the free directions as well as a slice gap. The substitute-gradient method maintains a certificate average and reports objective evidence separately. [D008 pp. 19–20] [D019 pp. 7, 10–12, 23–24] [D014 pp. 5, 10, 14, 18, 22–24]
- Training and statistical tuning can spend the same work and deliver different losses or tuning values. Report fitted trees alongside held-out and training losses, and the selected tuning value alongside risk error. In valuation and tax, retain decision-facing ratios, distributional error and any development-cost limit. [H022 pp. 165–169, 185–191] [D009 pp. 7–8, 11] [D003 pp. 12, 36] [D043 pp. 6–7, 10–12, 18–23] [H016 pp. 3–4, 9–13]
- A delivered pricing or allocation policy needs budget-feasible execution, observed payoff or a clearly defined hindsight comparator. Ranked ads add an in-expectation relevance requirement. Drive the comparison by the action actually delivered and retain the relevant upper or lower bound. [D010 pp. 6–9] [D011 pp. 6–8, 14–17] [D017 pp. 4, 6–8] [D026 pp. 7–8, 10–12] [H014 pp. 18–24] [D035 pp. 9–10, 16, 26–28] [D020 pp. 8–9, 24, 27–29]
- Reserve procurement pairs dispatch cost with held-out reserve-set coverage. Robust inventory needs a feasible executable policy and compares it against an offline objective with the baseline’s stopping criterion disclosed. [D038 pp. 12–16, 22–23] [D040 pp. 18, 21–23]

**Four-way check.** Original-unit point checks, displacement certificates and independent basis recovery occur across distinct projects. The survey’s distinction is realized in experiments. The executable difference is to stop the comparison at the first qualified object and to price recovery. The scheme can change the winner at a fixed clock even if nominal tolerances match. The digests identify 14 evidence cards, 13 full and one partial, 24 variants and zero contradictions. [H011 pp. 15–16, 39] [D032 pp. 11–18] [D029 pp. 24–26] [H002 pp. 24–30]

<a id="method-3"></a>
## Method 3: Separate the time to identify variables from the rate after identification

**Statement and practice.** In his tutorial Lu asks for instance geometry capable of explaining observed trajectories beyond the global Hoffman bound. This is paired with joint work on nondegenerate-coordinate identification and its extension to degenerate saddle points. [D042 pp. 5, 13] [D033 pp. 13–27] [H013 pp. 12–19] [H008 pp. 10–16]

| Evidence | Distinct approach and tail checks |
|---|---|
| Ordinary fixed-step PDHG | In the house-shaped problem, smaller positive δ prolongs entry at fixed κ, and smaller κ slows eventual linear convergence at fixed δ. At a limit point, partition positive primal indices, zero indices with strictly positive reduced cost and weakly active indices. For entry, translate a relaxed KKT system to a homogeneous cone, use the residual and a margin to limit motion, and rule out a late crossing. Remove identified zero columns for the reduced homogeneous bound that controls the tail. [D033 pp. 4–5, 13–24, 33–35] · [Geometry and traces, p. 5](https://arxiv.org/pdf/2307.03664v2#page=5) |
| Measurement | Label activities from a high-accuracy reference, find the last disagreement in the history, then mark it on the residual curve. The fifty-LP geometry experiment specifies its screening criterion. The survey reproduces contrasting traces including a case whose plotted horizon shows no final linear regime. [D033 pp. 25–27] [H011 pp. 31–33] |
| Halpern and degenerate extensions | The joint Halpern proof uses two homogeneous error bounds and a nondegeneracy margin. The broader Díaz–Izquierdo Lehmann–Lu–Yang analysis preserves strict signs, proves slack multipliers reach zero, and uses a restricted modulus after identification. Weak activity can continue. Its enlarged comparison set serves the proof, and the solver continues to use the original operator and residual. In the semidefinite case the range closure and approximate lift are part of the argument. [H013 pp. 12–19] [H008 pp. 10–16, 23–29, 30–42] |
| Structured transport | For transportation the proof can exploit total unimodularity for the local rate and data precision for entry. The cited material is within the partial card’s documented scope. [H001 pp. 8–14] |

**Variants.**

- Growth-based convex minimization separates a cold start from the final target-accuracy work by level progress. Stochastic LP distinguishes onset and slope visually, while its local proof controls stochastic sample displacement in a designated gap ball. [D006 pp. 9–14, 18–24] [H022 pp. 33–40, 46–57] [D015 pp. 12–17, 26–28]
- Restarted sharpness and crossover both describe affine late dynamics, with possible recurrence of branch labels in crossover before final identification. In displacement analysis, a shifted feasible LP permits a geometric tail for difference-based certificates under the stated support conditions. [D022 pp. 19–20, 30] [H002 pp. 6–10, 20–23] [D029 pp. 16–24, 25–26]
- For the conic analogue, prove that a sufficiently close start stays in the region where the error bound applies. Entry time has its own assumptions. Smooth minimax and budget/return-on-spend pacing provide adjacent examples of separating regimes, with different valid comparison objects. [H007 pp. 5–8, 16–21, 33–34] [D025 pp. 2–4, 10–20] [D026 pp. 8–10, 19–26]

**Four-way check.** Ordinary PDHG, Halpern and the degeneracy extension supply recurrence with distinct updates and proof domains. Lu’s stated question matches the independent axes and the retrospective trace. The executable difference is to vary the two quantities separately, then validate persistence before fitting a tail or deriving a rate. The digests identify six evidence cards, five full and one partial, ten variants and zero contradictions. [D042 p. 13] [D033 pp. 4–5, 25–27] [H013 pp. 12–19] [H008 pp. 10–16]

<a id="method-4"></a>
## Method 4: Choose a formulation by the operation that limits the whole LP solve

**Statement and practice.** Lu and Yang explain why parallel sparse products can suit a workload whose factors consume significant memory. They measure the kernels and then compare full solves. Lu’s early MIT seminar and the joint Google retrospective with Applegate supply first-pass context for the motivation and the cost of partitioning the routing LP. Google documented its network-wide deployment in May 2023. The seven-author journal study names Lu’s particular early contributions. [H011 pp. 4–7, 15–19] [D032 pp. 8–10, 13–18] [D041 pp. 12–19] · [MIT seminar abstract](https://calendar.mit.edu/event/first_order_methods_for_linear_programming_theory_computation_and_applications) · [Google Research retrospective](https://research.google/blog/scaling-up-linear-programming-with-pdlp/)

| Evidence | How to price the change |
|---|---|
| Full LP and memory | CPU PDLP compares the sparse-product prototype with matrix-free and commercial incumbents, with costs and outcomes tied to the study’s LPs. The later threaded CPU work retains barrier and simplex wins and separates memory exhaustion from timeouts. On production-inventory with 500,049,700 nonzeros, barrier finishes in 5.8 hours and both PDLP arms hit 144 hours. Lu’s tutorial includes a separate inventory case won by primal simplex. [D016 pp. 2–3, 8–11] [D041 pp. 12–19, 30] [D042 pp. 12–13] |
| GPU residency and incumbent | Julia transfers the scaled LP to the device, keeps working vectors there and accounts for kernel overhead and scaling. With presolve at nominal 10⁻⁸, barrier finishes all 383 at 5.03 s SGM10 and Julia 373 at 22.13 s. The C/CUDA authors compare C and Julia on one GPU and keep the COPT completions in their stress set. The survey measures sparse product and factor storage and preserves the full-solve losses. [D032 pp. 8–10, 11–18] [H015 pp. 4–6] [H011 pp. 4–7, 16–19] |
| Application value at matched cost | Lu, Simester and Zhu compare keeping household-level decisions with tying them, while varying resources and constraint families. Around 700 seconds and under comparable constraints, individual decisions yield $3.01 more *predicted* profit per 100 customers. Dual simplex wins the volume-only case. Report predicted objectives and tested clocks separately. [D034 pp. 19–24, 29–42] |
| Specialized projections | In Dentes–Lu, a signed edge representation gives gather/scatter work on the QUBO relaxation. Replenishment uses segmented simplex projections in place of matrix products. More expensive steps can still reduce total time through fewer steps. The paired effort table conditions on convergence of the general solver. CPU max-flow leads the smallest QUBO group. [H003 pp. 10–20] |
| Reduced, stochastic and structured storage | The stochastic LP scheme counts row/column or entry work together with full snapshots. In robust inventory tuple compression reduces the number of coefficients and the full counterpart can exceed resources. Transport factors its constraints into reductions and broadcasts. The feasibility pump removes distance-linearization rows and prices the CPU rounder alongside GPU projection. [D015 pp. 2–4, 21–25, 34–35] [D040 pp. 14–23, 45–46, 54–57] [H001 pp. 6–7] [H004 pp. 2, 8, 11, 16–17] |
| Quadratic split | PDQP shows where matrix-free products help relative to factors across size and data families. cuPDQPx exposes the formerly coupled prox through an auxiliary quadratic block and has a separate diagonal path. Cache a product via the exact update and compare the changed launch, step and end-to-end costs. [D036 pp. 2–4, 28–31] [D037 pp. 4–7, 15–25, 28–31] |

**Variants.**

- Early reference geometry trades curvature control for a tractable step. The dissertation and relative-smoothness paper price the dense gradient remaining in D-optimal design, while nonsmooth relative continuity uses a tractable radial subproblem. Accelerated greedy coordinates price gradient maintenance. [H022 pp. 76–78, 90–94, 126–130, 158–160] [D007 pp. 6, 10–11, 19–23] [D008 pp. 14–18] [D002 pp. 17–19]
- Statistical applications share sensitivity through a Hessian or active-face Jacobian, select which backward calculations to do, reduce learner search or update one row’s contribution to an aggregate. An adjacent Frank–Wolfe formulation moves costly constraints out of the recurring oracle. [D003 pp. 3–8, 12, 35] [D004 pp. 4, 6–15, 32–35] [D012 pp. 2, 5–7, 15, 17, 21] [D013 pp. 3–6, 9–10, 21, 26–27, 32] [D014 pp. 3–6] [D019 pp. 17–21, 23]
- Public online allocation and auction work prices a lightweight online decision against a larger offline optimization or constrained learner. Joint ranking moves planning to historical data and then solves a priced per-request problem. The transfer is the work accounting. These mechanisms have their own observability and evaluation assumptions. [D005 pp. 2, 5–11] [D010 pp. 2–3, 6–9] [D011 pp. 2, 4, 7–8, 16–17] [D017 pp. 2–4, 6–7] [D024 pp. 3, 10–12, 25–26, 31–32] [D028 pp. 5–9] [H014 pp. 15–20, 36–38, 42–47] [D035 pp. 5–6, 12–21] [D020 pp. 3, 7–10, 14]
- Other splits move the bottleneck to a cheaper primitive. The homogeneous LP embedding preserves sparse products with a box-cone projection and scalar root solves. MPAX tests transfers and batched solve cost. In adjacent SDP or nonconvex QP, low-rank or residual lifting changes the recurring products. L-shaped stochastic work uses a master and a sampled recourse oracle. [H005 pp. 7–14, 27–29] [D030 pp. 1–2, 6–7, 10–16] [H012 pp. 2, 26–29] [H006 pp. 2, 5–8, 15–16] [H017 pp. 3, 6–9, 21–24]
- Other application-specific accounts include a single-LP multiplier derivative, an optimization portfolio’s GPU/CPU stack comparison and a signed-symmetry update that exchanges a new linear solve for rank updates. The measured units and proof domains differ. [D038 pp. 5–10, 12–15] [D039 pp. 1–6] [D027 pp. 6–9, 16–18, 29–35]

**Four-way check.** Resident sparse products, application-level design and specialized projections give recurrence beyond a single solver. The coauthors give the operation that motivates the reformulation and report corresponding experiments. To execute it, price memory, operations and acceptance at equal outputs, and check application loss for a restriction. This can select a costlier step with a cheaper solve. The digests identify 14 evidence cards, 13 full and one partial, 28 variants and zero contradictions. [H011 pp. 4–7] [D032 pp. 13–18] [D034 pp. 31–42] [H003 pp. 13–20]

<a id="taste-marks"></a>
## Marks of good research

| Mark | Basis and decision |
|---|---|
| Checkable output | Julia’s unscaled point test and the later CPU study’s distinct gap and feasibility targets describe what is timed. Liu and Lu verify vertices in an independent crossover stage. Ask for rank, feasibility and the original-LP objective when a basis is needed. [D032 pp. 11–14] [D041 pp. 10–12, 15–18] [H002 pp. 10–16, 24–30] |
| Affordable diagnostics | The trust-region check has sequential work, motivating device KKT evaluation. With reflection, a cheap test must still refer to the correct map and argument. Time checks, then compare acceptance with and without the changed diagnostic. [D032 pp. 9–11] [H013 pp. 26–28] [H009 pp. 4–6] |
| A loss can guide deployment | The CPU prototype reports the cohort in which PDLP is a useful portfolio option and the broader Gurobi wins. Keep the large inventory loss and the Julia high-accuracy presolved barrier win when recommending a regime. [D016 pp. 9–11] [D041 pp. 16–18] [D032 pp. 13–18] |
| An identifiable user | Match the improvement to a user’s action. The joint marketing study estimates predicted value for households, the replenishment study times a specific formulation and the routing deployment account describes use on a whole network. Lu’s public advising criteria give the stated motive of an insight or result someone can use. [D034 pp. 31–42] [H003 pp. 13–20] · [Advising statement, p. 2](https://mit-lu-lab.github.io/haihao-website/files/advising_philosophy.pdf) · [Google Research deployment account](https://research.google/blog/scaling-up-linear-programming-with-pdlp/) |
| Theory that explains a trace | Vary one geometric quantity per hypothesis, label observed identification and preserve a trace with a plateau through the plotted horizon. The degenerate study also retains cases where acceleration starts before the recorded transition. [D033 pp. 4–5, 25–27] [H013 pp. 12–19] [H011 pp. 31–33] [H008 pp. 14–16] |
| An explicit clock | The C report gives its reduced solve clock, and cuPDQPx includes a separate presolve comparison. The independent Cederberg–Boyd comparison times presolve and solve together. When a basis is due, include the recovery stages in the clock. [H015 pp. 4–5] [D037 pp. 19–21, 28–31] [H002 pp. 24–30] · [Cederberg and Boyd, Table 3](https://arxiv.org/html/2604.23951v1) |
| An accountable reformulation | The paired counts in replenishment include only cases the general solver completes. Convex QP timings and effort counts have separately defined populations. A high-level mean alone cannot tell whether launches, projections, or iteration count moved. [H003 pp. 13–20] [D037 pp. 19–25] |

<a id="taste-warnings"></a>
## Warning signs of bad research

- **Tolerance labels substitute for measurements.** The native simplex, barrier and PDHG tests can disagree. Julia’s tests scale Euclidean feasibility and objective mismatch. The CPU paper’s large study uses scaled absolute feasibility, a separate relative gap and Gurobi defaults. Use one acceptance record for claims of equivalent quality. [D032 pp. 12–14] [D041 pp. 15–17]
- **A guarantee moves from one iterate to another.** Fixed-step Julia analysis bounds the average. Halpern LP derives a current-iterate residual and separately identifies the ordinary image for restarting. Specify the argument, metric and epoch before reusing a bound. [D032 pp. 9–11, 22–24] [H013 pp. 8–11, 26–28]
- **A claim about size overlooks incumbent completions.** The C stress table includes COPT completions on zib03 and the unit-commitment cases. The large CPU cohort includes a barrier inventory win. Preserve all outcomes and their timers when stating the achievable scale. [H015 pp. 5–6] [D041 pp. 15–18]
- **The comparison changes more than its label.** Removing a restart can remove associated weight updates. Checking termination more often can add work even with the iteration unchanged. Keep the event grids visible and isolate one switch when making a component claim. [D016 pp. 18–19] [D036 pp. 23–25] [D037 pp. 14, 18, 20]

<a id="taste-quick-check"></a>
## Taste quick-check

The point, basis and ray tests yield the output question. Device check work yields the diagnostic question. Barrier and simplex losses for different methods yield the incumbent question. Comparing the value of households held together yields the application question. Geometry supplies separate entry and slope predictions. Capped time and common-solve effort supply the inclusion and clock questions. [H002 pp. 10–16, 24–30] [D029 pp. 24–26] [D032 pp. 9–16] [D041 pp. 15–18] [D034 pp. 31–42] [D033 pp. 4–5, 25–27] [D037 pp. 19–25]

<a id="workflow-a"></a>
## Workflow A · Problem selection

Use two cost records, one for the application restriction and one for the numerical path to the declared answer. The targeted-marketing study supplies matched-time restricted versus full decisions. The survey supplies a kernel and memory comparison. The specialized LP work shows why the projection must receive a direct cost estimate. Validate the actual caller’s output before deciding whether a favorable pilot transfers. [D034 pp. 19–24, 31–42] [H011 pp. 4–7] [H003 pp. 13–20] [D041 pp. 15–18] [H002 pp. 24–30]

<a id="workflow-b"></a>
## Workflow B · Idea and proof design

Write the implemented inclusion before choosing a residual. When P has a null space, show that the iteration and estimate make sense in the quotient and specify the visible coordinates. Use the geometry example to vary the positive margin and roof angle. With a local bound, make the retention or last-crossing proof explicit, then state the actual iteration and parameters to which the result applies. [H018 pp. 3–5] [D037 pp. 7–10] [D033 pp. 4–5, 13–27] [H007 pp. 16–21] [H008 pp. 36–42]

<a id="workflow-c"></a>
## Workflow C · Experiment design

Use the conference CPU development filters and separate test collection as a model for disclosing admission. The Julia paper shows hardware and thread counts, two accuracy regimes, native test differences and precompiled timing. The joint C experiment supplies matched destination hardware for a port. Record whether the measured clock starts before scaling or presolve and whether it ends after recovery. In the CPU restart ablation disclose an independent weight-update schedule. For termination cadence hold the restart grid fixed, and for interacting changes show crossed arms such as momentum by restart. [D016 pp. 8–9, 15–21] [D032 pp. 11–18] [H015 pp. 4–5] [D037 pp. 14, 18–21] [D036 pp. 23–25]

<a id="workflow-d"></a>
## Workflow D · Implementation and numerical diagnosis

Time the resident loop and the checks separately, with both iteration and elapsed-time axes. The CPU-to-device history, matched C port and reflected solver explain how to distinguish an expensive check from slower mathematical progress. Read the next-iterate argument and reset branch from the particular build. [D032 pp. 8–11] [H015 pp. 4–5] [H013 pp. 26–29] [H009 pp. 4–7]

For the equality-form LP with x ≥ 0 and the tutorial’s sign convention for a ray, a negative bᵀy with Aᵀy ≥ 0 certifies primal infeasibility. A direction d ≥ 0 with Ad = 0 and cᵀd < 0 certifies dual infeasibility. Divide the appropriate violations by the magnitude of the negative objective to check the approximate version. The ray paper derives those signs for the limiting displacement and gives residuals for general bounds, with the dual multiplier convention adjusted to that form. Variable steps need their own displacement argument. [D029 pp. 7–9, 10–15, 24–27] [H013 pp. 19–26]

<a id="workflow-e"></a>
## Workflow E · Judging results

Report the object and its original-LP acceptance test beside native status. The Julia study uses 3,600 or 18,000 s caps by MIPLIB size and 15,000 s for Mittelmann. SGM10 charges a cap to an unfinished run, adds 10 s, averages in log space and subtracts 10 s after exponentiating. Jointly solved ratios have a separate selection rule. The HSD study gives separate counts for status-consistent detections and numerical optimal exits. For basis delivery, use the pilot’s stage clock and count failed recoveries. [D032 pp. 11–18, 24–26] [D041 pp. 15–18] [D037 pp. 19–25] [H005 pp. 22–25] [H002 pp. 24–30] · [Method 2](../../SKILL.md#method-2-define-completion-by-the-lp-output-the-caller-needs)

<a id="workflow-f"></a>
## Workflow F · Writing and presenting evidence

Use a drawable disagreement before presenting the operation or theorem, as Lu’s tutorial and the geometry and Halpern papers do. Give the measured quantities, the cohort and the loss beside the claim, as in the replenishment study. Put the proof assumptions beside the guarantee and use the contribution statement for each individual attribution. [D042 pp. 3–4] [D033 pp. 4–5] [H013 pp. 6–7] [H003 pp. 13–20] [D032 pp. 22–24] [D041 pp. 17–19, 27–29]

<a id="heuristic-1"></a>
## Heuristic 1 · Derive the diagnostic metric from the actual update

**Transfer.** Rearrange the update into a proximal inclusion and locate the residual witness at the projected point. With singular P, show the map is well-defined on the quotient or range and identify all coordinates missing from the seminorm before using it as a diagnostic. Check the original output separately. [H018 pp. 3–5] [H019 pp. 8–10] [D037 pp. 7–10, 19–20] [H008 pp. 23–29, 36–38]

**Fixed-step trial after reflection.** In cuPDLPx, Lu, Peng and Yang pick η = 0.998 divided by a power-iteration estimate of the scaled constraint matrix spectral norm and continue adjusting the primal weight at restarts. Their stated reasons for dropping adaptive line search are occasional overshoot and sequential work on the GPU. Use the value only as the paper’s choice. Replay both variants to the same endpoint, log ω and price the search on the target device. The fixed-parameter Halpern analysis has its own spectral condition. [H009 pp. 4–6] [H013 pp. 5–6, 8–11, 26–29]

<a id="heuristic-2"></a>
## Heuristic 2 · Budget the two feasibility solves

**Transfer.** Use Algorithm 4’s gap trigger on the epoch averages after 100, 200, 400, … main iterations. Warm-start from (x̄, 0) and, after primal success, from (0, ȳ), with an independent k/8 budget for each. Give the complete pair the original test before returning it. Log whether the gap trigger occurred, whether both solves passed, and which residual remains at timeout on matched polishing-on and polishing-off runs. [D041 pp. 10–12, 15–18]

The GPU survey and MPAX describe distinct feasibility control in other combinations. A repaired transport plan illustrates an application-specific postprocessing test. These practices support the principle of checking the delivered object. Their schedules belong to their own algorithms. [H011 pp. 13–16] [D030 pp. 6, 20] [H001 pp. 7–8, 17–19]

<a id="heuristic-3"></a>
## Heuristic 3 · Price a replacement on identical hardware

**Port.** At nominal 10⁻⁴ without presolve, the nine-author C collaboration measured both builds on one `H100`: 370/383 completions each, 17.49 s SGM10 for Julia and 10.28 s for C, excluding scaling and presolve. This estimates the recorded build change at that timing boundary. Precompile or warm both builds before comparing. [H015 pp. 4–5] [D032 pp. 11–14]

**Projection.** Time one iteration and the complete solve on equivalent LPs. Dentes and Lu’s replenishment projection takes more time per step and reduces the number of steps, with comparison on cases where the general solver converges. Record the recovered LP quantities and name the iteration-count denominator. [H003 pp. 15–20]

<a id="heuristic-4"></a>
## Heuristic 4 · Derive the moving-frame iteration before borrowing feasible sharpness

**Proof transfer.** For the fixed PDHG map, derive its infimal displacement v and subtract the corresponding drift from the actual history. Verify equality of the translated recurrence to the feasible auxiliary LP after the appropriate projection branches match. Use the feasible problem for boundedness or contraction and verify the ray on the original LP. The Halpern proof derives its own translation for the restarted map and controls the matching region before applying sharpness. [D029 pp. 10–24] [H013 pp. 19–26]

**Numerical test.** Give consecutive differences, normalized iterates and normalized averages the same checkpoints and acceptance test. In the fixed-step ray paper, the first passing iteration at 10⁻⁸ for differences takes at least twice that of normalized iterates on bgdbg1 and chemcom. The difference sequence can improve faster after support identification, so show both the first passing iteration and the tail. [D029 pp. 16–26] [H013 pp. 25–26]

<a id="heuristic-5"></a>
## Heuristic 5 · Maintain the transformed state by an exact recurrence

**Transfer.** State the aggregate used at the next step before caching it. In Lu–Freund’s stochastic Frank–Wolfe algorithm, update d = Xᵀ∇L(s)/n by adding xⱼ times the change in that row’s derivative divided by n. In cuPDQPx, if w⁺ = a w + b v for the step’s coefficients a and b and the shared extrapolated input v, maintain Qw⁺ = a Qw + b Qv. Obtain Qv from the stacked sparse product already formed for the other blocks. Apply the algorithm’s affine combinations to the cached quantity as well. Check the recurrence against direct recomputation on matched steps or sampled rows and charge setup, any refresh and the stored vector. [D014 pp. 4–5, 9–12] [D037 pp. 6, 17–18, 29] [D015 pp. 23–25, 34–35]

<a id="heuristic-6"></a>
## Heuristic 6 · Print the rule that selected a favorable subset

The conference paper’s portfolio table selects instances where PDLP takes at most twice the fastest of three Gurobi algorithms. Dentes–Lu report a work comparison with the general solver’s converged cases, and the QP team gives common-solve effort next to capped all-instance time. Put the selection beside the ratio, retain all statuses and report the common set size. [D016 pp. 9–11] [H003 pp. 13–20] [D037 pp. 19–25]

<a id="heuristic-7"></a>
## Heuristic 7 · Check what else changes when removing an update

**Test the dependency.** Draw the event and every action it controls. Removing a CPU restart can change when the weight is updated. Charge the affected work on a separately disclosed schedule where possible. In cuPDQPx the extra early termination checks leave the 100-iteration restart grid in place. PDQP uses crossed restart and momentum arms. Log checks and weight updates, iteration and product counts, and time to acceptance. [D016 pp. 18–19] [D037 pp. 14, 18, 20] [D036 pp. 23–25]

**Static scaling example.** Match tolerances and time and KKT-pass caps for the neither, Ruiz-only, Pock–Chambolle-only and composed arms. At 10⁻⁸ under six hours and 100,000 KKT passes the CPU study reports 207, 252, 256 and 283 solves respectively. Lu’s implementation uses ten Ruiz passes followed by the exponent-one Pock–Chambolle rule. Use a matched subset of the user’s LPs for a replication. [D016 pp. 3, 16, 21] [D041 pp. 9–10, 19]

<a id="heuristic-8"></a>
## Heuristic 8 · Distinguish a deployable tuning rule from hindsight

In the CPU study at 10⁻⁸ the fixed spectral step solves 242, the best shared Malitsky–Pock setting 275, PDLP 283, and the per-instance best of 42 settings 289 under the ablation caps. The last total is the outcome of retrospective selection. Use a disclosed development grid and report the frozen setting and oracle separately. Dentes and Lu distinguish their parameter tuning instances from the benchmark. [D016 pp. 15–17] [H003 p. 30]

<a id="heuristic-9"></a>
## Heuristic 9 · Cost the auxiliary optimization in a curvature argument

The early Lu–Freund–Nesterov paper gives a relative curvature criterion through convexity of Lh − f. For D-optimal design it derives a tractable reference step and prices it alongside dense gradient work. The dissertation extends the comparison with total operations, including the cheaper Frank–Wolfe update. In solo relative continuity the reference also needs an implementable minimization. Check one step and price it before importing the curvature argument. [D007 pp. 4–11, 19–23] [H022 pp. 76–78, 90–94] [D008 pp. 14–18]

<a id="heuristic-10"></a>
## Heuristic 10 · Draw updates from a common start

Lu’s min over x ≥ 0, max over y example (x − 3)y shows descent–ascent spiraling out, proximal point making an implicit step, and PDHG using extrapolation and clipping. The Halpern study uses a drawable projection to break equality of methods that coincide on an affine map. Use axes, a common start and the first differing operation to make the diagnosis reproducible. [D042 pp. 3–4] [H013 pp. 6–7]

<a id="misreadings"></a>
## Common misreadings

1. **Nominal tolerance.** Julia v4 uses Euclidean violations divided by 1 + ‖q‖₂ and 1 + ‖c‖₂, and absolute objective mismatch divided by 1 plus both absolute objectives. The CPU large-instance study uses separate scaled maximum residual and signed relative gap tests, with native Gurobi defaults. Report stopping criteria, not just the tolerance field. [D032 pp. 12–14] [D041 pp. 15–17]
2. **Individual design credit.** Applegate, Díaz, Hinder, Lu, Lubin, O’Donoghue and Schudy jointly authored the two PDLP studies. Lu wrote the prototype, proposed PDHG with O’Donoghue, designed and implemented diagonal preconditioning in Julia and C++, contributed to restart and infeasibility theory, and supplied the inventory test problem. Hinder designed the practical restart and weight rules, proposed and demonstrated polishing, and ran final experiments. Schudy designed and implemented the adaptive step-size scheme and sharding. Díaz implemented the team’s step-size choice, evaluated it against Malitsky–Pock, and implemented infeasibility detection. Applegate and Schudy designed the polishing implementation and wrote most of the C++. Lubin led the initial project and developed the experimental framework. Google owns and distributes the OR-Tools implementation. [D016 pp. 1–3] [D041 pp. 1–2, 12–13, 19] · [Author contributions, p. 19](https://arxiv.org/pdf/2501.07018v2#page=19) · [Google source, v9.10](https://github.com/google/or-tools/blob/v9.10/ortools/pdlp/primal_dual_hybrid_gradient.cc)
3. **Matching counts.** The 2021 CPU development set caps the matrix at ten million nonzeros and has a separate 56-instance evaluation. The later Julia GPU study includes a 20-instance large bin above that cap and excludes optimal zero solutions. Join by ID and acceptance rules, then state the matched count. [D016 pp. 8–9, 15–16] [D032 pp. 11–14, 24–26]
4. **Identification and a basis.** The geometry theorem concerns nondegenerate coordinates. A column set defined by the observed primal support or dual slacks can be rectangular or singular. Liu–Lu’s additional pushes and rank completion are part of delivery to a basis-dependent caller. [D033 pp. 13–14, 20–24] [H002 pp. 10–16, 24–30]
5. **A component effect and a lasting ranking.** cuPDLPx includes reflection, a fixed step and weight control. Its timings estimate the joint changes and an additional implementation change in comparisons across languages. In the first-pass peer comparison, the raw 49-instance Mittelmann study at nominal 10⁻⁸ gave 70.64 s for C cuPDLPx versus 96.08 s for HPR-LP on `H100`. Chen et al. reported 90.7 and 82.1 s respectively on `A100` with a newer HPR-LP. The mechanism behind the ranking difference remains unverified. [H009 pp. 4–10] [H015 pp. 4–5] · [Chen et al., Table 1](https://arxiv.org/html/2509.23903v2)

<a id="anatomy-pdlp-2021"></a>
## Anatomy · Practical Large-Scale Linear Programming using Primal-Dual Hybrid Gradient

- **Origin.** The journal contribution statement dates Lu’s initial code to his Google internship. It credits early mirror-prox and PDHG trials to Schudy and the decision to propose PDHG to Lu and O’Donoghue. The conference paper defines the joint implementation and its motivation. [D041 p. 19] [D016 pp. 1–3]
- **First public tests.** The GCP and Xeon experiments are single-threaded. At 10⁻⁸ on 383 MIPLIB root relaxations, 334 PDLP and 156 SCS 2.1.3 runs finish within one hour. The ablations use six hours and 100,000 KKT passes, with the four-arm static scaling comparison in Appendix C.5. Gurobi wins most of its separate comparison. [D016 pp. 8–11, 15–21]
- **Reception and scope.** NeurIPS published the seven-author work in 2021. The retrospective records the joint PDLP team’s 2024 Beale–Orchard–Hays Prize and subsequent production use. Private order of discovery and an abandoned solver prototype remain unverified. [D016 pp. 1–2] [D041 pp. 1–3, 19] · [Joint retrospective](https://research.google/blog/scaling-up-linear-programming-with-pdlp/)

<a id="anatomy-geometry"></a>
## Anatomy · On the Geometry and Refined Rate of Primal-Dual Hybrid Gradient for Linear Programming

- **Origin and exhibit.** Four MIPLIB traces show different entry histories. Equation (5) independently varies the margin and the roof slope. Theorem 2 bounds entry and nondegenerate identification. Theorem 3 applies a reduced homogeneous-system bound for the local tail. The analysis assumes a feasible bounded standard-form LP and fixed common step at most 1/(2‖A‖₂). [D033 pp. 2–6, 10–24]
- **Falsifiability.** The 50-LP experiment specifies a tight-residual screening rule and identifies activity retrospectively from a reference point. Predicted entry and the eventual slope need separate tests. The public record leaves abandoned prototypes unknown. The July 2023 preprint precedes its online journal publication in July 2024 and 2025 volume. [D033 pp. 1, 25–28] · [Journal record](https://doi.org/10.1007/s10107-024-02109-9)

<a id="anatomy-cupdlp-jl"></a>
## Anatomy · cuPDLP.jl

- **Origin and operation.** Lu and Yang jointly designed device residency and the GPU-suitable restart. In the indexed June 2024 v4, they ran cuPDLP.jl on an 80 GB `H100` PCIe with CUDA 12.3 and Gurobi 11.0 on a 16-thread Xeon Gold 6248R. The point timing disables crossover. [D032 pp. 1–3, 8–14] · [v4 hardware, p. 12](https://arxiv.org/pdf/2311.12180v4#page=12)
- **Earlier hardware.** The November 2023 v1 hardware comparison used a 16 GB `V100` and Gurobi 9.1. [v1 hardware, p. 12](https://arxiv.org/pdf/2311.12180v1#page=12)
- **Published loss.** On presolved MIPLIB at nominal 10⁻⁸, Table 7 gives Julia 373/383 at 22.13 s SGM10, barrier 383/383 at 5.03 s, dual simplex 376 at 9.53 s and primal simplex 362 at 18.11 s. Caps are one hour for small or medium, five for large. The native tests differ and the Julia timer follows precompilation. [D032 pp. 11–16]
- **Reception and proof.** Appendix A analyzes a fixed-step average-only update under specified assumptions. The pair jointly won the 2024 COIN-OR Cup for the software. The journal publication is *Operations Research* 73(6), 2025. [D032 pp. 1, 22–24] · [Award](https://www.coin-or.org/2024/10/19/2024-coin-or-cup-winner-cupdlp-jl/) · [Journal record](https://doi.org/10.1287/opre.2024.1069)

<a id="anatomy-cupdlpx"></a>
## Anatomy · cuPDLPx

- **Origin.** The joint Halpern LP work motivates the changed iterate and credits the HPR-LP precedent for reflection. The Lu–Peng–Yang implementation replaces adaptive step search with a fixed step and adds its stated restart and PID weight rules. The first July 2025 preprint title was cuPDLP+. The same identifier carries cuPDLPx in v4. [H013 pp. 26–29] [H009 pp. 1–6, 10–11] · [v1 record](https://arxiv.org/abs/2507.14051v1)
- **Published comparisons.** For all 383 presolved MIPLIB relaxations at 10⁻⁸, the Julia-to-Julia ratio is 2.95× and the new C against old Julia 3.57×. The latter is 4.99× on the subset where either solve exceeds ten seconds. In presolved Mittelmann at 10⁻⁸, C gives 33.70 s and 47/49 while Julia gives 38.96 s and 48/49. Preserve the time and coverage tradeoff. [H009 pp. 6–9]
- **Scope and reception.** The report documents the released implementation and tests a bundle of algorithm changes. Individual causal gains, including PID, and the review outcome remain unverified. [H009 pp. 6–10] · [MIT Lu Lab release repository](https://github.com/MIT-Lu-Lab/cuPDLPx)

<a id="anatomy-pdlp-2026"></a>
## Anatomy · PDLP: A Practical First-Order Method for Large-Scale Linear Programming

- **Origin and tradeoff.** The threaded C++ code is Google’s. The seven authors extend their NeurIPS solver with bounded polishing and a comparison on eleven models of 125 million to 6.338 billion nonzeros. Hinder proposed and demonstrated polishing and ran the final study. The contribution statement credits Applegate and Schudy with its implementation design. [D041 pp. 1–3, 10–19]
- **Published test and loss.** On up to 1 TB with 32 PDLP threads and a 144-hour cap, two unpolished and eight polished runs meet the separate feasibility and gap tests. The production-inventory LP took 5.8 hours for barrier and exceeded the limit for both PDLP arms. The timing excludes reading, and Gurobi used its native point tests. [D041 pp. 13–18]
- **Scope and reception.** The authors give fixed-step primal polishing theory and state the open convergence question for the production combination. *Mathematical Programming Computation* published the work online in May 2026. [D041 pp. 6, 10–12, 27–29] · [Journal record](https://doi.org/10.1007/s12532-026-00309-2)

<a id="anatomy-crossover"></a>
## Anatomy · A New Crossover Algorithm for LP Inspired by the Spiral Dynamic of PDHG

- **Origin and proof device.** Joint Liu–Lu work derives the fixed-affine-phase SVD, rotation around a moving center and null-space drift, then uses null-space directions for primal and dual pushes before rank completion. The guarantee assumes full row rank and an exact optimal primal–dual pair. [H002 pp. 1–4, 8–13, 20–23]
- **Minimum empirical exhibit.** The 100 Netlib LPs satisfy a size filter and are reachable to 10⁻⁸ within 600 s by the CPU COPT 7.2 start solver. Julia crossover on an Apple M2 has a 300 s cap and seed zero. Without auxiliary LPs, it reports 95/100 primal–dual optimal vertices from 10⁻⁸ starting points and 76/100 from 10⁻⁶ starting points. It reports times by stage and leaves COPT crossover and simplex cleanup times unreported. [H002 pp. 15–16, 24–30] · [Results discussion, p. 16](https://arxiv.org/pdf/2409.14715v2#page=16)
- **Scope and reception.** The count concerns finite-tolerance inputs read in arXiv v2. The journal edition is separately indexed and was **not read**. A private discarded path is unknown. [H002 pp. 1–4, 15–17] · [Journal record](https://doi.org/10.1287/ijoc.2024.0996)

<a id="anatomy-reformulation"></a>
## Anatomy · Reformulation Techniques for PDLP with Applications to QUBO and Joint Replenishment

- **Origin and proof device.** Dentes and Lu implement signed edge gathers and scatters for the QUBO relaxation, and a tensor duplication with a segmented simplex projection for replenishment. Prove contraction by the plain update residual at fixed weight. The QUBO sharpness calculation has its own input conditions. [H003 pp. 1–7, 10–18, 23–29]
- **Minimum empirical exhibit.** The GPU comparisons use generated QUBO and joint-replenishment families on `H100` with a five-minute cap. Time, work per iteration and memory are reported beside iteration counts. More costly replenishment steps pay off on the matched cases through fewer iterations. Include the convergence filter and CPU max-flow win on the smallest QUBO group. [H003 pp. 13–20]
- **Scope and reception.** The public November 2026 preprint establishes measured effects for its generated tasks. More general projection sets and the private discovery sequence remain open. [H003 pp. 1–3, 19–20] · [Preprint record](https://arxiv.org/abs/2611.05076v1)

<a id="anti-patterns"></a>
## Research anti-patterns

| Failure | Evidence and repair |
|---|---|
| Time the port on different hardware | H015’s C team repeats Julia on its test GPU. H009 compares Julia builds separately from C. A port comparison needs fixed inputs, source versions, target device, warm-up and the same timed work. [H015 pp. 4–5] [H009 pp. 6–9] |
| Merge the inventory experiments | The 19-million-nonzero tutorial LP gives 11,800 s to primal simplex and 26,514 s to PDLP at 10⁻⁴. The 500-million-nonzero CPU experiment has a different scaling and termination protocol and a barrier win. Separate the model records and report the tutorial’s degeneracy explanation as an intuition. [D042 pp. 12–13] [D041 pp. 15–18] |
| Copy an undated default | Recover the rule from the exact build. The January 2022 revision of the conference paper prints sufficient and necessary factors of 0.9 and 0.1. The March 2026 paper prints 0.1 and 0.9 in that order, as does the OR-Tools v9.10 schema. Settings for timed historical runs without a matching build artifact remain unverified. [D016 pp. 4–6, 19] [D041 p. 8] · [OR-Tools v9.10 parameter source](https://github.com/google/or-tools/blob/v9.10/ortools/pdlp/solvers.proto#L339-L349) |
| Infer authorship from a byline | The PDLP paper and GPU reports define how far credit can go. A first-pass code example is Legat’s Julia interface fix, merged by Yang. Another is Peng’s cuPDLPx polishing-memory repair. Attribute the recorded actions and keep methodological contributions joint where the paper does. [D041 p. 19] [H015 pp. 1–2, 7] [H009 pp. 1, 4–6] · [Julia PR 6](https://github.com/jinwen-yang/cuPDLP.jl/pull/6) · [cuPDLPx PR 120](https://github.com/MIT-Lu-Lab/cuPDLPx/pull/120) |
| Switch online using a retrospective marker | Lu–Yang and the degenerate study use reference or terminal points. To design an online rule, define a progress or activity statistic you can compute during the run and measure its errors against retrospective labels. [D033 pp. 25–27] [H008 pp. 14–16] |

<a id="trajectory"></a>
## Research trajectory

- **Before LP.** Wave-model studies supply early context. The 2019 thesis, growth paper and relative geometry develop cheap progress tests, computable reference steps and total-work accounting in other domains. The thesis prices the dense gradient remaining after the D-optimal prox is simplified. [H020 pp. 5–9] [H021 pp. 2–5] [H022 pp. 17–20, 76–78, 90–94, 123–131, 158–160] [D006 pp. 8–14] [D007 pp. 19–23]
- **CPU and theory.** The prototype and seven-author PDLP experiments test the storage and accuracy case. In the same period the sharpness, stochastic LP and displacement projects consider different proof and access conditions. Mainline minimax and online allocation continue alongside the LP work. [D041 p. 19] [D016 pp. 1–3, 8–11] [D022 pp. 13–19] [D015 pp. 2–5, 21–28] [D029 pp. 10–18] [D021 pp. 2–5] [D024 pp. 2–6]
- **GPU changes the method.** The Lu–Yang design lineage starts with device-resident Julia and a different progress test. The C team measures a shared implementation effort. The geometry work distinguishes two phases. The reflected Halpern analysis sets its reset point to the ordinary image. Prior CVs date Lu’s Chicago and MIT appointments. Both PDLP papers’ bylines tie the LP work to Google Research. [D032 pp. 1, 7–14] [H015 pp. 1–6] [D033 pp. 13–27] [H013 pp. 8–19, 26–29] [H009 pp. 1, 4–9] [D016 p. 1] [D041 p. 1] · [November CV](https://mit-lu-lab.github.io/haihao-website/files/HaihaoLu_CV_Nov_26.pdf)

<a id="latest"></a>
## Latest

The 2026 journal PDLP work measures bigger CPU runs with separate feasibility and gap requirements. Crossover treats basis recovery as its own experiment. Conic and degenerate analyses add explicit local proof conditions, and the homogeneous LP, convex QP and projection-specific lines bring different checked outputs and recurring kernels to the GPU. Peng’s November memory repair is an independently attributed maintenance trail. [D041 pp. 10–19] [H002 pp. 10–16, 24–30] [H007 pp. 16–21] [H008 pp. 10–16] [H005 pp. 7–14, 22–25] [D037 pp. 4–10, 15–25] [H003 pp. 13–20] · [Peng’s report](https://github.com/MIT-Lu-Lab/cuPDLPx/pull/120)

<a id="lineage"></a>
## Academic lineage

The chapter-level dissertation names Robert M. Freund as supervisor, identifies the papers behind Chapters 2–6 and acknowledges earlier mentorship. Lu’s prior CV identifies David Cai as his undergraduate advisor at Shanghai Jiao Tong University. Freund and Nesterov are Lu’s relative-smoothness coauthors. [H022 pp. 1–6, 17–20] [D007 p. 1] · [August 2020 CV, p. 1](https://web.mit.edu/haihao/www/haihao_sean_lu_cv.pdf)

The journal PDLP contribution statement identifies Lubin’s supervision and experiment code, and Applegate’s later leadership. Lu’s CV and Yang’s own site establish the Chicago doctoral advising relationship. Peng describes his MIT postdoctoral role. The cuPDLPx byline establishes the joint work of Lu, Peng and Yang. [D041 p. 19] [H009 p. 1] · [Dated CV](https://mit-lu-lab.github.io/haihao-website/files/HaihaoLu_CV_Nov_26.pdf) · [Yang’s account](https://jinwen-yang.github.io/) · [Peng’s account](https://zedongpeng.github.io/)

<a id="tensions"></a>
## Inner tensions

- **Adaptation and stability.** The common step and primal weight have different jobs. Reflection led the GPU team to fix the common step while continuing to adapt the weight. Reproduce the observed instability and its measured cost before carrying that choice over to a new map. [D016 pp. 4–7, 16–17] [H009 pp. 4–6]
- **A proof and a production configuration.** Use a normalized local gap or a fixed-point residual under the assumptions of its epoch proof. A theorem about the average and fixed steps describes a different run from one that also adapts its weight and step. The full CPU package’s guarantee remains open. [D022 pp. 13–19] [D032 pp. 22–24] [H013 pp. 8–11] [D041 pp. 6–9, 27–29]
- **Coverage and speed.** At 10⁻⁴ raw MIPLIB, Julia completes 377/383 and barrier 374. With presolve the counts are 381 and 383. The later reflected builds also show a faster mean with fewer completions on presolved Mittelmann. [D032 pp. 13–18] [H009 pp. 7–9]
- **Attention per student and group size.** The public September advising statement prefers at most four or five students and postdocs combined. The November roster snapshot lists six, including a co-advised doctoral student. Actual commitments and counting conventions are unconfirmed. Both documents are first-pass public records outside the paper corpus. [Advising statement, p. 3](https://mit-lu-lab.github.io/haihao-website/files/advising_philosophy.pdf) · [November roster](https://github.com/MIT-Lu-Lab/haihao-website/blob/925d3f2cec8a750ad23956d48aa29c5419103ce8/src/data/people.ts)

<a id="mentor-voice"></a>
## Mentor voice

In the solo tutorial Lu compares three updates from one point. The public teaching statement acknowledges Feynman’s explanatory example and Freund’s use of pictures. Draw a shared example and find the step the listener cannot explain. The behavior is an inference from public exposition and statements. [D042 pp. 3–4] · [Teaching statement, pp. 1–3](https://mit-lu-lab.github.io/haihao-website/files/teaching_philosophy.pdf)

<a id="roundtable"></a>
## Roundtable card

Choose the user’s output and limiting cost, then measure matched delivery and show the incumbent’s win. When first-order iteration is a candidate, require its map, statistic, anchor and original-unit check. Give additional recovery its own timer if a warm-start basis is needed. [D032 pp. 8–18] [D041 pp. 15–18] [H009 pp. 4–6] [H002 pp. 24–30] [D029 pp. 24–26]

The peer contrasts are inferences from the papers. No interpersonal dispute is established. The peer papers are first-pass comparison sources, outside Lu’s cards.

- **Qi Huangfu.** PAMI or SIP prices parallel work across or within simplex iterations. Compare those timings with one complete GPU solve. Huangfu and Lu are also cuPDLP-C coauthors. [D032 pp. 8–10, 13–18] [H015 pp. 1–2] · [Huangfu and Hall](https://webhomes.maths.ed.ac.uk/hall/HuHa13/HuHa13.pdf)
- **John J. H. Forrest.** Sprint tries a restricted set and prices omitted columns. Test that path and the full-matrix sparse-product loop on the same LP. [D016 pp. 2–3, 8–11] · [Anbil, Forrest and Pulleyblank, §2.3](https://ems.press/books/dms/248/4854)
- **Robert E. Bixby.** Test how often a gain on a newly reachable LP transfers to production, including losses by family. [D041 pp. 15–18] · [Bixby’s production LP comparisons](https://pubsonline.informs.org/doi/10.1287/opre.50.1.3.17780)
- **Ivet Galabova.** Measure presolve and reconstruction on the original LP if they change delivery. Julia’s crossover-disabled experiments time point solves. [D032 pp. 11–14] [H002 pp. 24–30] · [Galabova, §§3.3, 3.7](https://hdl.handle.net/1842/39725)

<a id="boundaries"></a>
## Honest boundary

- **Reading.** The partial cards give exact sections for the two wave papers, the subdifferential-size and unified proofs, two application or stochastic studies, and PDOT. Uncovered sections and unread editions are **not read**. The NeurIPS forum returned browser verification. The earlier study accessed Stanford’s abstract, and its slide deck, the Aalto thesis and Yang’s dissertation acknowledgments were **not read**. [H020 pp. 2, 5–9] [H021 pp. 1–5] [H019 pp. 6–10] [H018 pp. 3–5] [H016 pp. 3–8] [H017 pp. 7–10] [H001 pp. 6–8] · [Stanford program](https://isl.stanford.edu/talks/talk-schedule/fall-2026-haihao-lu/) · [NeurIPS proceedings](https://proceedings.neurips.cc/paper_files/paper/2021/hash/a8fbbd3b11424ce032ba813493d95ad7-Abstract.html) · [Aalto thesis record](https://www.finna.fi/Record/aaltodoc.123456789_134303?lng=en-gb)
- **Benchmarks.** The named protocols answer questions about reported solver versions and compared outcomes. Independent reruns, full historical settings, the rank reversal’s cause and the controller-only effect are unverified. [D016 pp. 8–11, 15–19] [D032 pp. 11–18] [H009 pp. 6–10]
- **Authorship and tacit practice.** The two PDLP papers are multi-author and Google’s deployment code is distinct from research authorship. cuPDLP-C is a shared Cardinal Operations and university collaboration. The Julia and reflected designs are joint. Unassigned roles, private idea order, stillborn prototypes and personal responses to criticism remain unknown. The advising essay is public intention. The method record leaves implementation of those advising intentions, including meeting frequency, draft or supervision routines and a benchmark-before-proof rule, unverified. [D041 pp. 1–2, 12–13, 19] [H015 pp. 1–2, 7] [D032 p. 1] [H009 pp. 1, 4–6] · [Advising statement, pp. 2–3](https://mit-lu-lab.github.io/haihao-website/files/advising_philosophy.pdf)
- **Earlier validation.** The 2026-11-30 baseline reports a five-item test that tied at 7 points each and a task with one supported and zero fabricated grounds. Those results apply to the earlier version.

<a id="corrections"></a>
## Corrections from the full texts

- The MIT dissertation was previously known from its catalogue and abstract. The current card covers the front matter, Chapters 1–6, Appendix A and Appendix B, with no unread chapter. [H022 pp. 1–6, 17–191, 193–211]
- Lu and Yang’s reflected Halpern algorithm tests the ordinary residual at z, then reuses T(z) as its restart point. The cuPDLPx paper specifies the ordinary residual, and the tagged release supplies implementation evidence for its own restart point. [H013 pp. 8–11, 26–28] [H009 pp. 4–6] · [Versioned restart evidence](#method-1)
- The January 2025 abstract’s summary of three unpolished completions is superseded. The January 2025 table reports eight polished and two unpolished completions. The March 2026 result also reports eight and two under its own acceptance tests and clock. Use the March results for the current claim. [D041 pp. 15–18] · [January 2025 abstract, p. 1](https://arxiv.org/pdf/2501.07018v1#page=1) · [January 2025 Table 3, p. 15](https://arxiv.org/pdf/2501.07018v1#page=15)
- The exact-input crossover theorem and finite-tolerance basis results answer different questions. Use the former for the assumptions behind the guarantee and the latter to size a measured delivery trial. [H002 pp. 10–16, 24–30] · [Crossover evidence](#anatomy-crossover)

<a id="card-key"></a>
## Card key and coverage

The [publication audit](../sources/publications/scholar.md) reconciles DBLP PID 195/5538, Lu’s homepage and November CV with the machine-readable publication list [works.json](../sources/publications/works.json). Lu’s MIT affiliation and the PDLP and cuPDLP bylines identify the intended author. Google Scholar’s HTTP 429 robot check on 2026-12-01 left its linked profile unreadable (0 rows). Citation counts and the complete profile ranking remain unknown. [D041 p. 1] [H009 p. 1]

The coverage row has 65 indexed works, 65 extracted open texts, 58 full cards, seven partial cards, zero abstract-only, zero metadata-only or unreadable, zero skipped, zero book-material cards and 103 verified quotations. The census records the card IDs, batches and reading depth. [Card census](07-paper-cards.md)

| Card and read edition | Public locator |
|---|---|
| [D016 p. 1], January 2022 revision of the NeurIPS 2021 paper | [arXiv:2106.04756v2](https://arxiv.org/abs/2106.04756v2) |
| [D022 p. 1], indexed preprint edition of the journal sharpness article | [arXiv:2105.12715v4](https://arxiv.org/abs/2105.12715v4) |
| [D029 p. 1], indexed preprint edition of the infeasibility article | [arXiv:2102.04592v1](https://arxiv.org/abs/2102.04592v1) |
| [D032 p. 1] and [D033 p. 1], indexed preprint editions of the Julia solver and geometry articles | [arXiv:2311.12180v4](https://arxiv.org/abs/2311.12180v4) · [arXiv:2307.03664v2](https://arxiv.org/abs/2307.03664v2) |
| [D034 p. 1], indexed preprint edition of the marketing article | [arXiv:2312.01035v2](https://arxiv.org/abs/2312.01035v2) |
| [D036 p. 1] and [D037 p. 1], PDQP and cuPDQPx | [PDQP’s indexed preprint](https://arxiv.org/abs/2311.07710) · [arXiv:2610.38706v1](https://arxiv.org/abs/2610.38706v1) |
| [D041 p. 1], March 2026 preprint edition of the journal PDLP article | [arXiv:2501.07018v2](https://arxiv.org/abs/2501.07018v2) |
| [D042 p. 1], Lu’s solo tutorial, with PDF pagination | [arXiv:2403.14535v1](https://arxiv.org/abs/2403.14535v1) |
| [H002 p. 1], preprint edition of the crossover article | [arXiv:2409.14715v2](https://arxiv.org/abs/2409.14715v2) |
| [H003 p. 1], [H005 p. 1] and [H008 p. 1], reformulation, embedding and degenerate analysis | [arXiv:2611.05076v1](https://arxiv.org/abs/2611.05076v1) · [arXiv:2610.17695v1](https://arxiv.org/abs/2610.17695v1) · [arXiv:2602.10436v1](https://arxiv.org/abs/2602.10436v1) |
| [H009 p. 1], [H011 p. 1], [H013 p. 1] and [H015 p. 1], cuPDLPx, survey, Halpern LP and C port | [arXiv:2507.14051v4](https://arxiv.org/abs/2507.14051v4) · [arXiv:2506.02174v1](https://arxiv.org/abs/2506.02174v1) · [arXiv:2407.16144v2](https://arxiv.org/abs/2407.16144v2) · [arXiv:2312.14832v2](https://arxiv.org/abs/2312.14832v2) |
| [H022 pp. 1, 17], PhD dissertation | [MIT DSpace, handle 1721.1/122272](https://hdl.handle.net/1721.1/122272) |

Pages use the indexed edition for each card. Use the method entries for page-level evidence and the locators above to identify the edition.

<a id="sources-first-pass"></a>
## Public statements and process sources

The dated CV, Lu’s essays and the joint Google retrospective document career dates, stated rationale and the collaboration. A versioned repository entry or issue supports the named actor’s recorded decision. Card pages support the conclusions about papers. [H022 pp. 1, 17–20] [D041 p. 19] [H009 pp. 1, 4–6] · [November CV](https://mit-lu-lab.github.io/haihao-website/files/HaihaoLu_CV_Nov_26.pdf) · [Joint Google retrospective](https://research.google/blog/scaling-up-linear-programming-with-pdlp/)
