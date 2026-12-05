# Edward Rothberg · Solver developer playbook

> 2026-12-05 · after the deep-reading tier · for developers building or speeding up MIP and LP solvers. It cites 37 cards: 26 papers, reports and preprints (9 by abstract or metadata only), four patent documents, two slide decks and five talks. `[D047 p. 49]` is card D047, file page 49; `TR` and `preprint` name the version read; talks go by recording time, slides H001 by slide; ids without pages are abstract- or metadata-level cards; the [card key](research/09-evidence-ledger.md#card-key) resolves every id.
>
> Voices: *stated* (his own text or talk), *co-signed* (a joint paper, roles unnamed), *team* (closed Gurobi or CPLEX code as a talk or deck describes it; Gurobi's own numbers, mostly on internal sets), *patent* (a claim, not shipped behaviour), *caption* (automatic captions, unchecked), *inferred* (this playbook's reading). [SKILL.md](../SKILL.md) methods decide whether a change ships; this playbook says what was built and what it did.

## How to use this playbook

- Find a component (sections 1–9, solve order) or a [symptom](#symptoms).
- Read **Build it**, then gains, costs and pitfalls; **Test it** names the [SKILL.md](../SKILL.md) method to run first (*inferred*).
- Read **Not in the record** first: the code is closed; a 2000 CPLEX or 2016 Gurobi setting is no current default.

## 1. Presolve

### 1.1 Reductions that carry their own limits

**What and when** — *Co-signed.* Gurobi 5.6.3's multi-row reductions (2014) and 6.5's whole presolve (2016): over thirty techniques, six classes. [D046 pp. 2, 10] [D047 pp. 4, 67]

**Build it**

1. Work limits abort cancellation and clique merging where too costly [D046 pp. 7, 10]; parallel row and column detection needs none. [D047 p. 44]
2. Parallel rows: hash supports, then max-norm-1 coefficients, first entry positive; compare sorted neighbours in crowded bins; hide singleton columns for nearly parallel rows. [D046 pp. 5–6]
3. Cancellation adds multiples of equations to rows to remove non-zeros. [D046 pp. 6–7]
4. Strengthen bounds and coefficients from the rest of each row on a cost–tightness ladder: inf/sup on most blocks, an O(n) one-constraint LP or stronger on one or a few; OBBT on selected variables; coefficient strengthening needs an integer variable with a finite bound and a_rj ≥ d > 0. [D046 pp. 7–9]
5. Dominated columns (≤ rows): only variables with an infinite or implied bound dominate; candidates come from their shortest row; 32-bit support signatures filter pairs. [D047 pp. 44–45]
6. Guards (6.5): no continuous bound change under 10³·ε (ε = 1e-6) or to 10⁸ or beyond; one propagation round per constraint per pass; multipliers |s| ≤ 1,000; implied-free substitution only under a Markowitz-type pivot tolerance of 0.01; fractional coefficients divided by the smallest or multiplied by 600, never Euclid. [D047 pp. 9, 11, 15, 25, 33]
7. Aim redundancy detection at LP-redundant rows: MIP-redundant rows, like cuts, can strengthen the LP [D046 pp. 3–4]; in MIP keep dependent equations, the rank-revealing LU off (on: ×1.05 time, ×1.06 nodes). [D046 pp. 12–13]

**What it gained, what it cost** — Knock-outs against the release default, single runs, shifted geometric mean (shift 1), slower run ≥ 10 s. [D046 pp. 10–11] [D047 pp. 4–6] Off: presolve ×9.05 (6.5) [D047 pp. 5–6]; root presolve ×3.10, time-outs 91 → 369 (5.6.3) [D046 pp. 11–12]; classes by what a reduction reads (6.5): single-row ×1.26, single-column ×1.59, multi-row ×1.34, multi-column ×1.09, full-problem ×1.45, node ×1.51. [D047 pp. 8, 20, 26, 39, 46, 61] Multi-row (5.6.3) ×1.31, ×1.10 on all models but ×1.65 above 1,000 s; its strengthening ×1.17, 16 more time-outs, ×1.06 in 6.5, not reconciled. [D046 pp. 12, 15] [D047 p. 36] Implied-free aggregation ×1.42 leads; 23 of 32 single-technique tables lie within 6% (the card's count). [D047 p. 26] [D047]

**Pitfalls and interactions** — "Instead, removing the dependent equations leads to larger search trees." [D046 p. 13] Implied-free substitution remains a main source of numerical trouble. [D047 p. 25] Models whose runs disagree on the optimum are dropped, not measured. [D047 p. 5]

**Test it** — *Isolate the effect* (SKILL.md Heuristic 9): switch off in the master solve only; read node beside time ratios; give affected models (changed simplex iterations) their own ratio, none where both runs time out. [D047 pp. 5–6] [D046 pp. 11–13]

**Not in the record** — Work-limit sizes and gating criteria. [D046 pp. 4, 9–10]

### 1.2 Probing, cliques and lifting

**What and when** — *Co-signed.* Off in CPLEX 6.5 (2000) for combinatorial explosion [D035 pp. 23–24]; on, with budgets, in Gurobi 6.5 (2016). [D047 pp. 48–53]

**Build it**

1. Fix each binary to 0 and 1 with bound strengthening; merge the 2-cliques with GUB cliques into a clique table for cuts. [D035 pp. 23–24]
2. Order candidates by the binaries they fix directly; count work in touched non-zeros, scaling the limit by success within [0.01, 100]. [D047 p. 49]
3. Keep cliques up to length 100 as adjacency lists: at most 24.75 times the matrix version's memory, almost 3 times faster in the extreme case. [D047 p. 38]
4. Lift only on models with enough continuous variables or otherwise hard; collect lifting opportunities in parallel, then lift in one sequential pass. [D047 pp. 52–53]

**What it gained, what it cost** — Gurobi 6.5, ≥ 10 s: probing off ×1.17, clique merging off ×1.14. [D047 pp. 38, 53]

**Pitfalls and interactions** — Lifting inside probing (until 6.0) made deterministic parallel probing "virtually impossible"; lifting adds non-zeros and makes LPs less stable. [D047 pp. 52–53]

**Test it** — *Isolate the effect* (Heuristic 9); parallel probing's determinism as in §8.2.

**Not in the record** — The probing limit's base value.

### 1.3 Components solved inside presolve

**What and when** — *Co-signed.* Gurobi 6.5 presolve calls the MIP solver on disconnected and biconnected components. [D047 pp. 53–56]

**Build it**

1. Solve all components but the largest to zero gap in presolve, under a strict work limit and without presolve, whose solutions can violate tolerances once uncrushed. [D047 p. 54]
2. After the root cut loop, interleave the component MIPs 500 nodes at a time for early full incumbents. [D047 p. 54]

**What it gained, what it cost** — About 20% of the models decompose; biconnected components were of little use. [D047 pp. 55–56]

**Test it** — *Accuracy is part of the result* (Method 5) on the uncrushed solutions.

**Not in the record** — Work-limit values for component sub-MIPs.

## 2. LP engines and the root LP

### 2.1 Concurrent LP

**What and when** — *Team.* In 2020 Gurobi's default LP raced algorithms on separate threads, the first finisher winning (*caption*) [T004 16:55–17:41]; the 2025 talk describes the same race and the paper (*stated*) calls it the default [T007 51:59–52:27] [D051 p. 7]; in 2013, a setting that beat both engines. [H001 p. 24]

**Build it**

1. Allocate by core count (2020): core 1 dual simplex; core 2 starts barrier; cores 3–4 make it parallel; core 5 primal simplex; the rest to barrier. [T004 16:55–17:24]
2. Deterministic race: each engine returns a work estimate with its result and the smallest wins; wall clock and CPU counters were rejected as non-reproducible. [T004 5:10–7:10] At 13% on 4 cores and 20% on 16, the default stayed a mildly non-deterministic race (*inferred* from the table); highly non-deterministic engines stay out, more trouble than they are worth. [T004 3:26–4:52, 18:10–19:43]
3. Time barrier with its crossover: the deliverable is a basis (*stated*). [T001 30:48–31:51]

**What it gained, what it cost** — *Team.* 2013, Gurobi 5.6, quad-core i7, dual on 1 core and barrier on 3: concurrent 0.38, barrier 0.49, dual 1.00, set not named [H001 pp. 19, 24] [T001 34:06–34:23]; on 809 of 1,242 LPs kept by written exclusions, barrier against dual 0.95 above 0.01 s, 0.49 above 1 s. [H001 pp. 17–19]

**Pitfalls and interactions** — Simplex loses on average yet wins many models (*caption*). [T004 19:31–20:11]

**Test it** — *The baseline is what the user can already run* (Method 1): a new engine faces this race; price determinism as in §8.2.

**Not in the record** — How the work estimates are computed.

### 2.2 Simplex: very sparse FTRAN and BTRAN

**What and when** — *Co-signed.* CPLEX 6.5's simplex (2000), after profiling found FTRAN and BTRAN the bottleneck on LPs with at least 10,000 rows. [D035 pp. 5–7]

**Build it**

1. When right-hand side and result are very sparse, solve in time linear in the non-zeros touched, by graph reachability (Gilbert–Peierls). [D035 p. 5]
2. Then add what the bottleneck hid: a long-step dual ratio test for boxed variables and fast pricing updates. [D035 pp. 5–6]

**What it gained, what it cost** — Release-wide 6.5-against-5.0 ratios, all LP changes included, on 90 LPs of 10,000 rows or more (memory failures excluded, time-outs at the limit), 10 largest to all: dual 22.3 to 8.0, primal 8.5 to 4.4 (barrier: §2.3). [D035 pp. 8–10]

**Pitfalls and interactions** — Most effort went into keeping the changes out of the way where they could not help. [D035 pp. 6–7]

**Test it** — *Choose the test set for the question* (Method 2): written filters and size brackets. [D035 pp. 8–10]

**Not in the record** — Sparsity threshold for the switch.

### 2.3 Barrier's sparse Cholesky

**What and when** — *Stated* (thesis, 1992) and *co-signed* (Stanford reports and papers, 1989–92) [D009 p. 162]; *co-signed* with Lustig (1996), a parallel CPLEX barrier [D026], and Schreiber (1999), out-of-core factorization [D033]; *team*: Gurobi wrote its own sparse Cholesky. [T001 57:13–57:18] *Inferred*: the 1989–92 studies tested structural matrices, not LP. [D002 pp. 5–7] [D009 pp. 15, 32]

**Build it**

1. Account by resource first: in 1989, 50–80% of the runtime went to moving data between memory and registers. [D002 pp. 3–4]
2. Use larger primitives: references per flop fall from 3 (DAXPY) to 1 + 2/u with u-way unrolling (8-way, as registers allow) and ½ + 2/u for supernode pairs (1991 counts). [D005 pp. 13–15] [D009 p. 46]
3. Partition supernodes into cache-sized pieces so a column fetched from memory receives several updates. [D002 pp. 11–13] [D003 TR p. 8]
4. Choose the primitive before the approach: with these primitives, left-looking, right-looking and multifrontal codes perform alike. [D009 pp. 59, 162]
5. Amalgamate supernodes when the model cost falls; it adds under 10% to the symbolic phase. [D009 pp. 98–99]
6. On cores: panel tasks from a dynamic pool, width robust above the smallest sizes [D007 pp. 5–6]; default panel 8, then a per-matrix rule reaching ≥ 95% of the best. [D009 pp. 112–114]
7. Gurobi 12 (2025, *team, caption*): a diagonally preconditioned conjugate-residual solver, triggered per model, hands over to the direct solver mid-solve; stronger preconditioners typically lose the parallelism. [T007 29:12–30:25, 1:01:15–1:01:48]

**What it gained, what it cost** — About threefold sequential gains from blocking [D009 p. 162]; CPLEX 6.5 against 5.0, barrier 11.9 to 3.6 from the 10 largest to all large LPs, credited to better orderings and level-two cache use, his papers cited. [D035 pp. 6, 9–10] *Team*: parallel barrier 1.29, 1.51 and 1.72 on 2, 4 and 12 cores, models over 1 s (2013) [H001 p. 21]; 2025 (*caption*), five difficult models: GPU factorization about 4.5x its Grace host, 1.5x a 64-core EPYC [T007 23:25–25:23]; on rwth timetable 11x faster factorization gave 2.5–3x on barrier, and the iterative solver did not converge. [T007 43:43–46:14]

**Pitfalls and interactions** — Square blocks ran 3–21% slower than panels on 1991 workstations, 16% faster on the dense matrix; he expected shrinking caches and growing problems to turn this, and found panels not robust for large problems or small caches. [D005 pp. 42–47] [D009 pp. 72, 76–77] Iterative solvers were historically inaccurate and often non-convergent, faults PDHG is forgiven, so he re-opened them (*stated, caption*). [T007 28:39–29:29]

**Test it** — *Bound the payoff before building* (Method 3): factorization's share at your core count and the kernel's saturation curve, before porting [T007 17:07–22:55]; *Stay inside the general framework* (Method 4): keep the hand-over path.

**Not in the record** — Gurobi's factorization algorithm; dense-column handling; the iterative solver's trigger.

### 2.4 Fill-reducing ordering for interior-point LP

**What and when** — *Co-signed* with Hendrickson (Sandia), he at SGI (1996–98): orderings compared on CPLEX's own LP matrices; AMF was his code. [D032 preprint pp. 1–4]

**Build it**

1. Prefer AMD to MMD: equal quality, much faster. [D032 preprint pp. 5, 7]
2. For fewer flops, AMF replaces a vertex's degree by an estimate of the fill it creates. [D032 preprint pp. 2–4]
3. Find vertex separators directly: coarsen to under 50 vertices; start vertex FM with all vertices in the separator; refine every two levels [D029 pp. 4–6], by vertex FM, then minimum-weight vertex covers from max-flow. [D030 preprint pp. 7–8]
4. Recurse to pieces of 1/32 of the vertices, constrained AMD on the pieces, AMD or AMF on the separators [D029 p. 5] [D032 preprint pp. 3, 5]; allow up to 70% of the vertices in one piece. [D030 preprint p. 12]
5. Compress identical-adjacency vertices in O(|E|): under 3% of ordering time when useless, so it stays on [D030 preprint pp. 4, 12–13], though it did nothing on LP matrices. [D029 p. 6]
6. Weigh ordering time by reuse: one ordering serves 30–60 solves. [D032 preprint pp. 1, 6]

**What it gained, what it cost** — 22 large LPs, geometric means relative to MMD: flops AMD 1.00, AMF 0.86, vertex-separator dissection 0.54, with AMF on the separators 0.48; ordering 14 (AMD), 9 (AMF) and about 4 (dissection) times faster. [D032 preprint pp. 5–7]

**Pitfalls and interactions** — Edge-separator dissection raised flops on 12 of the 22 LPs [D032 preprint p. 5]; 52% fewer flops is a smaller cut in interior-point time. [D032 preprint p. 6]

**Test it** — *Price every gain, the complexity included* (Heuristic 8): ordering time and tree height beside flops [D029 pp. 6–7], on the production solver's presolved matrices in the application's order. [D032 preprint pp. 3–4] [D030 preprint p. 11]

**Not in the record** — Gurobi's ordering; end-to-end barrier times. [D032 preprint p. 6]

### 2.5 Crossover and its starting basis

**What and when** — *Team* deck he co-signed (presenter Maes): initial basis selection, shipped in Gurobi 5.5 (2014) [D045 pp. 1, 31]; *stated*, 2025: crossover's phases. [D052 pp. 3–4]

**Build it**

1. Phases: basis construction, dual push, primal push, cleanup by simplex; each superbasic costs one pivot; in Gurobi 13 (2025) dual pushes went first by default. [D052 pp. 3–4]
2. Aim at a sparse, well-conditioned, near-optimal basis from columns with small reduced costs; eliminate singletons (the kernel shrinks about 4X), then factor by left-looking LU with threshold pivoting and a static COLAMD-like order, stopping after r pivots, as Phase I supplies slack columns. [D045 pp. 6–14]
3. Tighten barrier first (BarConvTol = 1e-12 in his 2026 runs) and start crossover only after convergence; its typical failure is a badly infeasible basis handed to simplex. [D054 pp. 5, 11]

**What it gained, what it cost** — Against Gurobi 5, internal LP set: 10X faster where selection takes at least 1 s; condition number 1.5X better overall and 36X where κ > 10⁸. [D045 pp. 4, 24]

**Pitfalls and interactions** — On 16 cores crossover took the largest share of barrier time, about 30% over 1 s and 45% over 100 s (*team, caption*). [T004 22:05–24:26] It struggles with degeneracy on a large optimal face or an ill-conditioned start. [T001 56:22–57:08] After PDHG, an expensive crossover means many primal superbasics or a troubled push phase. [D052 p. 4]

**Test it** — *Accuracy is part of the result* (Method 5): condition number beside speed. [D045 pp. 24–25]

**Not in the record** — A crossover designed for inexact starts, which he names an open problem (*caption*). [T007 55:13–56:01]

### 2.6 Concurrent crossover from PDHG iterates

**What and when** — *Stated*, pre-release Gurobi 13.0 (2025): race crossover from intermediate PDHG iterates instead of choosing when to switch. [D051 pp. 4–5]

**Build it**

1. Each time PDHG's maximum residual falls below a target, launch crossover on a CPU thread from the iterate and divide the target by 10; at the final tolerance crossover runs on the main thread; the first basis wins (up to four threads plus the main one at εcross = 1e-2, εrel = 1e-6). [D051 pp. 4–5]
2. On a GPU machine the CPU is nearly idle; on a CPU, reserve a few threads (4 of 16), as PDHG saturates memory bandwidth with few. [D051 pp. 5–6]

**What it gained, what it cost** — EPYC 7313P and GH200, 1 h, shift 1 s, wins at 10%: 2.08x (CPU) and 1.49x (GPU) over baseline PDHG on 43 Mittelmann LPs, where the default concurrent LP led that baseline 5.10x and 2.75x, so the set was set aside [D051 pp. 5–7]; 1.53x and 1.20–1.24x on the 90-model PDHG-friendly set. [D051 pp. 8–9]

**Pitfalls and interactions** — Early threads contending with the main one caused the losses; the crossover was tuned for interior point; determinism is not discussed. [D051 pp. 4–7, 9]

**Test it** — *The baseline is what the user can already run* (Method 1); determinism as in §8.2; log the winning rung per model and trim rungs that rarely win. [D051 pp. 7–8]

**Not in the record** — Per-model results and run-to-run variability.

### 2.7 PDHG as a warm start for interior point

**What and when** — *Stated*, Gurobi 13.0 extended (2026): loose PDHG, a centred point, then interior point. [D053 pp. 4–6]

**Build it**

1. Use it where PDHG far outpaces the alternatives, the consumer needs more accuracy than PDHG reaches in time, and a few interior-point iterations are cheap. [D053 p. 13]
2. Centre: μtarget = max(xᵀz/n, μmin); floor each x_j and z_j at αmin; move the smaller of each pair toward μtarget over the other, within ±δmax, then the other; μmin = αmin = 1e-6, δmax = 1e-4. [D053 pp. 4–5]
3. Work in the scaled model; while steps stay below 1e-6, multiply αmin by 10. [D053 p. 5]
4. Stop PDHG at εrel = 1e-4 for this start (crossover prefers 1e-6). [D053 p. 8]

**What it gained, what it cost** — From 1e-4: 35 of 43 public and 1,725 of 2,066 mixed models solved, interior-point iteration ratios 0.51 and 0.55 against a cold start; from 1e-6: 37 of 42 and 1,726 of 1,984, at 0.30 and 0.35. [D053 p. 11] Cold interior point still won on the public set, 1.16 against 2.17 (PDHG at 1e-4 = 1.00), the hybrid's mean covering only its 35 solved models. [D053 pp. 8–9]

**Pitfalls and interactions** — Recomputing slacks hurt convergence; warm starts can stall; the hybrid was over 10% faster on 6 models and slower on 16. [D053 pp. 5, 9, 12]

**Test it** — *Score an optional heuristic by the quality-time frontier, and count anecdotes both ways* (Heuristic 3).

**Not in the record** — How often the three conditions hold on a given set. [D053 p. 13]

## 3. The root cut loop

### 3.1 Cut families

**What and when** — *Co-signed.* CPLEX 6.5 (2000): six cut families, each with its own defaults on when and how often. [D035 pp. 16–18] *Team*: Gurobi had 13 cut types in 2013, 26 in 13.0 [H001 p. 33] [D055 p. 5]; *stated*, 2013: clique cuts from pairwise-incompatible binaries. [T001 42:23–42:47]

**Build it** — Extend knapsack covers to equalities, rows with continuous variables (replaced by bounds) and surrogate knapsacks; pool disaggregated implied-bound cuts, adding them as needed [D035 p. 17]; add Gomory mixed-integer cuts in groups. [D035 p. 18]

**Pitfalls and interactions** — Gomory cuts returned once the conditions of their poor early tests were found changed: "we know cuts should be added in groups". [D035 pp. 17–18] Reoptimizing, not separation, is the expensive part (*team*, 2013). [T001 43:28–43:34]

**Test it** — *Re-test an old verdict in its new context* (Heuristic 7); a per-model switch-off for a family would extend his record. [D035 p. 16]

**Not in the record** — Cut selection and the loop's stopping rule.

### 3.2 Budgeting the root

**What and when** — *Stated* (Gurobi 13, 2026) [D055 pp. 7–10] and *team*: in 2020 (*caption*) 10 root passes were not unusual, 20 fairly common. [T004 29:31–31:19]

**Build it**

1. Each pass: degenerate moves, reduced-cost fixing, node presolve, heuristics and cuts, then dual simplex reoptimization; several root threads on perturbed relaxations share solutions and cuts. [D055 pp. 7–10]
2. Stop heuristics and cuts early: longer runs showed little gain, so reoptimization stays the dominant cost. [D055 p. 10]
3. Pick each pass's heuristics by problem traits and past success. [D055 p. 9]

**What it gained, what it cost** — MIPLIB 2017 models with at least 10 nodes: the best solution's geometric-mean gap is 262% after preprocessing (431 with a solution), 20% after one cut pass (556) and 1.8% after the root (618). [D055 pp. 6–7]

**Pitfalls and interactions** — "Better to discover something at the root than rediscover it at every node" (*stated*). [H001 p. 32]

**Test it** — *Bound the payoff before building* (Method 3): run this phase quality test first. [D055 pp. 6–7]

**Not in the record** — The loop's stopping rule and effort caps.

## 4. Conflicts

### 4.1 Conflicts from infeasible node LPs

**What and when** — *Co-signed.* Gurobi 6.5 (2016). [D047 pp. 63–64]

**Build it** — Store the Farkas proof yᵀAx ≤ yᵀb of an infeasible node LP as a constraint that node presolve propagates; keep at most 100 per thread, evicting the one found or used longest ago. [D047 pp. 60, 63–64]

**What it gained, what it cost** — 5% against SCIP's 12%, SCIP also propagating backward. [D047 p. 64]

**Test it** — *Isolate the effect* (Heuristic 9), naming differences rather than ranking solvers. [D047 p. 64]

**Not in the record** — Conflicts from branching; restarts.

### 4.2 Conflict refinement for infeasible models

**What and when** — *Patent* with Wunderling, filed 2007; one embodiment is CPLEX 10.0's Conflict Refiner, a modeller's tool. [D059 pp. 1, 13]

**Build it**

1. Minimise with Junker's QuickXplain: halve the candidates recursively, skipping halves without a conflict member. [D059 pp. 8–10]
2. Escalate the oracle: presolve or bound strengthening, proving neither infeasibility nor minimality; an LP-relaxation IIS; complete branch-and-cut on the reduced set, the only proof of minimality. [D059 pp. 10–12]
3. Report members as proved or possible; leave binary bounds out by default. [D059 pp. 14, 16]
4. To see what limits the objective, demand a better objective and refine the resulting conflict. [D059 pp. 11–12]
5. Keep the oracle monotone: bound strengthening cut off by a limit can break QuickXplain. [D059 pp. 8, 12]

**What it gained, what it cost** — No evaluation; worked examples only. [D059 pp. 12–14]

**Test it** — *Accuracy is part of the result* (Method 5): what is certified belongs to the output. [D059 p. 16]

**Not in the record** — Any measurement.

## 5. Primal heuristics

### 5.1 RINS

**What and when** — *Co-signed* with Danna and Le Pape (ILOG, 2003–05) [D037 pp. 5–6] [D040]; Bixby, a co-panelist, credits him with a major role (*team, caption*). [T005 37:11–37:34]

**Build it**

1. Fix the integer variables on which incumbent and node LP agree; solve the rest as a sub-MIP under a 1,000-node limit. [D037 pp. 5–7]
2. Call it every 100 nodes rather than at every node, so that consecutive sub-MIPs differ. [D037 pp. 6–7]
3. Remove the fixed variables so the sub-MIP shrinks. [D037 p. 12] [D047 p. 21]

**What it gained, what it cost** — Modified CPLEX 8.1 on job-shop models: ratio of the upper bound reached to the best known, 1.110 against 1.304 for default CPLEX on 12 instances; best on 49 of 58 makespan instances. [D037 pp. 10–11, 13] In 2026 he calls RINS by far Gurobi 13's most effective heuristic. [D055 p. 9]

**Pitfalls and interactions** — The sub-MIP's expense does not pay off when solutions are easy to find; it runs at a fixed frequency with no per-model switch-off. [D037 pp. 7, 9]

**Test it** — *The baseline is what the user can already run* (Method 1): the rival at its best, as local branching was re-implemented [D037 p. 6]; score best solution in a time limit, improvement of a given solution and time to diversify. [D040]

**Not in the record** — The 2005 paper's protocol (abstract only). [D040]

### 5.2 Solution polishing

**What and when** — *Patent*, sole inventor, filed at ILOG in 2006 [D058 p. 1]; a 2007 paper, read by abstract. [D042]

**Build it**

1. Pool the best distinct solutions (15, say), optionally only those differing in at least k integer variables. [D058 pp. 9–10]
2. Mutation: fix a random fraction f of a seed's integer variables; solve the sub-MIP under a node limit L. [D058 p. 10]
3. Adapt f from 50%: nothing or worse, raise it; only the seed's value, lower it; better, keep it; carry f across calls. [D058 pp. 10–11]
4. Combination: fix what two parents agree on, the second drawn among better solutions. [D058 pp. 10–11]
5. New solutions join at once; call about every 100 nodes, mutation first, so one incumbent suffices. [D058 pp. 10–12]

**What it gained, what it cost** — The patent has no runs [D058 pp. 7–14]; the abstract says it often finds significantly better solutions on very difficult MIPs. [D042]

**Pitfalls and interactions** — With too few fixed, the sub-MIP may be no easier than the original; it needs a feasible solution. [D058 pp. 7, 10]

**Test it** — *Score an optional heuristic by the quality-time frontier* (Heuristic 3).

**Not in the record** — Its evaluation; whether it shipped.

### 5.3 A PDHG root under the existing heuristics

**What and when** — *Stated*, a modified Gurobi 13 (2026): PDHG without crossover through the end of the root cut loop, under nearly all 52 heuristics. [D055 pp. 5, 7, 9]

**Build it**

1. Keep sub-MIP heuristics on the default LP; their models are much smaller. [D055 p. 13]
2. Disable what PDHG cannot serve: degenerate moves, Gomory cuts (no basis) and parallel root threads (PDHG takes the cores). [D055 p. 12]
3. Rescale the matrix after each cut round; keep εrel = 1e-6, since at 1e-4 the 2-norm test absorbs new cuts' violations. [D055 p. 13]
4. Noisy duals give valid, possibly weaker bounds when every variable is boxed. [D055 pp. 10–11]
5. Discard heuristic solutions that violate constraints. [D055 p. 13]

**What it gained, what it cost** — Showcases: 64-core EPYC against RTX PRO 6000. [D055 pp. 6, 16–18] On 87 MIPLIB 2017 models with 100–10,000 s roots, no aggregate advantage, about 20 improved. [D055 p. 15] Cumulative switch-offs on the baseline: mean gap 1.1% → 3.5% (root threads off) → 3.6% (degenerate moves) → 3.8% (Gomory), 82–87 models with incumbents, inclusion conditioned on a baseline incumbent. [D055 p. 14] Over 68 models, PDHG at 50,000 s: baseline 0.8%, degraded baseline 3.3%, PDHG 4.9%. [D055 p. 14]

**Pitfalls and interactions** — Heuristic mode only: reduced-cost fixing from noisy duals can be invalid, tolerated as step 5 discards violating solutions; default-LP sub-MIPs may not suit enormous MIPs; most MIPLIB roots are many easy LPs, where PDHG has little to gain; a PDHG solution can ignore many pairwise rows x1 + x2 ≤ 1 within its tolerance. [D055 pp. 3, 13, 15]

**Test it** — *Accuracy is part of the result* (Method 5): the degraded baseline isolates accuracy. [D055 p. 14]

**Not in the record** — How many models PDHG speeds up at the root. [D055 p. 15]

## 6. Search control

### 6.1 Trial windows and root races

**What and when** — *Co-signed.* CPLEX 6.5 (2000) [D035 pp. 13–16]; Gurobi 6.5 (2016). [D047 pp. 60–67]

**Build it**

1. Node presolve: incremental bound strengthening with no matrix changes and capped passes [D035 pp. 13–15]; in 6.5, local bounds only, at most 5 rounds. [D047 p. 60]
2. Skip it on 0-1 matrices, where the LP already implies every deduced bound. [D035 p. 14]
3. Trial window: run it on the first 100 nodes, keep or drop it by effect, re-check every 100 nodes. [D035 p. 15]
4. Race the five node heuristics (list-fixing dives, at most five LP solves each, reduced-cost fixing) at the root; keep the most successful for the tree. [D035 pp. 15–16]
5. Gate local probing by its work share w and success rate s: fractional variables if s ≥ 2w, all if w < 0.005 or s ≥ 10w. [D047 p. 66]

**What it gained, what it cost** — Gurobi 6.5, ≥ 10 s: the whole node-presolve class off ×1.51, 84 more time-outs; node bound strengthening alone ×1.13. [D047 pp. 60–61]

**Pitfalls and interactions** — Local probing is very sensitive to its dynamic work limits; node probing does not lift, which would mean updating the open nodes' warm-start bases. [D047 pp. 65, 67]

**Test it** — *Defaults that measure themselves and step aside* (Method 6), with deterministic decisions.

**Not in the record** — CPLEX's effectiveness measure.

## 7. Symmetry

### 7.1 Detect at the root, fix orbits in the tree

**What and when** — *Team* (2013) and *co-signed* (Gurobi 6.5). [T001 43:40–45:17] [D047 pp. 62–63]

**Build it**

1. Detect automorphisms of matrix, objective and right-hand side once, at the root, since detection is not cheap; the 2016 report names Saucy. [T001 43:40–45:17] [D047 p. 47]
2. Recompute local symmetry only when a structure is found. [D047 p. 62]

**What it gained, what it cost** — Orbital fixing off ×1.20 (6.5). [D047 p. 63]

**Pitfalls and interactions** — CPLEX 6.5 left symmetry to modelling; noswot took 22,445 s at default. [D035 pp. 25–26]

**Test it** — *Isolate the effect* (Heuristic 9).

**Not in the record** — How the structure triggering local recomputation is detected.

## 8. Parallelism and determinism

### 8.1 Tree parallelism: where it pays

**What and when** — *Team*, Gurobi, 2013 and 2020 (*caption* for 2020). [H001 pp. 27–30] [T004 26:33–37:39]

**What it gained, what it cost** — 2013, MIPLIB 2010 benchmark subset: 2.18x on 4 cores, 3.28x on 12 [H001 p. 27]; models below about 1,000 nodes gained none. [T001 35:05–36:29] 2020, about 4,000 internal models, 16 cores: 4.22x above 1,000 s [T004 26:49–27:51]; above 5x on models over 1,000 s with 10,000 or more nodes. [T004 34:58–35:54]

**Pitfalls and interactions** — "Better MIP algorithms -> fewer opportunities for parallelism" [H001 p. 36]; a seed change took one model from 509 s to 23 s [H001 p. 29]; some models are a race to a leaf. [T004 36:45–37:39]

**Test it** — *Show how the answer moves with the threshold* (Heuristic 10): per-model speedup against nodes and root share, by runtime and node bracket; separate root share, node count, node-cost spread and tree shape. [H001 pp. 28, 30] [T001 35:58–39:39] [T004 28:07–37:39]

**Not in the record** — How tree work is balanced across threads.

### 8.2 Spare cores and determinism

**What and when** — *Team*, Gurobi 2013–2020 (*caption* for 2020) [T001 47:52–49:27] [T004 32:16–43:39]; *stated*, 2026. [D055 p. 12]

**Build it**

1. Count each engine's cores: single-core simplex leaves room for parallel work. [D055 p. 12]
2. Root helper: a copy with another seed or one parameter changed feeds cuts and solutions to the main root and is dropped after it. [T004 32:16–33:26]
3. Concurrent MIP: jobs with different settings on split cores; seeds worked best in 2013. [T004 38:34–40:39] [T001 47:52–49:05]
4. Distributed: run concurrently on all machines, keep the run that made most progress, spread its tree. [T004 42:55–43:39]

**What it gained, what it cost** — Seeds on MIPLIB 2010 models over 100 s: 1.72x on five cores, 1.89x on 25 machines [H001 p. 38] [T001 49:17–49:27]; the helper, single-digit percentages [T004 33:26–33:40]; distributed, about 10x on 16 machines for one large-tree model. [T004 44:05–44:21]

**Pitfalls and interactions** — Concurrent MIP was one of the few mildly non-deterministic algorithms kept in 2020 (a few discrete outcomes); highly non-deterministic algorithms stay out. [T004 3:54–4:52, 39:03] Seeds will not use a thousand cores well. [T001 49:09]

**Test it** — *Spend spare cores on diversity, deterministically, and price the determinism* (Heuristic 1), or state the outcome set (§2.1).

**Not in the record** — How the distributed ramp-up measures progress.

## 9. Numerics and accuracy

### 9.1 Accuracy on the user's model

**What and when** — *Co-signed* (Gurobi 6.5, 2016), *stated* (Gurobi 13, 2025–26), *team, caption* for the 2025 runs. [D047 p. 54] [D053 pp. 6–7]

**Build it**

1. Undo scaling and presolve; take max(‖rP‖∞, ‖rD‖∞, xᵀz/(1+|cᵀx|)) on the original model; rerun with other metrics. [D053 pp. 6–7]
2. Solve presolve's component sub-MIPs without presolve, as their solutions are uncrushed into the master (§1.3); heuristic sub-MIPs keep it: its success there steers heuristic decisions, and removing fixed variables matters in RINS-type sub-MIPs. [D047 pp. 5, 21, 54]

**What it gained, what it cost** — On pilot87, PDHG at 1e-6 left a violation of 4e-3, dual simplex 5e-18. [D051 p. 3]

**Pitfalls and interactions** — Termination is tested on the presolved, scaled model [T007 33:03–33:49]; mapping back almost always enlarges violations. [D053 p. 3]

**Test it** — *Accuracy is part of the result* (Method 5): trace the residual through each step (on pds1 100 a 1e-4 relative PDHG point grew from 1e-1 absolute to over 10) [T007 34:05–35:57]; build an extreme case, then find real violations (22% and 4%). [T007 38:03–40:18]

**Not in the record** — How much accuracy users need; he leaves it to them (*stated, caption*). [T007 37:20]

### 9.2 Each phase's tolerance set by its consumer

**What and when** — *Stated* (Gurobi 13 and his builds of it, 2025–26); *team, caption* for the 2025 runs. [D051 p. 5] [D053 p. 8] [D055 p. 13]

**Build it**

1. Set each phase's tolerance by its consumer: 1e-6 before crossover, balancing PDHG and crossover time (§2.6); 1e-4 before the interior-point warm start (§2.7); 1e-6 in a PDHG cut loop (§5.3); where models disagree, race. [D051 pp. 4–5]
2. Stop an auxiliary solve on what its consumer uses, such as the primal residual, after at least 100 iterations. [D052 p. 6]

**What it gained, what it cost** — On zib 01 crossover never finished from 1e-4 but finished quickly from 1e-5. [T007 47:36–48:11]

**Pitfalls and interactions** — With crossover in the loop, the user effectively picks crossover's tolerance (*stated, caption*). [T007 50:32–51:15]

**Test it** — *Accuracy is part of the result* (Method 5), design side: time each upstream tolerance with its consumer per model; the best point differed by model. [T007 43:30–48:47]

**Not in the record** — Tolerances for node LPs.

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
