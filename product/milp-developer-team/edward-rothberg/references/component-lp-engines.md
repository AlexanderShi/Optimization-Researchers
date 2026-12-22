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

**What it gained, what it cost** — *Team.* 2013, Gurobi 5.6, quad-core i7, dual on 1 core and barrier on 3: concurrent 0.38, barrier 0.49, dual 1.00, set not named [H001 pp. 19, 24] [T001 34:06–34:23]; on 809 of 1,242 LPs kept by written exclusions, barrier against dual 0.95 above 0.01 s, 0.49 above 1 s. [H001 pp. 17–19] *Team, caption.* In Gurobi’s 2020 webinar, for models taking over 1 s in its roughly 1,300-LP test set, the geometric-mean barrier/default runtime ratio was 1.20 on a 4-core Intel Xeon and 1.27 on a 16-core AMD EPYC. [T004 17:55–19:58] Standalone barrier used every core. [T004 18:10–18:42] Simplex used one core, and dual and primal took roughly 2× and 3× barrier time, respectively. [T004 18:10–18:42, 19:43–20:11]

**Pitfalls and interactions** — Simplex loses on average yet wins many models (*caption*). [T004 19:31–20:11]

**Test it** — *The baseline is what the user can already run* (Method 1): a new engine faces this race; price determinism as in §8.2.

**Not in the record** — How the work estimates are computed.

### 2.2 Simplex: very sparse FTRAN and BTRAN

**What and when** — *Co-signed.* CPLEX 6.5's simplex (2000), after profiling found FTRAN and BTRAN the bottleneck on LPs with at least 10,000 rows. [D035 pp. 5–7]

**Build it**

1. When right-hand side and result are very sparse, solve in time linear in the non-zeros touched, by graph reachability (Gilbert–Peierls). [D035 p. 5]
2. Then add what the bottleneck hid: a long-step dual ratio test for boxed variables and fast pricing updates. [D035 pp. 5–6]

**What it gained, what it cost** — Release-wide 6.5-against-5.0 ratios, all LP changes included, on 90 LPs of 10,000 rows or more (memory failures excluded, time-outs at the limit), 10 largest to all: dual 22.3 to 8.0, primal 8.5 to 4.4 (barrier: §2.3). [D035 pp. 8–10] *Co-signed.* For the small-LP comparison, select CPLEX library models that took under 100 s in CPLEX 5.0 separately for primal and dual simplex on a 400 MHz Pentium II running Linux. [D035 p. 7] For the 0–1, 1–10 and 10–100 s segments, the geometric-mean 5.0/6.5 runtime ratios for primal were 1.02 (145 models), 1.36 (99) and 1.59 (87). [D035 p. 7] The dual ratios were 1.02 (139 models), 1.42 (101) and 1.88 (102) in the same segments. [D035 p. 7] *Co-signed.* In the CPLEX 6.5 comparisons on the large-LP set, with the same 400 MHz Pentium II Linux PCs, half-gigabyte memory limit and 500,000 s time limit, the geometric-mean primal/dual runtime ratio was 2.6 over 86 models, with 56 dual wins and 30 primal wins. [D035 pp. 9, 11] With single-processor barrier timed through crossover, the geometric-mean barrier/dual runtime ratio was 1.2 over 78 models, with 41 dual wins and 37 barrier wins. [D035 pp. 9–12]

**Pitfalls and interactions** — Most effort went into keeping the changes out of the way where they could not help. [D035 pp. 6–7]

**Test it** — *Choose the test set for the question* (Method 2): written filters and size brackets. [D035 pp. 8–10]

**Not in the record** — Sparsity threshold for the switch.

### 2.3 Barrier's sparse Cholesky

**What and when** — *Stated* (thesis, 1992) and *co-signed* (Stanford reports and papers, 1989–92) [D009 p. 162]; *co-signed* with Lustig (1996), a parallel CPLEX barrier [D026], and Schreiber (1999), out-of-core factorization [D033]; *team*: Gurobi wrote its own sparse Cholesky. [T001 57:13–57:18] *Inferred*: the 1989–92 studies tested structural matrices, not LP. [D002 pp. 5–7] [D009 pp. 15, 32] *Stated.* The thesis studies symmetric positive-definite systems, factored as `A = LLᵀ`. [D009 p. 15] The sequential benchmark set contains eight matrices, mostly from structural analysis. [D009 p. 32] [D005 p. 10] *Team.* Rothberg explained in 2013 that the special properties Gurobi exploited in interior point made a packaged parallel sparse Cholesky solver hard to use. [T001 57:13–57:18]

**Build it**

1. Account by resource first: in 1989, 50–80% of the runtime went to moving data between memory and registers. [D002 pp. 3–4]
2. Use larger primitives: references per flop fall from 3 (DAXPY) to 1 + 2/u with u-way unrolling (8-way, as registers allow) and ½ + 2/u for supernode pairs (1991 counts). [D005 pp. 13–15] [D009 p. 46]
3. Partition supernodes into cache-sized pieces so a column fetched from memory receives several updates. [D002 pp. 11–13] [D003 TR p. 8]
4. Choose the primitive before the approach: with these primitives, left-looking, right-looking and multifrontal codes perform alike. [D009 pp. 59, 162]
5. Amalgamate supernodes when the model cost falls; it adds under 10% to the symbolic phase. [D009 pp. 98–99]
6. On cores: panel tasks from a dynamic pool, width robust above the smallest sizes [D007 pp. 5–6]; default panel 8, then a per-matrix rule reaching ≥ 95% of the best. [D009 pp. 112–114] *Co-signed.* In the 1990 right-looking implementation, replace the ORNL column ownership unit with a supernode and send a completion message so recipients can update their owned supernodes. [D003 TR p. 9] In the 1992 shared-memory design, protect changes to lists of updating columns or supernodes with a lock. [D007 p. 5] For each panel, first apply updates from other supernodes, then updates from earlier panels in its own supernode, then run local Cholesky to apply within-panel updates and scale the columns. [D007 p. 5] *Stated.* The thesis separately describes a multifrontal panel design in which dense panel-to-panel products and possibly sparse domain-to-panel updates precede the local panel completion. [D009 pp. 98, 112–116]
7. Gurobi 12 (2025, *team, caption*): a diagonally preconditioned conjugate-residual solver, triggered per model, hands over to the direct solver mid-solve; stronger preconditioners typically lose the parallelism. [T007 29:12–30:25, 1:01:15–1:01:48]
8. *Co-signed.* In Rothberg and Gupta’s block fan-out report, partition the rows and columns at the same global boundaries, with each partition confined to one supernode, and store the rows present in each block in a structure vector. [D012 TR p. 11] [D009 pp. 132–135] Insert each newly received off-diagonal block into the set of completed blocks received for its block column. Pair it with every block in the set, including itself, and apply each update whose destination this processor owns. [D012 TR p. 18] Decrement the destination’s remaining-update count after each update. [D012 TR p. 18] At zero, factor a diagonal destination or triangular-solve an off-diagonal destination once its diagonal block is available. [D012 TR p. 18] Discard the received blocks for a block column once their count reaches the number expected by that processor. [D012 TR p. 19]
9. *Team, caption.* The GPU barrier prototype integrated with Gurobi 12.0 used NVIDIA’s direct sparse solver library for factorization and was unreleased at the March 2025 webinar. [T007 23:54, 27:21–27:36]

**What it gained, what it cost** — About threefold sequential gains from blocking [D009 p. 162]; CPLEX 6.5 against 5.0, barrier 11.9 to 3.6 from the 10 largest to all large LPs, credited to better orderings and level-two cache use, his papers cited. [D035 pp. 6, 9–10] *Team*: parallel barrier 1.29, 1.51 and 1.72 on 2, 4 and 12 cores, models over 1 s (2013) [H001 p. 21]; 2025 (*caption*), five difficult models: GPU factorization about 4.5x its Grace host, 1.5x a 64-core EPYC [T007 23:25–25:23]; on rwth timetable 11x faster factorization gave 2.5–3x on barrier, and the iterative solver did not converge. [T007 43:43–46:14] *Team.* In the 2013 barrier discussion, Rothberg put factorization at roughly 100–150 GFLOPS and the triangular solves at roughly one-twentieth to one-fiftieth of that throughput. [T001 29:16–29:27] *Stated.* Rothberg attributed much of barrier’s hardware gain to its BLAS3 matrix–matrix kernel, which could use a substantial fraction of peak double-precision throughput. [T001 24:45–25:54] His 2008–2013 four-core desktop comparison showed about a tenfold increase in peak double-precision throughput, alongside clock speed rising from 2.4 to 3.5 GHz. Rothberg said simplex performance roughly tracked clock speed. [H001 p. 20] [T001 25:12–26:26] *Co-signed, abstract.* Rothberg and Schreiber’s 1999 out-of-core hybrid used left-looking factorization with multifrontal processing on subtrees whose update stack fit in memory. [D033] With 32 MB of main memory it achieved over 77% of in-core performance on 11 of 12 test matrices and 67% on the remaining matrix, with factors hundreds of millions to billions of bytes in size. [D033] *Team, caption.* On the roughly 1,300-LP test set in Gurobi’s 2020 webinar, barrier on a 16-core AMD EPYC 7282 was 2.5× as fast as one-core barrier for models taking over 100 s. [T004 20:28–21:51] In this bracket, factorization fell from roughly half of one-core runtime as cores were added, and crossover became the largest phase at about 45% of runtime on 16 cores. [T004 22:05–24:26] *Team, caption.* In 2025, Gurobi reported that its existing parallel barrier code had been in use in essentially the same form for about 15 years and that its factorization scaled well to 32 cores, with little experience beyond 64 cores. [T007 26:21–27:21]

**Pitfalls and interactions** — Square blocks ran 3–21% slower than panels on 1991 workstations, 16% faster on the dense matrix; he expected shrinking caches and growing problems to turn this, and found panels not robust for large problems or small caches. [D005 pp. 42–47] [D009 pp. 72, 76–77] Iterative solvers were historically inaccurate and often non-convergent, faults PDHG is forgiven, so he re-opened them (*stated, caption*). [T007 28:39–29:29] *Stated.* The 1992 thesis’s DECstation 3100 and IBM RS/6000 Model 320 tests found that supernode–supernode primitives often lost performance against supernode-pair methods on the small benchmark matrices because looking for reuse added work. [D009 pp. 32, 53–55] *Co-signed.* The tree-dissection draft warns that a dense column of `A` can cause severe fill in the normal-equation form `A(D + H)⁻¹Aᵀ`. [D028 p. 10] The draft describes LOQO factoring the larger symmetric quasidefinite reduced KKT system with a modified Cholesky code that can select diagonal pivots by a fill-reducing heuristic before the numerical values are known. [D028 p. 10] *Co-signed.* The 1991 comparison favored multifrontal for predictable runtime. [D005 p. 48] With copied square blocks, its copying is bounded at one copy per matrix entry and it computes relative indices once per supernode. [D005 p. 48] The update stack can vary widely in size, making multifrontal storage less predictable. The report also identifies larger storage requirements. [D005 p. 48] The thesis also warns that left-looking copying can occur more frequently on matrices unlike the benchmarks. [D009 pp. 79–80]

**Test it** — *Bound the payoff before building* (Method 3): factorization's share at your core count and the kernel's saturation curve, before porting [T007 17:07–22:55]; *Stay inside the general framework* (Method 4): keep the hand-over path. *Co-signed.* The ICCG report put the preconditioner’s two triangular solves at roughly half of iteration time and evaluated triangular-solve implementations on an SGI 4D/340. [D008 TR pp. 2, 4] With no speedup in those solve steps, even ideal acceleration of the remaining work would cap total speedup at about twofold. [D008 TR p. 20]

**Not in the record** — Gurobi's factorization algorithm; dense-column handling; the iterative solver's trigger.

### 2.4 Fill-reducing ordering for interior-point LP

**What and when** — *Co-signed* with Hendrickson (Sandia), he at SGI (1996–98): orderings compared on CPLEX's own LP matrices; AMF was his code. [D032 preprint pp. 1–4]

**Build it**

1. Prefer AMD to MMD: equal quality, much faster. [D032 preprint pp. 5, 7]
2. For fewer flops, AMF replaces a vertex's degree by an estimate of the fill it creates. [D032 preprint pp. 2–4]
3. Find vertex separators directly: coarsen to under 50 vertices; start vertex FM with all vertices in the separator; refine every two levels [D029 pp. 4–6], by vertex FM, then minimum-weight vertex covers from max-flow. [D030 preprint pp. 7–8] *Co-signed.* For vertex FM, weight each coarsened vertex by the number of original vertices it represents. [D030 preprint p. 7] The gain from moving a vertex from the separator into one side is its weight minus the total weight of its neighbors pulled into the separator from the opposite side. [D030 preprint p. 7] Use gain buckets for constant-time move selection. Let each vertex enter the separator at most once per inner loop. Compute each newly entering vertex’s gain in time proportional to its degree and update the gain of each of its neighbors already in the separator in constant time per neighbor. [D030 preprint p. 7] The resulting inner-loop work is bounded by the sum of graph degrees, `2|E|`. [D030 preprint p. 7]
4. Recurse to pieces of 1/32 of the vertices, constrained AMD on the pieces, AMD or AMF on the separators [D029 p. 5] [D032 preprint pp. 3, 5]; allow up to 70% of the vertices in one piece. [D030 preprint p. 12]
5. Compress identical-adjacency vertices in O(|E|): under 3% of ordering time when useless, so it stays on [D030 preprint pp. 4, 12–13], though it did nothing on LP matrices. [D029 p. 6]
6. Weigh ordering time by reuse: one ordering serves 30–60 solves. [D032 preprint pp. 1, 6]
7. *Co-signed.* In the tree-dissection draft for LOQO, assign integer elimination priorities to diagonal pivots from the scenario tree. [D028 p. 11] Exhaust priority zero before priority one and continue in that order, selecting pivots by minimum degree within each class. [D028 p. 11]

**What it gained, what it cost** — 22 large LPs, geometric means relative to MMD: flops AMD 1.00, AMF 0.86, vertex-separator dissection 0.54, with AMF on the separators 0.48; ordering 14 (AMD), 9 (AMF) and about 4 (dissection) times faster. [D032 preprint pp. 5–7] *Co-signed.* In BEND’s 1997 comparison on 22 LP matrices from NETLIB and SGI customers, finding vertex separators directly improved factorization flop counts by 48% over deriving them from edge separators, at about the same ordering time. [D029 p. 6] Allowing imbalance improved the flop count by 22% with a minimal increase in ordering time. [D029 p. 6] Adding iterated weighted vertex cover to vertex FM improved it by another 8%, with a reported 10–20% increase in ordering time across the comparison. [D029 pp. 6–7] Applying minimum degree to separator vertices improved it by a further 9% with minimal runtime impact. [D029 p. 7] The complete BEND method used 0.50× AMD’s factorization flops, 0.74× its factor storage and 3.8× its ordering time in geometric mean. [D029 p. 7] *Co-signed.* On BEND’s LP matrices, METIS used 1.13× AMD’s factorization flops and 1.3× AMD’s ordering time in geometric mean. [D029 p. 7] *Co-signed, abstract.* Eisenstat and Rothberg’s 1998 comparison reports that approximate minimum mean local fill, a modification of minimum degree, reduced factorization work by roughly 25% with a small increase in ordering runtime. [D031]

**Pitfalls and interactions** — Edge-separator dissection raised flops on 12 of the 22 LPs [D032 preprint p. 5]; 52% fewer flops is a smaller cut in interior-point time. [D032 preprint p. 6] *Co-signed.* In the interior-point LP tests on the SGI `R8000` Power Challenge, MMD often had to rescan a high-degree vertex’s full adjacency list when eliminating one of its neighbors. [D032 preprint pp. 4, 7] FLEET12 had 18,835 vertices and one of degree 18,699, so nearly every elimination forced that update. [D032 preprint p. 7] Variable degrees also left fewer vertices tied at minimum degree, and greater connectivity left fewer of those independent, reducing the number eliminated together. [D032 preprint p. 7] *Co-signed.* When a good vertex separator contains a high-degree vertex, cutting its incident edges can be expensive for an edge separator, which can favor leaving that vertex inside a partition and yield a larger derived vertex separator. [D032 preprint pp. 5–6] [D030 preprint p. 13] In the separate revised-preprint experiment on 25 matrices, the edge and direct vertex methods both allowed imbalance. The methods differed by more than five in the mean degree of their top-level separator vertices on 12 matrices, and the direct vertex method had the higher mean on 10 of those 12. [D030 preprint p. 15] The vertex method also typically gave better orderings when degrees were relatively uniform, so high-degree vertices explained only part of the difference. [D030 preprint pp. 13–15] *Co-signed.* On SATELLITE, edge FM, vertex FM and vertex FM with AMF on separators used 1.67×, 1.18× and 1.07× MMD’s factorization flops, and took 2.36×, 2.72× and 2.74× MMD’s ordering time, respectively. [D032 preprint pp. 5, 7] *Stated.* Barrier computes its fill-reducing order once for a fixed nonzero pattern, but ordering is harder to parallelize than factorization and can still cost appreciable time on many-core machines. [D054 pp. 3–4] In the Gurobi 13.0 growth study, ordering time grew faster than interior-point iteration time on the generated Fleet family. [D054 pp. 6–8, 11, 14]

**Test it** — *Price every gain, the complexity included* (Heuristic 8): ordering time and tree height beside flops [D029 pp. 6–7], on the production solver's presolved matrices in the application's order. [D032 preprint pp. 3–4] [D030 preprint p. 11]

**Not in the record** — Gurobi's ordering; end-to-end barrier times. [D032 preprint p. 6]

### 2.5 Crossover and its starting basis

**What and when** — *Team* deck he co-signed (presenter Maes): initial basis selection, shipped in Gurobi 5.5 (2014) [D045 pp. 1, 31]; *stated*, 2025: crossover's phases. [D052 pp. 3–4] *Stated.* A basic optimal solution typically leaves most variables at bounds, which matters in MIP, gives simplex a starting basis for reoptimization after small model changes, and can be represented by the list of basis columns. [D051 pp. 3–4] In the published account of Gurobi 13, the root LP relaxation is typically solved by simplex, interior point, or both concurrently, with the default choosing automatically. [D055 p. 5] Gurobi always computes basic optimal solutions to LP relaxations and follows an interior-point relaxation solve with crossover. [D055 p. 5]

**Build it**

1. Phases: basis construction, dual push, primal push, cleanup by simplex; each superbasic costs one pivot; in Gurobi 13 (2025) dual pushes went first by default. [D052 pp. 3–4]
2. Aim at a sparse, well-conditioned, near-optimal basis from columns with small reduced costs; eliminate singletons (the kernel shrinks about 4X), then factor by left-looking LU with threshold pivoting and a static COLAMD-like order, stopping after r pivots, as Phase I supplies slack columns. [D045 pp. 6–14] *Team.* In threshold partial pivoting, choose the candidate with the sparsest row estimate among those that pass the numerical pivot threshold. [D045 p. 13] *Team.* In left-looking Gilbert–Peierls LU, build the factors one column at a time and use depth-first search in the graph of `L` to find the pattern of the sparse triangular-solve result. [D045 pp. 15–17] In Eisenstat–Liu symmetric pruning, after column `k` is computed, prune edge `(j, p)` for `j < k < p` when `U_jk`, `L_kj` and `L_pj` are nonzero, except when `L_pk` was dropped for being below the magnitude tolerance. [D045 pp. 18–22]
3. Tighten barrier first (BarConvTol = 1e-12 in his 2026 runs) and start crossover only after convergence; its typical failure is a badly infeasible basis handed to simplex. [D054 pp. 5, 11]

**What it gained, what it cost** — Against Gurobi 5, internal LP set: 10X faster where selection takes at least 1 s; condition number 1.5X better overall and 36X where κ > 10⁸. [D045 pp. 4, 24]

**Pitfalls and interactions** — On 16 cores crossover took the largest share of barrier time, about 30% over 1 s and 45% over 100 s (*team, caption*). [T004 22:05–24:26] It struggles with degeneracy on a large optimal face or an ill-conditioned start. [T001 56:22–57:08] After PDHG, an expensive crossover means many primal superbasics or a troubled push phase. [D052 p. 4] *Team.* The crossover deck reports that the initial-basis selection method introduced in Gurobi 5.5 produced better-conditioned bases and avoided later numerical trouble on several numerically challenging models. [D045 p. 31] *Team.* The basis-selection deck flags the Nugent quadratic-assignment models `nug15` and `nug20` as initial-basis factorization outliers among models taking at least 1 s in that phase. [D045 pp. 28–29] On `nug15`, the right-looking Markowitz codes GRB and LUSOL produced 32,100/53,363 and 63,301/27,020 nonzeros in `L`/`U`, respectively. [D045 p. 29] Multifrontal COLAMD in UMFPACK produced 2,220,031/942,162, early left-looking COLAMD in CLU produced 5,127,929/2,697,188, and CLU with sparsest-row pivoting and dropping produced 1,816,983/511,944. [D045 p. 29] *Stated, caption.* Rothberg said crossover codes were built to handle the nontrivial errors that barrier can occasionally return, within limits. [T007 40:36–41:03] *Team, caption.* In the 2025 comparison of five difficult LPs mentioned in PDHG papers, barrier reached an interior solution on Grid 10 in about 190 s, and crossover failed to converge. [T007 42:14–49:03] For PDHG on that model, tightening the tolerance reduced crossover time and increased PDHG iteration time by more than it saved. [T007 46:32–47:20] *Team, caption.* Crossover in the 2025 GPU experiments ran on the Grace Hopper system’s host CPU. [T007 54:14–54:45] *Stated, caption.* Rothberg judged a GPU crossover port difficult because simplex and crossover expose little parallelism. [T007 54:14–54:45]

**Test it** — *Accuracy is part of the result* (Method 5): condition number beside speed. [D045 pp. 24–25]

**Not in the record** — A crossover designed for inexact starts, which he names an open problem (*caption*). [T007 55:13–56:01]

### 2.6 Concurrent crossover from PDHG iterates

**What and when** — *Stated*, pre-release Gurobi 13.0 (2025): race crossover from intermediate PDHG iterates instead of choosing when to switch. [D051 pp. 4–5]

**Build it**

1. Each time PDHG's maximum residual falls below a target, launch crossover on a CPU thread from the iterate and divide the target by 10; at the final tolerance crossover runs on the main thread; the first basis wins (up to four threads plus the main one at εcross = 1e-2, εrel = 1e-6). [D051 pp. 4–5]
2. On a GPU machine the CPU is nearly idle; on a CPU, reserve a few threads (4 of 16), as PDHG saturates memory bandwidth with few. [D051 pp. 5–6]

**What it gained, what it cost** — EPYC 7313P and GH200, 1 h, shift 1 s, wins at 10%: 2.08x (CPU) and 1.49x (GPU) over baseline PDHG on 43 Mittelmann LPs, where the default concurrent LP led that baseline 5.10x and 2.75x, so the set was set aside [D051 pp. 5–7]; 1.53x and 1.20–1.24x on the 90-model PDHG-friendly set. [D051 pp. 8–9] *Stated.* On the 90-model, mostly proprietary PDHG-friendly set, the performance ratios for the default concurrent LP solver versus baseline PDHG were 1.32 on the EPYC 7313P and 0.33 when baseline PDHG ran on the GH200 GPU. [D051 pp. 5–6, 8] A ratio above one favors the default, so baseline PDHG was about three times faster in the GPU comparison. [D051 p. 8] *Stated.* At the paper’s 10% win/loss threshold, the default’s counts were 42 wins and 33 losses on CPU, and 4 wins and 82 losses in the GPU comparison. [D051 pp. 6, 8] *Stated.* The 1.20× and 1.24× GPU speedups over baseline PDHG correspond to first crossover starts at `εcross = 1e-2` and `1e-4`, respectively, with `εrel = 1e-8` in both tests. [D051 pp. 8–9] The CPU concurrent run used `εcross = 1e-2` and `εrel = 1e-6`. [D051 p. 9] *Stated.* Against baseline PDHG, concurrent crossover won and lost 46 and 15 models on CPU, 32 and 22 on GPU at `εcross = 1e-2`, and 35 and 17 on GPU at `εcross = 1e-4`. [D051 p. 9]

**Pitfalls and interactions** — Early threads contending with the main one caused the losses; the crossover was tuned for interior point; determinism is not discussed. [D051 pp. 4–7, 9]

**Test it** — *The baseline is what the user can already run* (Method 1); determinism as in §8.2; log the winning rung per model and trim rungs that rarely win. [D051 pp. 7–8] *Stated.* On the 90 friendly models, the winning CPU crossover counts at start violations of `1e-2` through `1e-6` were 12, 20, 17, 31 and 10. [D051 p. 8] The GPU run extended the ladder to `1e-8`, with six concurrent threads plus the final crossover, and the counts from `1e-2` through `1e-8` were 0, 6, 15, 23, 23, 12 and 11. [D051 pp. 5, 8]

**Not in the record** — Per-model results and run-to-run variability.

### 2.7 PDHG as a warm start for interior point

**What and when** — *Stated*, Gurobi 13.0 extended (2026): loose PDHG, a centred point, then interior point. [D053 pp. 4–6] The step-length guarantees require iterates close to the central path, where the primal and dual equations hold and the complementarity products `x_j z_j` share a common target `μ` that goes to zero. [D053 p. 4] An optimum from before a bound change or a new cut can be infeasible on the changed LP. [D053 p. 4] A raw PDHG point often has variables at bounds with zero complementarity products, and a generic start need not have nearly equal products. [D053 p. 4] *Inferred.* The 2026 centering step addresses the difficulty reported for the raw 2025 hand-off. [T007 29:42–30:25] [D053 pp. 4–5] *Stated.* The centered starts reduced interior-point iteration counts on some models, with stalls still possible. [D053 pp. 9, 11–12]

**Build it**

1. Use it where PDHG far outpaces the alternatives, the consumer needs more accuracy than PDHG reaches in time, and a few interior-point iterations are cheap. [D053 p. 13]
2. Centre: μtarget = max(xᵀz/n, μmin); floor each x_j and z_j at αmin; move the smaller of each pair toward μtarget over the other, within ±δmax, then the other; μmin = αmin = 1e-6, δmax = 1e-4. [D053 pp. 4–5]
3. Work in the scaled model; while steps stay below 1e-6, multiply αmin by 10. [D053 p. 5]
4. Stop PDHG at εrel = 1e-4 for this start (crossover prefers 1e-6). [D053 p. 8]
5. *Stated.* Invoke interior point only if presolve leaves the model unsolved and PDHG reaches its specified tolerance within the time limit. [D053 p. 11]

**What it gained, what it cost** — From 1e-4: 35 of 43 public and 1,725 of 2,066 mixed models solved, interior-point iteration ratios 0.51 and 0.55 against a cold start; from 1e-6: 37 of 42 and 1,726 of 1,984, at 0.30 and 0.35. [D053 p. 11] Cold interior point still won on the public set, 1.16 against 2.17 (PDHG at 1e-4 = 1.00), the hybrid's mean covering only its 35 solved models. [D053 pp. 8–9] *Stated.* On the broader public and customer LP set, run on the 8-core AMD EPYC 4364P cluster, Table 5 records convergence in at most 10 interior-point iterations on 318 of 2,090 cold solves, 793 of 1,725 solves started from PDHG at `εrel = 1e-4`, and 1,029 of 1,726 started from `εrel = 1e-6`. [D053 pp. 6, 11–12] The numbers presented to interior point were 2,179, 2,066 and 1,984, respectively. [D053 p. 12]

*Stated.* Table 1 used the 43 public Mittelmann LPs with a 10,000 s limit in extended Gurobi 13.0 on a GH200, with PDHG on the Hopper `H100` and cold interior point on the Grace CPU without crossover. [D053 pp. 6–8] Relative times use PDHG at `εrel = 1e-4` as the baseline, and each model’s maximum violation is measured on the original model after undoing presolve and scaling. [D053 pp. 6, 8]

| Method | Models solved | Relative time (geometric mean) | Maximum violation (geometric mean) | Evidence |
|---|---:|---:|---:|---|
| PDHG, `εrel = 1e-4` | 43 | 1.00 | 5e-2 | [D053 p. 8] |
| PDHG, `εrel = 1e-6` | 42 | 2.29 | 3e-4 | [D053 p. 8] |
| PDHG, `εrel = 1e-8` | 42 | 3.56 | 1e-5 | [D053 p. 8] |
| Cold interior point, no crossover | 42 | 1.16 | 1e-8 | [D053 p. 8] |

The three tighter alternatives missed their target on the same model, `ns1688926`. [D053 p. 8]

**Pitfalls and interactions** — Recomputing slacks hurt convergence; warm starts can stall; the hybrid was over 10% faster on 6 models and slower on 16. [D053 pp. 5, 9, 12] *Team, caption.* In 2025, Gurobi reported that handing a raw PDHG iterate to barrier appeared to give barrier little scope for progress. [T007 29:42–30:25]

**Test it** — *Score an optional heuristic by the quality-time frontier, and count anecdotes both ways* (Heuristic 3).

**Not in the record** — How often the three conditions hold on a given set. [D053 p. 13]



### 2.8 PDHG as an LP engine

**What and when** — *Stated.* Primal-dual hybrid gradient (PDHG) is a first-order LP method whose inexpensive iterations map well to GPUs and can converge slowly. [D054 p. 4] *Team, caption.* In March 2025, Rothberg reported multithreaded CPU and GPU implementations that followed the 2021 Google PDLP paper and were integrated into Gurobi 12.0. [T007 25:52–26:21] The GPU implementation was still unreleased at the time. [T007 26:08–26:21] *Stated.* The October 2025 concurrent-crossover paper reports experiments with both CPU and GPU implementations in pre-release Gurobi 13.0. [D051 pp. 1, 5] The PDHG implementation in that pre-release build closely followed cuPDLP+. [D051 p. 5]

**Build it**

1. *Stated.* Compute the directions with a pair of sparse matrix–vector products, a few dense vector additions and dot products, and scalar operations. [D054 p. 4] *Stated, caption.* The sparse products use the LP’s constraint matrix and make the iteration heavily dependent on memory bandwidth. [T007 1:04–1:55]

**What it gained, what it cost** — *Team, caption.* In the separate 2025 webinar measurement on `zib01`, the 12-core Ryzen 9 9900X with 90 GB/s of memory bandwidth flattened at about 9 PDHG iterations per second, and the 72-core Grace with 384 GB/s reached about 55 iterations per second and saturated at forty-some cores. [T007 18:42–20:44] Hopper reached about 450 iterations per second, about 8× Grace on the same system. [T007 20:27–21:02] *Stated.* In the pre-release Gurobi 13.0 paper, Hopper on the GH200 ran PDHG iterations on large models about 25× as fast as the 16-core AMD EPYC 7313P and about 11× as fast as Grace. [D051 pp. 5–6, 9] The paper says Grace could saturate its memory system with 10 of its 72 cores. [D051 p. 9]

**Pitfalls and interactions** — *Stated, caption.* Rothberg contrasted a typical PDHG default of `1e-4` relative with Gurobi’s typical `1e-6` absolute default for barrier and simplex. [T007 1:55–2:23] Parameter changes could alter PDHG iteration counts by a factor of ten or more, and some models still failed to converge. [T007 2:11–2:38]

**Test it** — *Bound the payoff before building* (Method 3). *Stated, caption.* Rothberg compared PDHG with HPCG and barrier’s sparse factorization with LINPACK. He grouped STREAM and HPCG as memory-bound benchmarks and LINPACK and HPL as compute-bound benchmarks. [T007 17:51–18:42] The webinar’s independent matrix multiplications topped out at about 1 TFLOPS on the Ryzen 9 9900X, 1.5 on Grace, 4.5 on a 96-core EPYC and 34 on Hopper, with flattening CPU curves attributed to memory-system saturation. [T007 21:02–22:55] *Inferred.* Measure kernel throughput across core counts on the intended system before estimating the gains from a GPU port. [T007 17:07–22:55]

**Not in the record** — The cited kernel measurements give throughput on the reported machines; production GPU dispatch thresholds are outside those measurements. [T007 17:07–22:55, 25:52–27:36]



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

