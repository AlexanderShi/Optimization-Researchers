# LP engines and the root LP
Moved verbatim from references/solver-developer-playbook.md, SKILL.md (TB); later edits are in the git history.

<a id="lp-engines"></a>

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



<a id="anatomy-cc25"></a>

### Concurrent Crossover for PDHG (arXiv:2510.24429, 2025), sole author
| Dimension | Content |
|---|---|
| Origin | Floated in a March 2025 webinar [T007 49:17] (captions); trigger: PDLP (arXiv:2106.04756) and its GPU versions [D051 p. 1] |
| Why then | GPU PDHG in the product; crossover the sequential piece whose share grows with cores [D051 p. 2]; an idea rejected for interior point, re-opened for linearly converging PDHG [D051 p. 4] |
| Key insight | Race crossover from PDHG iterates at a geometric ladder of residual targets, so no rule must guess the switch-over point; the first basic solution wins [D051 pp. 4–5]; 25–50% average gain [D051 p. 2] |
| Minimum evidence | Public-set gains (2.08x CPU, 1.49x GPU) discounted, the default being 5.10x and 2.75x ahead; a declared-biased 90-model set (1.53x, 1.24x) [D051 pp. 6–9]; no determinism, variability or per-model data reported [D051 pp. 4–9] |
| Abandoned paths | Product integration, left out [D051 pp. 7–8]; loose starting rungs that rarely win [D051 p. 8] |
| Reception | Too recent; Gurobi 14.0 lists concurrent crossover (G14) |
| Methods | M1, M2, M5, H1, H7 |

([full evidence](research/09-evidence-ledger.md#anatomy-cc25))



<a id="anatomy-thesis"></a>

### Exploiting the Memory Hierarchy in Sequential and Parallel Sparse Cholesky Factorization (PhD thesis, Stanford 1992, report STAN-CS-92-1459), sole author *(new)*
| Dimension | Content |
|---|---|
| Origin | Sparse Cholesky, the bottleneck of days-long runs, on inexpensive machines; blocking known only for dense matrices [D009 pp. 15, 19] |
| Why then | Processors outpacing memory [D009 pp. 16–18]; the DASH machine at hand [D009 p. 82] |
| Key insight | Larger structures reuse data in fast memory; with supernodal primitives the three approaches perform alike [D009 pp. 59, 162] |
| Minimum evidence | Speedups against the best sequential code, given the same amalgamation [D009 pp. 140, 147]; bounds and a loss budget first [D009 pp. 100–110] |
| Abandoned paths | Variants printed with reasons, a 5–20% gain not worth its complexity [D009 p. 111]; panel methods unfit for large machines [D009 pp. 5, 116] |
| Reception | No review found; the block method continued with Gupta [D012] |
| Methods | M1, M3, M6, H8, H9 |

([full evidence](research/09-evidence-ledger.md#anatomy-thesis))

