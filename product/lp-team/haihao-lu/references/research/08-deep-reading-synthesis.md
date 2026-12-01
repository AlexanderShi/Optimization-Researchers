# Haihao Lu · Deep-reading synthesis

2026-12-01

## Coverage

The 22 batches cover 65 distinct works. The digests record 58 full cards, 7 partial cards, and zero abstract, metadata or unreadable cards. The chapter-level MIT dissertation card is full. All 65 works in the reading index have extracted text. The count uses the recorded level, including cards whose headers identify appendices or other sections that were skimmed. [D016 pp. 1–11] [H001 pp. 1–3, 6–8, 17–19] [H022 pp. 17–20, 193–211] · [Card census](07-paper-cards.md) · [Evidence ledger](09-evidence-ledger.md)

Google Scholar’s HTTP 429 robot check on 2026-12-01 prevented reading the profile. The bibliography audit used DBLP, the author’s homepage and the November CV. The counts below describe that audited corpus. They leave Scholar coverage and citation rankings unconfirmed. [D022, c07 batch header] [Publication audit](../sources/publications/scholar.md)

Method counts use distinct card IDs per digest relation. A survey can record a statement or relay practice, and two publications of the same solver can each have a card. The four-way test uses independent projects or distinct bodies of practice when it tests recurrence. Pages refer to the extracted editions specified in the cards. [D016 pp. 1–3] [D041 pp. 1–3, 19] [H011 pp. 23–24, 27–33]

## Evidence per existing method

| Existing method | Evidence | Variant | Contradiction | Anchors for practice |
|---|---:|---:|---:|---|
| 1 · Replace the restart statistic when the machine or iteration changes | 12 | 12 | 0 | CPU reference, GPU KKT rule and an ordinary-map residual inside a reflected iteration. [D041 pp. 6–9, 19] [D032 pp. 7, 9–11] [H013 pp. 8–11, 26–28] [H009 pp. 4–6] |
| 2 · Define completion by the LP output the caller needs | 14 | 24 | 0 | Point acceptance and polishing, certificate checks, and basis recovery. [D041 pp. 10–12, 15–18] [D029 pp. 24–26] [H002 pp. 10–16, 24–30] [H005 pp. 22–25] |
| 3 · Separate the time to identify variables from the rate after identification | 6 | 10 | 0 | Two homogeneous error bounds, separately testable geometry and a degenerate extension. [D033 pp. 4–5, 13–27] [H013 pp. 12–19] [H008 pp. 10–16] |
| 4 · Choose a formulation by the operation that limits the whole LP solve | 14 | 28 | 0 | A resident sparse-product loop, a measured cost of tying decisions and a formulation that exchanges product work for projection work. [D032 pp. 8–10, 13–18] [D034 pp. 19–24, 31–42] [H003 pp. 13–20] |

### Method 1 · Restart statistics and the iterate they measure

- **Practice addition.** In a port, record the inner map, the progress statistic and its argument, and the new anchor. CPU PDLP compares current and averaged candidates with a normalized local gap whose trust-region computation has sequential work. Lu and Yang’s Julia GPU solver compares those candidates with weighted KKT error on device. In their fully reflected Halpern scheme, the inner map is `2T − I`, the progress test uses the P-norm of `z − T(z)`, and the new anchor is `T(z)`, the ordinary PDHG image. cuPDLPx uses that same ordinary-map residual in its practical progress tests. The convex-QP split retains this distinction with an augmented state. [D022 pp. 26–28] [D032 pp. 7, 9–11] [H013 pp. 6, 8–11, 26–28] [H009 pp. 4–6] [D037 pp. 8–13]
- **Say–do.** Lu and Yang give the cost rationale and implement the alternative in Julia. Lu, Peng and Yang explain and implement the change after reflection jointly. The CPU precedent is team practice, with the practical restart and weight rules credited to Oliver Hinder. Use the Julia appendix to justify the fixed-step, average-iterate scheme it analyzes, and use the Halpern analysis for its own map and fixed parameters. [D032 pp. 7, 9–11, 22–24] [H009 pp. 4–6] [H013 pp. 8–11, 26–28] [D041 p. 19]

### Method 2 · Acceptance for a point, basis or ray

- **Practice addition.** Keep an acceptance record with the object, the tested units and the residual or rank checks. The Julia study evaluates points in the input LP’s unpreconditioned coordinates and disables barrier crossover. In the presolved arm those coordinates belong to the reduced LP. The large CPU PDLP study gives separate feasibility and objective-gap targets on rescaled LPs, maps feasibility back to original units, and retests the combined point after bounded primal and dual polishing. Under that study’s targets, the polished configuration finished eight of eleven and the baseline finished two. Liu and Lu use primal and dual pushes before completing the rank. Their theorem assumes a full-row-rank matrix and an exact optimal primal–dual pair. Their finite-tolerance experiments give separate vertex statuses by starting accuracy. [D032 pp. 11–14] [D041 pp. 10–12, 15–18] [H002 pp. 10–16, 22–30]
- **Say–do.** The GPU survey states the point-only scope and the need for crossover in basis-dependent work. The Julia paper and the Liu–Lu crossover study put those scopes into separate tests. The joint ray analysis checks whether a reported direction passes the scaled certificate inequalities. The Lu–Tang embedding paper records status-consistent detections separately from numerical optimal exits. Its detection count includes presolve and ambiguous statuses consistent with the known status. Its ray test is specified separately. [H011 pp. 15–16, 34–36, 39] [D032 pp. 12–14] [H002 pp. 10–16] [D029 pp. 24–26] [H005 pp. 22–23, 24–25]

### Method 3 · Identification and the subsequent rate

- **Practice addition.** Log a persistent activity marker separately from the residual. Lu and Yang distinguish a margin and an approach-system error bound from the error bound after identified columns are removed. Their two-parameter LP moves the delay and the tail slope separately. The degenerate analysis protects strict signs, drives the multipliers for slack constraints to zero, and allows weakly active coordinates to change status within the identified set. Its enlarged system is a comparison object in the proof. The algorithm continues to evaluate the original residual and run the original updates. [D033 pp. 4–5, 13–27] [H008 pp. 10–16, 36–42]
- **Say–do.** Lu’s tutorial asks for a geometric explanation beyond global Hoffman conditioning. The joint LP analyses supply a retrospective activity check and separate local error bounds for ordinary and restarted Halpern PDHG. The later degenerate analysis strengthens the geometry evidence at a broader problem class. The plotted markers use information from a reference or terminal point. A solver trigger based on those markers still needs a test available during the run. [D042 pp. 5, 13] [D033 pp. 25–27] [H013 pp. 12–19] [H008 pp. 14–16]

### Method 4 · Reformulation and the cost of the full solve

- **Practice addition.** Measure the objective loss from restricting an application model and the cost of the resulting solve separately. In the joint marketing study, tying customer decisions trades objective value for a smaller model. The paired experiments compare that value at roughly matched solve times and retain the volume-only dual-simplex win. In the joint reformulation study, the QUBO edge representation and the replenishment projection change different kernels. Replenishment steps became more expensive, and fewer steps reduced solve time. The step-count comparison uses instances where the general solver converged. Report that selection rule beside the matched work counts. [D034 pp. 29–42] [H003 pp. 10–20]
- **Say–do.** Lu and Yang explain the memory and parallelism rationale with kernel measurements and test resident LP solves across size and accuracy. In the presolved MIPLIB arm at nominal 10⁻⁸, barrier solved 383 of 383 at a 5.03 s shifted geometric mean, while cuPDLP.jl solved 373 at 22.13 s, under the paper’s respective native point tests. The CPU paper credits Lu with the initial prototype, the choice of PDHG jointly with Brendan O’Donoghue, and the diagonal preconditioner’s design and implementation. The C/CUDA port’s comparison on the same `H100` measures the joint port at the stated clock boundary. [H011 pp. 4–7, 15–19] [D032 pp. 8–10, 12–18] [D041 pp. 13–19] [H015 pp. 1–5]

## Variants and contradictions

- **Method 1.** Keep the objective-floor test from growth-based convex minimization as an earlier variant. The solver there can observe the remaining gap above a known strict lower bound. In convex QP, a smoothed gap supplies the fixed-window contraction, while the adaptive prototype chooses a current or averaged candidate by relative KKT error. State the test that schedules the run and the one used in the theorem. [D006 pp. 8–14, 17–23] [H022 pp. 31–40, 44–54] [D036 pp. 6–12, 23–27]
- **Method 2.** Extend the acceptance record to geometry or applications where the delivered object requires a separate reconstruction. The transport variant repairs marginals before scoring the plan. The feasibility-pump variant supplies a rounded candidate to the integer-feasibility check, and consumes part of its wall clock in CPU rounding. Their reports bound what a point-only LP timing can establish. [H001 pp. 7–8, 17–19] [H004 pp. 16–20]
- **Method 3.** A crossover trace can revisit a partition before the final identification. Its affine-phase geometry describes motion while the branch is valid. A conic local theorem supplies a tail rate and a retention argument for starts in its neighborhood. Entry time is a separate open quantity there. Keep these as variants when annotating a trace. [H002 pp. 6–10, 20–23] [H007 pp. 16–21, 33–34]
- **Method 4.** The homogeneous embedding preserves sparse products by placing two-sided bounds in box cones, at the cost of scalar projection solves. The convex-QP implementation uses a different split to avoid the coupled quadratic prox and tests a separate elementwise path for diagonal curvature. Both make the added work visible to the benchmark. [H005 pp. 7–14, 27–29] [D037 pp. 4–7, 15–21, 28–31]
- **Contradictions.** The digests record zero Method 1–4 contradictions. Carry the fixed-parameter proof domain, native tolerance differences and versioned clocks into any added evidence. The chapter-level card resolves the baseline reading gap for the MIT dissertation, covering Chapters 1–6 and Appendices A–B. [D032 pp. 12–14, 22–24] [H013 pp. 26–29] [D041 pp. 15–18] [H022 pp. 17–191, 193–211] · [Reading-status correction](09-evidence-ledger.md#corrections)

## Promotions

Keep the four core methods. The strongest recurring candidates provide qualified additions to them. Here are the four checks on the candidates with three cards that came closest. [D015 pp. 12–17] [H007 pp. 13–21] [H008 pp. 11–13, 36–42] [D001 pp. 2, 4–7] [D003 pp. 8–9, 17–19] [D004 pp. 15–18, 36–38] [D018 pp. 20–25] [D021 pp. 8–9, 18] [D031 pp. 8–16]

| Candidate | Cross-project recurrence | Say–do consistency | Executable steps beyond a generic instruction | Exclusivity and decision |
|---|---|---|---|---|
| Establish where the local error bound applies | Three full cards cover stochastic LP blocks, conic splitting and degenerate active sets. [D015 pp. 12–17] [H007 pp. 13–21] [H008 pp. 11–13] | Their expressed localization requirements match the proofs. A common personal procedure for testing a solver online remains unconfirmed. [D015 pp. 12–17] [H007 pp. 16–21] [H008 pp. 14–16] | Fix the comparison set and radius, then control block displacements, establish local retention or rule out a late crossing as appropriate. [D015 pp. 12–17] [H007 pp. 18–21] [H008 pp. 36–42] | Domain retention is a standard obligation for local analysis. These specific constructions deepen Method 3’s proof step. [D033 pp. 14–24] [H008 pp. 11–13, 36–42] |
| Verify local transfer under reformulation | Three full cards cover two projects. The two deletion-surrogate cards repeat the same research line. [D001 pp. 2, 4–7] [D003 pp. 8–9] [D004 pp. 15–18] | These papers show the local arguments. A personal LP research rule stated and used in both settings remains unconfirmed. [D001 pp. 2–7] [D003 pp. 8–9, 17–19] [D004 pp. 15–18, 36–38] | Write down the local target and prove a lift of perturbations or exact agreement on one local surrogate. [D001 pp. 3–7] [D003 pp. 8–9, 17–19] [D004 pp. 15–18] | The concrete constructions belong to landscape analysis and statistical tuning. Their distinct use in first-order LP remains an open transfer. [D001 pp. 7–9] [D004 pp. 15–18] [H003 pp. 3–9] |
| Compare a replacement step’s defect to the contraction margin | Three full minimax cards share the device. The ODE construction and its later use form one related line, while the explicit–implicit comparison uses a resolvent. [D018 pp. 20–25] [D021 pp. 8–9, 18] [D031 pp. 8–14] | Lu’s sole-authored ODE work states the transfer issue and the collaborations derive concrete tests. LP solver practice for the same defect argument remains unconfirmed. [D018 pp. 4–5, 20–25] [D021 pp. 8–9, 18] [D031 pp. 8–14] | Calculate both the contraction margin and the error of the cheaper update in the same metric. Check that the defect decays with the state scale. [D018 pp. 20–25] [D021 p. 18] [D031 pp. 11–16] | The evidence establishes a device for smooth minimax, with regularity and step-size conditions. Keep it as adjacent proof craft. [D018 pp. 20–25] [D021 pp. 8–9] [D031 pp. 5–7, 9–14] |

## New heuristics

These four proposals are refinements of existing steps in the LP lens. Each has an executable test and independent recurrence. The supporting papers establish the particular practices below. The imperative is an inference for a new solver or proof. [D016 pp. 18–19] [D037 pp. 7–10, 14, 18, 20] [D029 pp. 16–18] [H013 pp. 20–26] [H018 pp. 3–5] [D014 pp. 4–5, 9–12]

1. **Check what else changes when removing an update.** Draw the dependency from the event being removed to each feedback update and output check it calls. CPU PDLP’s ablation separates an affected update’s schedule. The cuPDQPx implementation adds early exit checks while preserving its restart grid. For a proposed test, vary exit-check frequency on a fixed restart grid and log both event counts and time to acceptance. PDQP’s crossed restart and momentum tests give another way to compare coupled enhancements. Integrate into Workflow C. [D016 pp. 18–19] [D037 pp. 14, 18, 20] [D036 pp. 23–25]
2. **Derive the moving-frame iteration before borrowing feasible sharpness.** Derive the displacement accumulated by the actual map. Identify where the projection branches agree with those of a feasible comparison problem and verify the recurrence for the translated state. Use that problem’s boundedness or sharpness argument, then check the ray independently in original coordinates. The ordinary and restarted Halpern analyses both make this reduction, under different update conditions. Add the proof check to the existing ray heuristic. [D029 pp. 10–13, 16–24] [H013 pp. 19–26]
3. **Derive the diagnostic metric from the actual update and check its null directions.** Rearrange one step into a proximal inclusion and identify the iterate at which its residual witness lives. If the metric is singular, prove that the iteration and the estimate are well defined in its range or quotient, and check which returned coordinates a zero seminorm can hide. Keep the original output tests alongside the diagnostic. The common splitting proof, the QP split and the degenerate analysis supply distinct instances. Add to the proof step of Method 1. [H018 pp. 3–5] [H019 pp. 8–10] [D037 pp. 7–10, 19–20] [H008 pp. 23–29, 36–38]
4. **Maintain the transformed state by an exact recurrence.** Name the product or aggregate the next step consumes. Transform the recurrence algebraically, reuse products already formed, and compare the resulting state with direct recomputation on identical steps or sample draws. Count initialization, refresh work and the memory needed to retain the state. Lu and Freund maintain the substitute gradient by a row correction. The GPU QP collaboration carries `Qw` from the shared extrapolated product. Attach this to Method 4’s kernel accounting. [D014 pp. 4–5, 9–12] [D037 pp. 6, 17–18, 29]

## Candidate pool

The digests contain 59 candidate entries. Grouping by operation yields 42 clusters, including two held out. Four open clusters supply the heuristic proposals above. The other 36 open clusters stay in the pool below. Count is the number of digest cards with the candidate. Related support from a card’s proof or transfer fields appears in the relevant method or heuristic and does not change this count. [D001 pp. 2, 4–7] [D003 pp. 8–9, 17–19] [D004 pp. 15–18, 36–38] [D016 pp. 18–19] [D037 pp. 14, 18, 20] · [Card census](07-paper-cards.md)

| Recurring candidate | Count | Disposition |
|---|---:|---|
| Verify local transfer under reformulation | 3 | Two projects. Keep the factor lift and exact deletion surrogate as examples of different local obligations. [D001 pp. 2, 4–7] [D003 pp. 8–9, 17–19] [D004 pp. 15–18, 36–38] |
| Implement a hidden threshold through the payment mechanism | 2 | Auction execution under the stated observability and payment assumptions. [D005 pp. 5–8, 11] [D011 pp. 12–13] |
| Learn from the proposal before applying the capacity gate | 2 | Base and regularized online allocation. The journal treatments corroborate the mechanism within that program. [D011 pp. 7–8, 11–12] [D017 pp. 6–8] [D024 pp. 10–12] [D035 pp. 12–16] |
| Derive the rank weights from the sampling rule | 2 | Batch-ranked loss and weak-learner search. [D012 pp. 3, 8, 11] [D013 pp. 11–18, 21–24] |
| Correct momentum with the previous fitting error | 2 | The thesis and paper document one boosting project. [H022 pp. 169–182, 184–187] [D009 pp. 4–5, 12–17] |
| Match ODE resolution to the missing dynamics | 2 | Smooth minimax examples with a shared modified-flow construction. [D018 pp. 4, 11–15] [D021 pp. 2, 5–8, 11–12] |
| Compare a replacement step’s defect to contraction margin | 3 | Adjacent smooth minimax proof device. [D018 pp. 20–25] [D021 pp. 8–9, 18] [D031 pp. 8–16] |
| Charge the unserved tail to the resource that triggers the guard | 2 | Comparator choice in online procurement and allocation. [D023 pp. 10–12, 18–19] [D024 pp. 14–16, 44–45] |
| Establish where the local error bound applies | 3 | Add the distinct localization arguments to Method 3. [D015 pp. 12–17] [H007 pp. 7–8, 13–21] [H008 pp. 11–13, 36–42] |
| Stress a reduced model after changing regime | 2 | Early wave-model papers. Use as trajectory context. [H020 pp. 6–9, 11–12] [H021 pp. 4–8] |

| Single-card candidate | Count | Disposition |
|---|---:|---|
| Measure a proof obstruction | 1 | Finite alignment measurements for accelerated greedy coordinates. [D002 pp. 10–15] |
| Run coarse and target-accuracy tracks together | 1 | Method 1 variant with a known objective floor. [D006 pp. 8–14, 17–22] |
| Construct a radial reference from squared oracle size | 1 | Earlier convex mirror-descent design. [D008 pp. 14–16, 18–19] |
| Check ideality after sharing coefficients | 1 | Coupled auction MIP relaxation. [D010 pp. 5–6, 13–15] |
| Share one bandit query across step-size experts | 1 | Online procurement. [D023 pp. 9–11, 13, 27–29] |
| Rewrite the implicit step through its envelope | 1 | Exact minimax reformulation, distinct from a bound on an approximation defect. [D025 pp. 8–15] |
| Take the minimum of separate control outputs | 1 | Budget and return-on-spend pacing. [D026 pp. 6–10, 19] |
| Preserve signed symmetry when fitting a secant matrix | 1 | Quasi-Newton minimax design. [D027 pp. 6–10] |
| Measure the batch size at which throughput crosses over | 1 | A Method 4 comparison on one solver system and scenario family. [D030 pp. 10–11] |
| Mix integral responses at a binding dual breakpoint | 1 | Delivery of ranked lists under an expected floor. [H014 pp. 18–20, 39–42] |
| Prove sharpness with native box bounds | 1 | Application-specific support for Methods 3 and 4. [D034 pp. 25–26, 51–55] |
| Scale mirror prices to preserve projection order | 1 | Sorted-prefix projection in online allocation. [D035 pp. 18–21, 33–35] |
| Construct a rank correction from the convex slack | 1 | Low-rank SDP technique. [H012 pp. 24–27] |
| Test dual locality and primal initialization separately | 1 | Low-rank SDP proof boundaries. [H012 pp. 15–18, 24–26] |
| Pair separate rate terms with separate hard instances | 1 | Convex-QP proof technique for a specified span class. [D036 pp. 20–23] |
| Profile a reliability target before differentiating cost | 1 | Robust dispatch and coverage calibration. [D038 pp. 5–10, 20–22] |
| Use synthetic task signals in solver benchmarks | 1 | Portfolio solver experiment. [D039 pp. 3–5] |
| Difference cumulative tight rows to bound support | 1 | Sparse robust decision rules. [D040 pp. 12, 35–36, 39–40] |
| Compare at a matched correction target | 1 | Assessment error at comparable development slopes. [D043 pp. 22–23, 47–50] |
| Turn affine-phase drift into a feasible search direction | 1 | Basis-recovery practice for Method 2. [H002 pp. 8–13, 22–23] |
| Obtain a sharpness constant from a vertex-value lattice | 1 | Reformulated QUBO proof under its input assumptions. [H003 pp. 23–29] |
| Guard batched propagation by its exact closure | 1 | Feasibility-pump design in MIP. [H004 pp. 11–14] |
| Overlap seeded solves with CPU rounding | 1 | Feasibility-pump implementation. [H004 pp. 16–20] |
| Preserve positive pairing in the embedding | 1 | Exact-operator analysis with a specified initialization. [H005 pp. 14–16] |
| Tie the inner tolerance to the outer residual | 1 | Outer stationarity in nonconvex QP. [H006 pp. 9–11] |
| Invert the feedback filter for the regret proof | 1 | Auction pacing theory for the stated feedback and objective. [D020 pp. 13–18, 36–38] |

## Technique inventory

The digest fields contain 254 proof or implementation entries and 183 transferable entries. The proof field can also mark a proof as unavailable. Related entries below are grouped by the operation they perform. Counts of entries describe the digest fields, and the citations give concrete places to see the operation. [D032 pp. 8–10, 22–24] [D039 pp. 1–2, 5–6, 8] [H018 pp. 3–5] [H022 pp. 17–20]

### Proof devices

| Device family | Operation and evidence |
|---|---|
| Local error bounds and identification | Translate to a cone or a reduced KKT system, protect strict signs with a margin, and justify retention or the last crossing. For a random block, contain the gap ball and budget failure across restarts. [D015 pp. 10–17] [D033 pp. 13–24] [H007 pp. 6–8, 13–21] [H008 pp. 10–13, 33–42] |
| Metric inclusion and telescope | Recover the metric from the optimality conditions, telescope distances or evaluate a current-iterate witness, and handle a singular metric on its quotient when required. [D029 pp. 8–9] [H018 pp. 3–5] [H019 pp. 8–12] [D037 pp. 6–10] |
| Epoch contraction and work | Couple the inner-rate bound with sharpness or objective growth, control anchor motion and count discarded or auxiliary work. Restart bounds depend on which gap and iterate the theorem controls. [D006 pp. 8–14, 17–24] [D022 pp. 13–19] [D032 pp. 22–24] [D036 pp. 7–12] [H013 pp. 8–11] |
| Displacement and embedding | Construct a displaced comparison orbit or a skew-symmetric homogeneous inclusion. Derive the feasibility or ray branch, then verify sign and scaling conditions on the returned object. [D029 pp. 10–24] [H013 pp. 19–26] [H005 pp. 7–10, 14–16] |
| Exact reduction and rank | Lift local perturbations after rank repair, respect structural zeros and certify rank on the reduced system. In robust inventory, differences of tight prefix rows yield disjoint supports for counting. [D001 pp. 3–9] [D004 pp. 34–35] [H002 pp. 11–16] [D040 pp. 10–12, 30–36] |
| Curvature and surrogate sensitivity | Certify reference curvature or an oracle-size envelope and price the resulting prox. For deletion sensitivity, exploit inverse conjugate Hessians, rank-one downdates and the active-face derivative. [D007 pp. 4–11] [D008 pp. 6–9, 14–18] [D003 pp. 4–9, 23–26] [D004 pp. 15–18, 36–38] |
| One-step defects, singular modes and hard cases | Bound the replacement step in the same norm as the contracting map. Use an exactly soluble mode or a hard instance to test the appropriate term in a rate. [D018 pp. 13–15, 20–25] [D021 pp. 6–9, 15–18] [D031 pp. 8–16] [D022 pp. 19–25] [D036 pp. 20–23] |
| Sampling, prices and budget invariants | Count inclusion probabilities to identify the sampled objective or expected update. In a separate online line, apply a pathwise spending guard and a dual comparator supported on the resource that stops the run. [D012 pp. 3–5, 11–15] [D013 pp. 11–18] [D023 pp. 10–13, 18–20] [D024 pp. 14–20, 44–47] |
| Asymptotics and closure in the early physics work | Isolate the resonant terms or derive a correlation from a modal closure, then check a distinct observable against the full-chain simulations. [H021 pp. 2–5, 9] [H020 pp. 5–7] |

### Design moves

- **Reduce what the matrix operation has to do.** Keep native bounds in inexpensive projections. Replace row products by reductions and broadcasts when the incidence pattern permits it. For other couplings, recover a cheap projection or an explicit split and count its cost. [D034 pp. 19–24] [H001 pp. 6–7] [H003 pp. 10–18] [D037 pp. 6–7, 15–18]
- **Carry just enough state to make an exact update cheap.** Cache the prediction-derived aggregate, batch a lazy affine recurrence between refreshes, carry the quadratic product or reuse the ordinary PDHG image. Each saves a specified recomputation, with an initialization or memory cost to account for. [D014 pp. 4–5, 9–12] [D015 pp. 23–25, 34–35] [D037 pp. 17–18, 29] [H013 pp. 6, 8–11, 27]
- **Choose the placement of sparse work and checks.** Compare CPU shards balanced by nonzeros, a device-resident sparse loop and a compiled batched program. State what data cross the host device boundary and how often the diagnostics execute. [D041 pp. 12–13] [D032 pp. 8–11] [D030 pp. 6–11] [H004 pp. 16–17]
- **Keep step control, monitoring and completion explicit.** Separate common step size from primal weight, specify the restart signal and anchor, and recover the output through the appropriate check or repair. Where an operation updates only after a restart, record that dependency in its ablation. [D016 pp. 3–7, 18–19] [H009 pp. 4–7] [D041 pp. 10–12] [H002 pp. 11–16] [H001 pp. 7–8]

### Experiment and evaluation protocols

- **Hold the comparison together.** Match inputs, hardware, presolver, starting point and time boundary where the question is a port or an ablation. Test coupled switches with crossed arms or an independent check schedule. A bundled comparison measures the bundle. [H015 pp. 4–5] [D036 pp. 23–25] [D037 pp. 14, 18, 20] [H009 pp. 6–9]
- **Check the delivered object and keep the denominator visible.** Report native criteria, common units, solved counts and timeout treatment. Print paired-work metrics beside all-instance time, and state how numerical error, memory and unfinished runs enter each quantity. Put the setup, presolve and recovery costs in their named clocks. [D032 pp. 11–16, 24–26] [D041 pp. 13–18, 30] [D037 pp. 19–25, 28–31] [H005 pp. 22–25]
- **Record where the trajectory changes.** Show a residual and a persistent-activity marker on common axes, vary the geometric quantities independently, and preserve traces that stay flat or fail to enter a visible linear regime within the run. For ray comparisons, log the certificate error and the support change. [D033 pp. 4–5, 25–27] [H008 pp. 14–16] [H011 pp. 31–33] [D029 pp. 24–26]
- **Measure the caller’s loss beside solve cost.** Compare the objective effect of tying decisions on the same customers, measure risk curves and the delivered tuning value on matched paths, or check feasibility and later user outcomes on a delivered list. These adjacent studies show why a numerically defensible score and the action it supports deserve separate columns. [D034 pp. 31–42] [D003 pp. 12–13, 35–36] [H014 pp. 18–24, 36–42] [D038 pp. 12–16, 22–23]

### Writing moves

- **Put a falsifiable example before the theorem.** Draw neighboring updates from the same start, or put the only two quantities thought to control delay and slope on independently variable axes. Reuse that example when the proof explains the difference. [D042 pp. 3–4] [D033 pp. 2–6, 17–19] [H013 pp. 2–3, 6–7] [H008 pp. 1–4, 12–14]
- **Give implementation and proof their own specifications.** Present the cost or data-flow diagram, provide simultaneous views of the production loop and the theorem’s simplified update, and put assumptions beside each guarantee. [D032 pp. 2–3, 9, 22–24] [D037 pp. 4–18] [D041 pp. 6, 10–12, 27–29]
- **Let the table delimit the claim.** Put distinct work units, inclusion rules and limiting rows beside the result, then name who did what where the contributions statement gives individual credit. [D015 pp. 2–4, 21–25] [H003 pp. 13–15, 18–20] [H005 pp. 24–29] [D041 pp. 17–19]

## Trajectory as seen in the full texts

Five-year bins use the recorded work year and one primary topic per card. The 2025–2029 bin includes only entries dated through 2026. D020 and H001 stay undated in this tally, which uses the recorded year. [D020 p. 1] [H001 p. 1] · [Card census](07-paper-cards.md)

| Period and number of works | Topics and card census |
|---|---|
| 2010–2014 · 1 | Wave dynamics 1. [H021 p. 1] |
| 2015–2019 · 10 | Wave dynamics 1. [H020 p. 2] First-order optimization and statistical learning 8. [D001 p. 1] [D002 p. 1] [D003 p. 1] [D004 p. 1] [D006 p. 1] [D007 p. 1] [D008 p. 1] [H022 pp. 17–20] Online allocation, auctions and marketing 1. [D005 p. 1] |
| 2020–2024 · 30 | First-order optimization and statistical learning 5. [D009 p. 1] [D012 p. 1] [D013 p. 1] [D014 p. 1] [D019 p. 1] Online allocation, auctions and marketing 8. [D010 p. 1] [D011 p. 1] [D017 p. 1] [D023 p. 1] [D024 pp. 1–2] [D026 p. 1] [D028 p. 1] [H014 p. 1] Minimax 5. [D018 p. 1] [D021 p. 1] [D025 p. 1] [D027 p. 1] [D031 p. 1] First-order LP 8. [D015 p. 1] [D016 p. 1] [D022 p. 1] [D029 p. 1] [D042 p. 1] [H013 p. 1] [H015 p. 1] [H019 p. 1] Extensions and shared splitting 2. [D030 p. 1] [H018 p. 1] Robust and stochastic applications and valuation 2. [H016 p. 1] [H017 p. 1] |
| 2025–2029 · 22 through 2026 | Online allocation and marketing 2. [D034 p. 1] [D035 p. 1] First-order LP 9. [D032 p. 1] [D033 p. 1] [D041 p. 1] [H002 p. 1] [H003 p. 1] [H005 p. 1] [H009 p. 1] [H010 p. 1] [H011 p. 1] Extensions and shared splitting 8. [D036 p. 1] [D037 p. 1] [D039 p. 1] [H004 p. 1] [H006 p. 1] [H007 p. 1] [H008 p. 1] [H012 p. 1] Robust applications and valuation 3. [D038 p. 1] [D040 p. 1] [D043 p. 1] |
| Undated · 2 | Online allocation and pacing 1. [D020 p. 1] Extensions and shared splitting 1. [H001 p. 1] |

- **Early optimization.** The dissertation and papers on growth, relative smoothness and boosting start from a costly step or a missing regularity condition. They use a computable progress measure or tractable reference problem, then price the operation that remains. The dissertation’s D-optimal example prices the dense gradient as well as the cheap reference step. The earlier wave cards give context for the corpus and the method evidence for this lens begins with optimization. [H020 pp. 5–7] [H021 pp. 2–5] [H022 pp. 17–20, 76–78, 90–94, 123–131, 158–160] [D006 pp. 8–14] [D007 pp. 10–11, 19–23]
- **LP theory and CPU solver development.** The 2021 PDLP prototype tests whether a sparse-product iteration can deliver practical LP accuracy. Work in the same period examines stochastic row and column access, restart complexity from sharpness, and how a divergent trajectory can furnish a certificate. The online allocation and minimax programs continue in parallel. [D015 pp. 2–5, 21–28] [D016 pp. 1–3, 8–11] [D022 pp. 13–19] [D029 pp. 10–18] [D021 pp. 2–5] [D024 pp. 2–6]
- **GPU implementation feeds back into algorithm design.** GPU Julia and the C/CUDA port expose the cost of sequential diagnostics and data movement. The fixed-step theory separates the time to identify variables from the later rate, and the Halpern line changes the update and restart statistic together. The journal-length CPU PDLP work continues the production line through different delivery requirements and substantially larger instances. [D032 pp. 7–14] [H015 pp. 2–6] [D033 pp. 13–27] [H013 pp. 8–19, 26–29] [H009 pp. 4–9] [D041 pp. 10–19]
- **Application and theory extensions.** The 2026 cards show points, bases, integer-feasible incumbents, stationary points and rays as separate outcomes. Conic and degenerate analyses give new proof conditions, while convex QP and dedicated LP formulations redesign the recurring kernel. The continuing pattern is to tie a computable iteration to a defined output and test whether the whole path fits the machine and the workload. [H002 pp. 10–16] [H004 pp. 16–20] [H006 pp. 16–18, 23–27] [H005 pp. 22–25] [H007 pp. 16–21] [H008 pp. 10–16] [D037 pp. 4–7, 17–25] [H003 pp. 13–20]

## Collaboration pattern

One byline per card, with initials and hyphenation normalized where the audited records and card bylines agree. Dissertation supervision and acknowledgments do not add coauthor occurrences. Frequencies include reports or journal treatments with their own cards. The period census above gives the bylines behind the singleton counts. [H020 p. 2] [H021 p. 1] [H022 pp. 1, 17] [D011 p. 1] [D024 p. 1] [D041 pp. 1, 19]

| Period | Repeated coauthors and occurrence counts |
|---|---|
| 2010–2014 | David Cai, Shixiao W. Jiang and Douglas Zhou each appear once. [H021 p. 1] |
| 2015–2019 | Robert M. Freund 3 and Vahab Mirrokni 3. Arian Maleki, Shuaiwen Wang and Wenda Zhou each appear twice on the leave-one-out line. Seven others appear once. [D002 p. 1] [D003 p. 1] [D004 p. 1] [D006 p. 1] [D007 p. 1] [D001 p. 1] [D005 p. 1] [H020 p. 2] |
| 2020–2024 | Mirrokni 9, Jinwen Yang 7, Santiago Balseiro 5, and David Applegate, Benjamin Grimmer and Miles Lubin 3 each. [D009 p. 1] [D010 p. 1] [D011 p. 1] [D015 p. 1] [D016 p. 1] [D017 p. 1] [D021 p. 1] [D022 p. 1] [D024 p. 1] [D025 p. 1] [D026 p. 1] [D027 p. 1] [D028 p. 1] [D029 p. 1] [D030 p. 1] [D031 p. 1] [H013 p. 1] [H015 p. 1] [H018 p. 1] [H019 p. 1] Two each for Kshipra Bhawalkar, Mateo Díaz, Zhe Feng, Oliver Hinder, Rahul Mazumder, Balasubramanian Sivan, Di Wang, Pratik Worah and Baoyu Zhou. Forty-four others appear once. [D013 p. 1] [D016 p. 1] [D019 p. 1] [D021 p. 1] [D022 p. 1] [D023 p. 1] [D025 p. 1] [D026 p. 1] [D028 p. 1] [D029 p. 1] [H017 p. 1] |
| 2025–2029 to date | Yang 10, Zedong Peng 3, and Díaz and Lijun Ding 2 each. Twenty-five others appear once. [D032 p. 1] [D033 p. 1] [D036 p. 1] [D037 p. 1] [D039 p. 1] [D041 p. 1] [H007 p. 1] [H008 p. 1] [H009 p. 1] [H011 p. 1] [H012 p. 1] |
| Undated | Balseiro, Mirrokni, Sivan and Yang each appear once. [D020 p. 1] [H001 p. 1] |

- **Credit for the LP line.** Both PDLP papers are joint works of Applegate, Díaz, Hinder, Lu, Lubin, O’Donoghue and Schudy through the Google Research collaboration with academic partners. The C++ solver in OR-Tools is Google’s. The journal paper attributes the prototype and diagonal preconditioning to Lu, choosing PDHG to Lu and O’Donoghue jointly, and the practical restart and primal-weight rules to Hinder. Schudy designed and implemented the adaptive step-size scheme. Díaz implemented the team’s choice and evaluated it against Malitsky–Pock. Hinder proposed polishing, and Applegate and Schudy designed its implementation. [D016 pp. 1–3] [D041 pp. 1–2, 12–13, 19]
- **Credit for the GPU line.** The Julia solver and survey are joint with Yang. The C port is a nine-author collaboration with Cardinal Operations and university contributors, including Qi Huangfu and Dongdong Ge. The reflected GPU solver is joint with Peng and Yang. Individual ownership of unassigned design decisions remains unconfirmed. [D032 p. 1] [H011 p. 1] [H015 pp. 1–2, 7] [H009 pp. 1, 4–6]

## Rejected updates

- **A separate core method for keeping a local bound valid.** Its explicit retention, displacement and crossing arguments are valuable additions to Method 3. A separate entry would duplicate the requirements for the approach and tail phases. [D015 pp. 12–17] [D033 pp. 14–24] [H007 pp. 18–21] [H008 pp. 36–42]
- **A distinct method for early coarse-to-fine restarts.** The objective-floor variant adds a useful earlier example to Method 1. The thesis largely revisits the same restart development for that example. [D006 pp. 8–14, 17–23] [H022 pp. 17, 31–54]
- **A general LP method of local equivalence under reformulation, or of correcting approximate momentum.** The former has two projects across three cards. The latter has one boosting project across two cards. The proofs remain valuable within their stated settings. [D001 pp. 2, 4–7] [D003 pp. 8–9] [D004 pp. 15–18] [D009 pp. 4–5, 12–17] [H022 pp. 169–182]
- **Generalize the GPU speed ranking, or attribute a component gain from the bundle.** The port and reflected-iteration studies have build-, machine-, cohort- and accuracy-specific results. The timing and stated comparison arms support scoped gains, with incumbent wins retained. [H015 pp. 4–6] [H009 pp. 6–10] [D032 pp. 12–18] [D037 pp. 19–25]
- **Promote online allocation or minimax mechanisms into the LP solver lens.** Threshold pricing, guarded learning and modified-flow analysis recur in their own settings. Evidence for these as first-order LP solver methods is still open. [D005 pp. 5–8] [D011 pp. 7–8, 12–13] [D017 pp. 6–8] [D018 pp. 11–15, 20–25] [D021 pp. 5–9]

## Open gaps

- Every indexed work has an open text in the corpus. For the seven partial cards, material outside their documented sections is **not read**. The open-text count says nothing about publications an unreadable Scholar profile might have added. The thesis has a full card and no longer belongs on the prior reading-gap list. [H020 pp. 2, 5–9] [H021 pp. 1–5] [H019 pp. 6–10] [H016 pp. 3–8] [H017 pp. 7–10] [H018 pp. 3–5] [H001 pp. 6–8] [H022 pp. 17–191, 193–211] · [Card census](07-paper-cards.md) · [Publication audit](../sources/publications/scholar.md)
- Joint bylines leave the division of labor in cuPDLP-C and cuPDLPx unresolved at the level of individual design decisions. The PDLP contributions section supports the particular credit above. Private idea order, failed prototypes and actual mentoring practice remain unconfirmed by the papers. [H015 pp. 1–2, 7] [H009 pp. 1, 4–6] [D041 p. 19] [H022 pp. 1, 17–20]
- The fixed-step analyses leave the full adaptive solver’s guarantees open. The timing cards leave the isolated contribution of several bundled changes unresolved, and a point comparison leaves the operational cost of delivering a basis open. The crossover study gives a concrete starting point for a measured recovery phase. [D016 pp. 4, 7–8, 15] [D032 pp. 12–14, 22–24] [D041 pp. 6, 10–12, 27–29] [H009 pp. 6–10] [H002 pp. 13–17, 24–30]
