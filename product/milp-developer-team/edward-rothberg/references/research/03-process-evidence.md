# Edward Rothberg · 03 Process evidence (what he actually did)

- Researcher: Edward (Ed) Rothberg; DBLP 82/5663 (27 records, 1989–2020) and 15/5276 "Edward E. Rothberg" (2 records, 1991 and 1996), both pulled through the DBLP SPARQL endpoint on 2026-12-04
- Dimension: research agent 03 of 06, process evidence (nuwa research-craft, Phase 1)
- Research date: 2026-12-04
- Sources consulted: 39 (29 primary: his papers, reports, patents, talks and one profile he wrote; 10 secondary: colleagues' accounts, benchmark pages, newsletters, DBLP). WebSearch calls: 3
- Local corpus: `references/sources/papers`, `essays`, `software` and `publications` held only `.gitkeep`. `talks/` held nothing when this run started; files that other agents added to it during the run were not used as sources. `private/` was not opened. Nothing here is from user-supplied material.
- Quotation policy for this note: wording from sources is paraphrased, with a page or timestamp pointer so a later stage can check it. One short verbatim quotation is used (E8). Nothing else in quotation marks is a quotation.
- Tags: [practice] = what papers, reports, patents or records show he did; [stated] = what he said about his own or Gurobi's practice (a self-report, even when it carries data); [observed] = what colleagues or third parties reported; [inferred] = my inference, with its basis. P = primary, S = secondary. "Co-authored, role not divided" means the source does not say which author did what.
- The code is closed (CPLEX, Gurobi). There are no public repositories, commit logs, OpenReview threads or errata to read. Process evidence here comes from experimental sections of papers and reports, patents, his technical talks (with numbers), and colleagues' accounts.

## 0. What was opened

| Read in full or in the relevant sections | Abstract or metadata only | Could not open |
|---|---|---|
| IJCAI 1989 ATMS paper [S1]; 1992 ORNL/IMACS paper [S2]; RIACS-TR-94-13 [S4]; BEND 1997, PDF pp. 8–9 (scanned, read as images) [S5]; "Closing the Gap" preprint, §§1, 3, 4 [S6]; ZIB-Report 16-44, §1.1, parts of §3, §9 [S7]; Simons 2013 talk captions [S26]; 2020 and 2025 webinar captions, 2019 fireside chat captions (in parts) [S27–S29]; INFORMS profile [S30]; Optima 101 pp. 3–4 [S31]; Bixby and Achterberg interview captions (passages, re-fetched in this run) [S32, S33]; Trick blog and Lustig's comment [S34]; Mittelmann's EURO 2019 slides and bench page [S35, S36]; Gurobi blog [S37]; Optima 72 [S38] | RINS paper (Springer abstract and affiliations) [S8]; polishing paper (Crossref abstract) [S9]; patents US 8,924,341 and US 11,418,030 (Google Patents via WebFetch, OSTI record) [S10, S11]; thesis (OSTI abstract) [S3]; SISC 1994, SISC 1996, SIMAX 1998, IJOC 1998, SISC 1998, SISC 1999, PP95, ISCA 1993, SODA 1996, ISMP 1994 (abstracts from Crossref or OSTI) [S12–S21]; Danna thesis record [S39] | Thesis full text (DTIC and Stanford SearchWorks refuse automated clients); ACM DL papers (TOMS 1991, SC'93, ISCA 1993, SPAA 1994, ASPLOS 1991: HTTP 403); "Gigaflops in linear programming" (ORL 1996, paywalled) [S22]; Bixby–Rothberg 2007 [S23]; Bixby et al. 2004 [S24]; IBM documentation on solution polishing (JavaScript-only page) |

## 1. Dated events, with the fork at each

### E1 · 1989 · Parallel ATMS at Stanford: a direction he dropped

- [practice, P] **Situation.** Graduate student with Anoop Gupta (DARPA contract, ONR fellowship). The assumption-based truth maintenance system (ATMS) was the bottleneck of AI problem solvers. Target machine: a 16-node Encore Multimax, 0.75 MIPS per node [S1 PDF p. 2 = proceedings p. 200].
- [practice, P] **What he did first.** He wrote a fast sequential C implementation and showed it beat de Kleer's Lisp ATMS before parallelizing. The paper says this was necessary because parallel speedups would be measured against the sequential code [S1 p. 200]. Test inputs were three real problem-solver traces (QPE from Forbus, a trace that had exposed a bug, 8-queens), supplied by de Kleer and Forbus [S1 pp. 200, 205].
- [practice, P] **How he debugged the speedup.** From the time each trace spent inside the global lock (3%, 15%, 6%) he expected speedups of 7 or more. On 14 processors he measured 3.9, 1.6 and 6.5. He then measured processor idle time (54%, 72%, 5%) and traced it to grain-size variance: one justification accounted for 43% of a trace's runtime. Finer tasks and a modal access scheme for the environment database raised speedups to 4.7–8.4 on 14 processors [S1 pp. 203, 205].
- [practice, P] **Outcome and how he explained it.** The conclusions concede that the parallelism was harder to exploit than it looked, that every attempt to shrink the grain size blew up the total work, and that a new insight would be needed for large speedups [S1 p. 205].
- [inferred, from DBLP S25] **The fork.** Keep working on parallel AI, or move. DBLP has no further ATMS or AI paper. From 1990 every paper is sparse matrix factorization, machine-oriented numerical code whose work is easier to schedule.

### E2 · 1990–1992 · Blocked sparse Cholesky for workstations and small shared-memory machines

- [practice, P] **Thesis programme** (Stanford, November 1992, STAN-CS-92-1459) [S3, abstract]: measure how the popular sparse Cholesky methods use the memory hierarchy, find that they use it poorly, block them for data reuse, and show about a threefold speedup over popular codes such as SPARSPAK on workstations. Then extend to small parallel machines by distributing panels (contiguous columns with nearly the same structure), with a performance framework that also explains the methods' limits.
- [practice, P] **The 1992 ORNL/IMACS paper** (with Esmond Ng and Barry Peyton of Oak Ridge) [S2] shows the experimental routine of that period:
  - Machine chosen for a reason: an SGI 4D/380 workstation (8 MIPS `R3000` processors), whose cache-dependent processors and limited bus bandwidth were the problem being attacked [S2 PDF p. 6].
  - Matrices: eight BCSSTK structural matrices from the Harwell–Boeing collection, all ordered with multiple minimum degree [S2 PDF pp. 6–7].
  - Baselines: speedups measured against fast serial implementations of each algorithm; the old parallel column algorithm run alongside [S2 PDF pp. 6–7].
  - A parameter sweep (panel widths 2 to 32) with the best width reported per matrix, plus the remark that results were robust except at the smallest widths [S2 PDF p. 6].
  - Results: parallel efficiency 41–47% for the column method against 73–80% for the panel method; 9.7–10.9 times faster than the sequential column code on eight processors [S2 PDF p. 7].
  - What was not done is said plainly: a planned Cray C90 test did not happen because they could not get access [S2 PDF p. 6]. Two ideas tested in preliminary runs (reordering inside supernodes, domains) are reported as having little effect [S2 PDF p. 8].
- [practice, P] **The fork.** Whole-supernode tasks were too coarse to keep processors busy, and single columns gave too little cache reuse. He took the middle (panels) and chose a simple constant panel width after the sweep, leaving optimal paneling as an open question [S2 PDF pp. 5–6].
- Era: DARPA- and DOE-funded university work; one 8-processor workstation; public test matrices.

### E3 · 1992–1996 · His own performance model rules out his own method, and he moves to 2-D blocks

- [practice, P] The thesis framework concludes that panel methods are inappropriate for large parallel machines because they do not expose enough concurrency [S3, abstract]. These are the methods he had just built in E2.
- [practice, P] Next papers, written at Intel's Supercomputer Systems Division in Beaverton (affiliation on the OSTI records of the 1993 ISCA and SC'93 papers and the SC'94 paper): a 2-D sub-block decomposition that is simple to implement, slightly faster than column and panel methods on small machines, with much more potential on large ones [S12, abstracts].
- [practice, P] SISC 1996 [S13, abstract] names three preconditions for good distributed sparse factorization and checks each: level-3 BLAS kernels instead of level-1, more interprocessor bandwidth (Paragon against iPSC/860), and test matrices whose sizes match what people would actually factor on large machines. It reports 650 Mflops on 32 Paragon nodes, 1 Gflop on 64 and 1.7 Gflops on 128, and compares panel with block methods directly.
- [inferred] Pattern: he dropped his own earlier design once his own model showed its ceiling, and he treated an unrepresentative test set as one of the causes of the field's poor results.

### E4 · 1994 · Diagnosing load imbalance in block fan-out factorization (Intel SSD, with Robert Schreiber of NASA Ames/RIACS)

Source: RIACS-TR-94-13 [S4], the preprint of the Supercomputing '94 paper.

- [practice, P] **Diagnosis by bound.** He defined overall balance (total work over P times maximum work per processor) as an upper bound on efficiency. He found achieved efficiencies of 16–58% that the bound did not fully explain. He then split the imbalance into row, column and diagonal parts and found diagonal imbalance largest, with a structural explanation: dense diagonal and subdiagonal blocks all land on the diagonal processors [S4 PDF pp. 6–8].
- [practice, P] **Candidate heuristics tested side by side**, including one included only for comparison because they expected it to do worse. The text says they had intuitive guesses about the winner but let the test matrices decide [S4 PDF p. 9]. Result: about 20% faster on a Paragon, and the remapping mattered more than which remapping was used [S4 PDF pp. 9–10].
- [practice, P] **Baseline chosen for the question.** Efficiency was measured against the parallel code on one processor, not a faster sequential code, because the aim was to understand the parallel algorithm. Absolute Mflops were also reported [S4 PDF p. 6]. Compare E1 and E2, where the fast sequential code was the baseline.
- [practice, P] **Alternatives tried and dropped, with reasons** [S4 PDF pp. 10–11]:
  - a finer heuristic balanced the load 10–15% better but did not run faster, which he read as confirming that balance was no longer the bottleneck;
  - relatively prime processor grids (63 or 99 processors instead of 64 or 100) were simpler but gained less (17–18% against 20–24%);
  - a subtree-to-subcube mapping cut communication volume by up to 30% but worsened balance, and was slower because communication was not the bottleneck on that machine;
  - varying the block size over the factorization turned out, against intuition, to do nothing for balance.
- [practice, P] **Next bottleneck found the same way.** Instrumentation showed communication under 20% of runtime even on 196 nodes. A critical-path analysis showed room for 30–50% more speed. That pointed to task scheduling [S4 PDF p. 11]. The SIAM PP95 follow-up reports another 10% from priorities based on elimination-tree depth [S18, abstract].
- [practice, P] **Test matrices from users.** Besides dense and grid problems and Harwell–Boeing matrices, the large runs used a helicopter rotor-blade model supplied by Horst Simon (NASA Ames) and 10FLEET, an airline fleet-assignment LP supplied by Roy Marsten of Delta Airlines [S4 PDF pp. 10–11]. Nearly 3.2 Gflops on a 196-node Paragon [S4 abstract].
- Era: a vendor's research group with access to a 196-node machine; a two-person collaboration.

### E5 · 1993–1994 · A parallel MIP code at Intel (account only)

- [observed, S] Bixby says Rothberg's first job after Stanford was at Intel, where he implemented a parallel MIP code [S31 p. 3]. No paper, report or other account was found. DBLP's Intel-era records are all sparse factorization or architecture papers [S25]. See Gaps.

### E6 · 1994–1996 · Experimental algorithmics with David S. Johnson (co-authored, role not divided)

- [practice, P] ISMP 1994 talk with Johnson, Bentley and McGeoch [S21, abstract]: running time against tour quality for many efficiently implemented TSP heuristics, from 100 to 1,000,000 cities. Conclusions were checked on random Euclidean instances and on the more structured TSPLIB instances.
- [practice, P] SODA 1996 with Johnson and McGeoch [S20, abstract]; Rothberg's affiliation on the OSTI record is Silicon Graphics.
  - The Held–Karp bound is computed (exactly up to about 30,000 cities) and shown to stand in for the optimal tour length when judging heuristics; it also reduces variance in experiments on random instances.
  - Asymptotic estimates (C_OPT ≈ 0.7124 ± 0.0002 for random Euclidean instances) contradict the commonly cited 0.749 and 0.765, and with them the claims of good heuristic performance that rested on those constants.
- [inferred] This shows the habit of checking a received benchmark number against a better-measured reference. Which parts were Rothberg's is not stated.

### E7 · 1995–1997 · SGI: parallel barrier for CPLEX, sold to airlines

- [observed, S] Bixby's accounts [S31 p. 3; S32 1:28:07–1:30:15]:
  - CPLEX built a partnership with SGI, which wanted to sell machines and enter the airline market.
  - Rothberg's parallel barrier, which Bixby calls the first parallel barrier, was linked into CPLEX together with his Cholesky expertise.
  - The code ran about 40 times faster than OSL's interior-point code on large fleet-assignment models. It became a must-have when an airline merger's due diligence needed many fleet scenarios quickly.
- [practice, P] Rothberg's own 1994 report already benchmarked on an airline fleet-assignment LP matrix (10FLEET, E4). His 1996 paper with Irvin Lustig (then at CPLEX), "Gigaflops in linear programming", ORL 18(4):157–165, DOI 10.1016/0167-6377(96)83270-6 [S22], was not read.
- [practice, P] The same years' work targets interior-point LP directly:
  - fill-reducing orderings evaluated on large LP problems; a nested-dissection-based method beats minimum degree [S15, abstract];
  - out-of-core Cholesky for the large systems that arise in interior-point LP, aimed at cheap workstations with 16–32 MB of memory. Straightforward versions of all three candidate methods did too much disk I/O. A hybrid left-looking/multifrontal method reached over 77% of in-core speed on 11 of 12 test matrices with 32 MB, and 67% on the twelfth, which is reported separately [S17, abstract].

### E8 · 1996–1998 · Ordering heuristics: a pre-selected test suite and the strongest baselines (with Hendrickson and Eisenstat)

- [practice, P] BEND, Hendrickson and Rothberg, SIAM Parallel Processing conference, March 1997 (Sandia SAND-97-0176C) [S5 PDF pp. 8–9, printed pp. 6–7]:
  - Test suite: 25 structures and fluids matrices (the largest Harwell–Boeing problems, the NASA Ames graph collection, a NASA Langley structural application, SGI customer applications) and 22 LP problems (NETLIB and SGI customers). The paper states: "The test suite was selected before any of the experiments were performed."
  - Baselines: the three widely used ordering codes (Liu's MMD, AMD, METIS). Once AMD proved the best minimum-degree variant, all further results are normalized to AMD. Primary metric: factorization flops, with factor nonzeros also tracked. Geometric means throughout.
  - Each ingredient's contribution reported separately:
    - compression roughly halves runtime on the structures and fluids suite, but the LP problems and the small set of scalar 3D problems did not compress;
    - computing vertex separators directly improves orderings by 6%, 19% and 48% for 2D, 3D and LP problems;
    - allowing separator imbalance gives 13%, 21% and 22%;
    - two refinement strategies give 13%, 13% and 8% at 10–20% more ordering time;
    - minimum degree on separators gives 12%, 8% and 9%.
  - A parallel-relevant second metric (elimination-tree height) is reported where one of their own steps hurts it (the AMD post-pass on separators).
  - Summary table: BEND needs 0.69, 0.24 and 0.50 of AMD's operations and 6.0, 5.4 and 3.8 times AMD's runtime. METIS is worse than AMD on 2D and LP problems.
- [practice, P] SIMAX 1998 with Eisenstat [S14, abstract]:
  - Tests a folk belief: against popular belief, minimum local fill gives significantly better orderings than minimum degree, at much higher runtime.
  - Then makes the better idea cheap: approximate minimum mean local fill cuts factorization work by about 25% for a small runtime increase.
- [practice, P] SISC 1998 [S16, abstract]: orderings 39% better than minimum degree on average, at about 2.7 times the runtime of multiple minimum degree. Quality and cost are reported together.

### E9 · 1997–2000 · CPLEX 6.5: rebuilding the MIP code (co-authored, role not divided in the paper)

- [observed, S] **Who did what.** Bixby: MIP took off when Rothberg and Zonghao Gu joined. Gu did the cuts and most of presolve. Rothberg added node presolve, probing and bound strengthening. The same passage goes on to heuristics being put in for the first time, without saying explicitly who did it [S31 pp. 3–4]. In 2023 Bixby described the two of them mining the theoretical backlog of cuts and other ideas into one CPLEX release, around 1997–98, and stressed the numerical and software-engineering difficulty [S32 1:33:12–1:33:32]. Rothberg's own profile: joined the CPLEX team in 1997 and led it as senior director of CPLEX R&D from 1998 to 2005 [S30].
- [practice, P] **Design rules, as documented in the five-author paper** [S6]. Node presolve is the part Bixby attributes to Rothberg; the node heuristics probably are too (see above):
  - Overall principle: apply many cooperating techniques to every model by default (the paper's word is barrage), implement each so it helps where it can and costs little where it cannot, and put much of the effort into detecting automatically that a technique is not helping and switching it off [S6 pp. 3, 12–13].
  - Node presolve is deliberately narrow: fast incremental bound strengthening that never changes the matrix [S6 pp. 13–15]. Its defaults: a limited number of passes; only for non-0/1 matrices; run on the first 100 nodes, then continued or dropped depending on its effect; re-checked every 100 nodes.
  - Node heuristics are dives [S6 pp. 15–16]: list fixing in several orders, at most five LP solves per dive, reduced-cost fixing, a quick version of node presolve to propagate fixings. All five heuristics run at the root; the most successful one is then run periodically.
- [practice, P] **Test protocol** [S6 pp. 20–22]:
  - MIPLIB 3.0 (59 models) is split into four groups instead of averaged: solved by both in under 10 s; solved only by the new version (10 models; 6.5's geometric mean 48.5 s); solved by neither (compare final gaps: 3.3 times better); hard but solved by both (19 models: 11.2 times faster).
  - They prefer an internal set of 80 largely proprietary models. It was built about two years earlier from the CPLEX model library: run with defaults on the fastest machine available; drop any model solved in under 100 s; run the rest for days with many parameter settings; keep those that some setting could solve, except a few needing over half a day. The paper calls the result difficult but solvable, given tuning.
  - Comparisons: 6.5 defaults against 6.0 defaults (66 wins, 10 losses, mean speedup 22.3); 6.5 defaults against 6.0 with the best settings known for each model (56 wins, 22 losses, 3.8).
  - Ablation in both directions: each feature switched off from defaults, and all six cut families off with each switched back on in turn. Gomory cuts were the largest effect and, the authors say, the biggest surprise. The printed impacts for node presolve and node heuristics are 9 each; units are not stated in the text read.
  - Exclusion stated: one model left out of the ratios because 6.0 stopped on basis singularities (footnote, p. 21). Machine: 500 MHz DEC Alpha 21264, 1 GB, 7,200 s limit.
- [practice, P] The paper closes with examples. By its own description on p. 3, two of them counter the idea that good defaults suffice for every model. The first is a customer model where 6.0 found no feasible solution in days of running and 6.5 found one. The printed 6.5 log shows two non-default settings: no fractional-cut passes, and a 1% gap tolerance matching the customer's stopping rule [S6 pp. 3, 22–23; the remaining examples not read].
- [inferred] The node presolve rule carries the cost-control style seen in E4: measure whether a component pays on this model, and stop it if not. The heuristics rule measures too, but uses the result to choose which of the five runs in the tree.

### E10 · 2002–2005 · RINS and guided dives (with Emilie Danna and Claude Le Pape, ILOG)

- [practice, P] Affiliations: Danna, ILOG S.A. (Gentilly) and the Avignon computer science lab (her PhD); Rothberg, ILOG Inc., USA; Le Pape, ILOG S.A. The page lists the institutions without marking them per author; this mapping follows their order. Online 21 May 2004; Math. Program. 102(1):71–90, 2005 [S8].
- [practice, P] What the abstract shows of the design [S8]:
  - two domain-independent neighbourhoods: RINS (the neighbourhood comes from the continuous relaxation and the incumbent, and is explored as a sub-MIP solved recursively) and guided dives (tree traversal steered toward nodes close to the incumbent);
  - baselines: default CPLEX MIP and the strongest published rival, local branching;
  - test set: very difficult MIP models;
  - three metrics: best solution within a time limit; ability to improve a given good or poor solution; time needed to diversify to a new solution.
  - Full text not read.
- [observed, S] **From paper to product.** Danna's thesis abstract says RINS was implemented in ILOG CPLEX 9 [S39]. Fischetti and Lodi (January 2006) say RINS has been in CPLEX since 9.0 and a local-branching heuristic since 9.1 [S38].
- [observed, S] Achterberg recalls Rothberg presenting RINS at the 2005 MIP workshop [S33 57:48]. Bixby credits Rothberg with an integral role in incumbent-improvement heuristics [S32 2:04:31].
- [inferred] **The fork.** Local branching (Fischetti and Lodi) was the established rival, and the RINS paper benchmarked against it and reported beating it. CPLEX, under the R&D group Rothberg led until 2005, still added a local-branching heuristic in 9.1. Why is not documented.

### E11 · 2005–2007 · Solution polishing: paper and patent

- [practice, P] Timeline: the paper was submitted in August 2005, per the citation in the patent [S10]. The patent was filed on 17 March 2006 (US 11/378,575, sole inventor Edward E. Rothberg; published 10 September 2009 as US 2009/0228417 A1; granted 30 December 2014 as US 8,924,341 B2; Google Patents lists IBM as original assignee and ILOG SARL among the current assignees). The paper appeared in INFORMS J. Comput. 19(4):534–541 in 2007 [S9].
- [practice, P] Mechanism, from the patent abstract [S10]:
  - a pool of the best distinct solutions found in the tree search;
  - mutation: pick seed solutions at random, fix a subset of integer variables to their seed values, solve the rest as a sub-MIP, add the results to the pool;
  - combination: fix the integer variables on which parent solutions agree, solve the sub-MIP, add the offspring.
  - The patent names CPLEX 9.1 as an example host solver [S10].
- [practice, P] The journal abstract [S9]: coarse-grained mutation and combination inside a large-neighbourhood framework, integrated in branch and bound, domain-independent, often better solutions on very difficult MIPs than the alternatives. Test set and baselines not read.
- [practice, P] The patent cites a Rothberg talk, "It's a Beautiful Day in the Neighborhood — Local Search in Mixed Integer Programming", without a date in the text read [S10]. Venue not found (Gaps).

### E12 · about 2006–2008 · Off the CPLEX team, on ILOG's semiconductor project

- [observed, S] Irv Lustig of ILOG, commenting on 13 April 2008: Rothberg had not worked on CPLEX for two years, and he and Bixby had been working on ILOG's FPO product [S34].
- [observed, S] Achterberg: when he joined CPLEX, Rothberg was on a chip-manufacturing project, not on CPLEX [S33 40:04–40:21]. Rothberg still attended the CPLEX off-site idea meetings and was one of the main sources of new ideas [S33 45:03–45:17].

### E13 · 2008–2009 · Gurobi: a new solver from a blank slate

- [observed, S] **Founding.** Bixby: within three or four weeks of leaving ILOG, Gu and Rothberg were working together on a plan. Bixby left separately and asked to join [S31 p. 4; S32 1:56:51]. Mittelmann: Gurobi showed first results at INFORMS in late 2008, after 18 months of which nine were coding by Gu and Rothberg [S35 slide 13]. Bixby at Gurobi: no development at all, but a lot of testing and pestering the developers about bad behaviour [S31 p. 4].
- [stated, P] **Rothberg's account, written about 2013** [S30]:
  - Building a solver from scratch was a large cost, but a chance to rethink the design using what the founders knew had and had not worked.
  - The first version (2009) was built for multicore machines and sold without extra charges for cores.
  - The redesign also brought better MIP heuristics, lighter object-oriented interfaces, interactive Python, and better infeasible-subsystem computation.
  - MIP performance had improved more than twentyfold since the first release, measured over a broad test set.
- [inferred] The fork: reuse nothing and rebuild for multicore, rather than port an existing design. Gurobi is closed code, so the redesign's details cannot be checked.

### E14 · 2013 · What his own measurements of parallel LP and MIP showed (Simons Institute talk) [S26]

All items are [stated, P]: he describes Gurobi's test practice and shows the data.

- **LP test set** [21:33–22:27]: 1,242 models from customers and public benchmarks. Models both algorithms solve in under 0.01 s are dropped as not worth measuring; models neither solves in two hours are dropped to keep testing tractable. About 810 remain. Statistic: geometric mean of runtime ratios, with dual simplex as an arbitrary baseline.
- **Threshold sensitivity** [23:30–24:38, 29:37–29:59]: at the 0.01 s threshold barrier (four cores, crossover included) is about 5% faster on average, though dual wins more often. Raising the threshold to 1 s changes the answer: barrier wins nearly twice as often as dual and is about twice as fast. He then pushes the threshold to 100 s for the parallel-speedup figures (results at 100 s not noted here).
- **Hardware**: a quad-core i7-3770K PC [22:48].
- **Explaining weak parallel speedups by a runtime breakdown** [27:05–28:05]: barrier speedups of 1.29, 1.51 and 1.7 on 2, 4 and 12 cores. Per-stage runtime fractions show presolve at about 12% and crossover growing as factorization shrinks.
- **Concurrent LP** [33:51–34:41]: three cores barrier and one core dual cut the geometric mean from 0.49 to 0.38. Adding primal simplex buys nothing.
- **Parallel MIP on MIPLIB 2010 (87 models)** [35:05–36:43]: 2.2 times faster on 4 cores, 3.3 times on 12. Plotting speedup against node count shows no speedup below about 1,000 nodes, about a third of the set. The root-time share is then used as an Amdahl bound [38:40–39:39].
- **Performance variability** [36:52–38:26]: one model ran 509 s by default and 23 s with only the random seed changed.
- **Release-over-release measurement** [46:12–47:34]: on models taking over 100 s, about 21 times faster cumulatively from 2009 to 2013. Since node throughput had not improved, he deduces that the gains came from solving fewer nodes, which shrinks tree parallelism.
- **Concurrent MIP** [47:52–49:27]: of the strategies tried (more or fewer cuts, heuristics, branching rules), different random seeds per machine worked best so far: 1.72 times faster on five cores, only 1.89 on 25 machines, on the MIPLIB models taking over 100 s.
- **Distributed MIP** [50:23–51:09]: near-linear speedup on 4 and 8 machines for three models needing 1–10 million nodes, tailing off at 16.
- **Test-set bias** [53:39]: in Q&A he says sets were chosen by runtime on one machine, trying not to favour either algorithm.
- **Linear algebra** [57:13–57:18]: Gurobi's barrier uses its own parallel sparse Cholesky, because interior-point properties it exploits make an off-the-shelf package harder to use.

### E15 · 2016 (journal 2020) · Presolve paper protocol (co-authored with Achterberg, Bixby, Gu and Weninger; role not divided)

From ZIB-Report 16-44 [S7]; journal version INFORMS J. Comput. 32(2):473–506, DOI 10.1287/ijoc.2018.0857, not read.

- [practice, P] **Setup** [S7 pp. 2–4]:
  - Hardware and reference: Gurobi 6.5 on a 4-core i7-3770K, 3,600 s limit.
  - Test set: 3,182 public and commercial models, namely the subset of Gurobi's MIP library that some Gurobi release could solve within 10,000 s.
  - Each reduction class is disabled by editing the source, in the master solve only. Sub-MIP presolve is kept on so that heuristic behaviour is not changed indirectly.
  - Models on which the two versions disagree about the optimum (floating-point trouble) are excluded.
- [practice, P] **Analysis** [S7 pp. 2–4]:
  - Results are given by solve-time bracket, with the ≥10 s bracket as the main one.
  - Counts of models at least 10% faster or slower.
  - Shifted geometric means with a shift of 1 s and 1 node.
  - An affected-model subset, detected by a change in simplex iteration count.
- [practice, P] **Negative and small results reported** [S7 pp. 13, 16–17, 65]:
  - simple probing on single equations finds reductions on about 20% of models but does not help, which the authors call disappointing;
  - the Euclidean algorithm for fractional coefficients was rejected for numerical reasons and because benchmarks showed it hurt; two simple multiplier heuristics (divide by the smallest coefficient, multiply by 600) are used instead;
  - the SOS reductions help the 48 affected models by 25%, but the authors say that sample is too small for conclusions.
  - Whole presolve: about nine times slower without it in the ≥10 s bracket. 504 models solve only with presolve and 16 only without it, a net 488 more time-outs [S7 pp. 3–4].
- [inferred] The bracket and affected-model conventions are credited in the text to Achterberg and Wunderling (2013) [S7 p. 3], so they are more likely Achterberg's than Rothberg's. The threshold-and-ratio style itself appears in Rothberg's own work in 1997, 2000 and 2013 (E8, E9, E14).

### E16 · 2018 · Gurobi's retracted benchmark claim (company action while he was CEO; his personal role not documented)

- [observed, S] Mittelmann [S35 slides 27–30]:
  - Gurobi had long made bar charts from his benchmark tables.
  - At INFORMS 2018 Gurobi claimed large speedups over CPLEX and Xpress on 99 MIPLIB 2017 instances.
  - Gurobi apologized in Mittelmann's session; IBM and FICO then asked to be removed from his benchmarks, and he dropped Gurobi's numbers too.
- [practice, P (company), via S] Gurobi's announcement of 7 November 2018, reproduced on Mittelmann's slide 30 [S35]:
  - the claims are retracted in full;
  - the 99 models were a subset Gurobi had selected itself but presented as if official;
  - the experiment was attributed to Mittelmann, who had only produced log files.
- [inferred] Rothberg was CEO in 2018 (the 2019 video title names him Gurobi's CEO [S28]). None of the sources read says who decided on the claim or on the retraction.

### E17 · about 2019 · The NoRel heuristic

- [observed, S] Achterberg: NoRel finds solutions when even the root LP is too expensive. It builds a rough solution, solves small sub-MIPs and combines them. It was Rothberg's idea and he implemented the first version; the team then extended and parallelized it [S33 59:28–59:42].
- The release that introduced it was not verified in this run.
- [inferred] As CEO he was still writing heuristic code in the 2019 period, in the same family as RINS and polishing: sub-MIPs built from partial solutions.

### E18 · 2019–2022 · Power-grid feasibility testing (patent with PNNL and MISO staff)

- [practice, P] US 11,418,030, "Fast simultaneous feasibility testing and applications for electrical power grids". Inventors Holzer, Chen, Pan and Rothberg. Priority 3 May 2019, granted 16 August 2022, assignee Battelle Memorial Institute; OSTI lists PNNL and DOE [S11].
- [practice, P] Content:
  - precomputed sensitivity and contingency matrices reused across calls;
  - the problem stated over transactional nodes instead of buses;
  - branches screened out before individual checks;
  - the test coupled to an SCUC solver, or offered as a service [S11, OSTI abstract].
  - The description reports a comparison with a conventional SFT solver taking about 600 s on representative problems (WebFetch extraction; full text not read).
- [inferred] Customer-side engineering (a grid operator's SCUC pipeline) rather than a solver change. His share of the invention is not stated.

### E19 · 2020 · Determinism as a product rule, with its cost measured [S27]

All items are [stated, P]; automatic captions.

- **Policy** [3:26–4:52]: Gurobi has had enough experience with non-deterministic algorithms to conclude they cause more trouble than they are worth. Nearly all its algorithms are deterministic. A few concurrent algorithms keep a mild non-determinism (a handful of possible outcomes), and highly non-deterministic algorithms are left out of the product.
- **How determinism is achieved** [5:10–6:57]: wall-clock order is not repeatable, and CPU counters are neither repeatable nor accessible without privileges. So every algorithm is instrumented to report an estimate of the work it did, and the question of which thread finished first is settled by work, not time.
- **Cost measured** [18:10–20:28]: about 1,300 LP models, a 16-core AMD EPYC, models over 1 s, geometric means of runtime ratios against the concurrent default. Determinism costs about 13% on 4 cores and 20% on 16. Barrier is only about twice as fast as dual simplex on 16 cores.
- **Root parallelism** [31:19–33:04]: the root does 10–20 node-presolve passes and a lot more. Doing less at the root does not pay, because branching is weak. So helper threads solve variant roots (other seeds or parameters), exploiting performance variability.
- **Tuning** [44:50–45:37]: distributed parameter tuning (a day becomes an hour on 24 machines). Gurobi's support team does a fair amount of customer parameter tuning, nearly all with this tool.

### E20 · 2024 · Gurobi leaves Mittelmann's benchmarks (company action; his role not documented)

- [observed, S] Mittelmann's page: Gurobi withdrew in August 2024 and its results were removed [S36].
- [practice, P (company), via S] Gurobi's blog post, signed "Gurobi Team", gives two reasons [S37]:
  - many of the test sets are too small for current benchmarking practice;
  - checking solutions and detecting solver over-tuning (including ML-based tuning) needs more resources than the benchmark administrators have.
- Rothberg was Chairman and Chief Scientist by then (2025 video description [S29]). Nothing read ties the decision to him.

### E21 · 2025 · Judging GPU first-order LP methods [S29]

[stated, P]. The automatic captions are garbled (machine-translated in places), so everything here is paraphrase with low confidence.

- **Tolerances made equal before comparing** [1:52–2:08, 30:26–36:45]:
  - PDHG's usual default (a 10⁻⁴ relative tolerance) is set against the 10⁻⁶ absolute tolerance used for barrier and simplex.
  - He shows a model where a 10⁻⁴ relative solution violates an original constraint by an amount of order 10 after unscaling (about 0.2 at 10⁻⁶).
  - Which tolerance is acceptable is for the user to decide [37:17–37:26].
- **Selection bias** [10:03–12:00]: a scatter over a 2,576-model LP test set, with the caveat that the set holds only models Gurobi can already solve, so models that might gain most are missing.
- **Hardware first** [17:55–19:49, 25:03]: standard memory-bandwidth and compute benchmarks, plus one test model, set expectations for each processor. A GPU advantage of about 1.5 times (geometric) on five models.
- **Crossover** [47:42–47:58]: on one model it fails to finish from a 10⁻⁴ PDHG solution but finishes from 10⁻⁵ and 10⁻⁶.
- **Invitation** [58:18]: users with giant LPs are asked to send them in.

### E22 · 2019 · How he describes the release process (fireside chat, automatic captions, no speaker labels) [S28]

(Placed last because it is a description, not a dated decision.)

[stated, P; speaker inferred from context, since the captions have no labels.]

- **Measurement claims** [23:51–24:49]: by Gurobi's testing methodology, the then-current release was about 53 times faster than Gurobi 1.0. Software alone, from CPLEX 1.0 to Gurobi 8.1, was a factor of about a million, as averages over a large test set rather than a single model.
- **Release contents** [27:06–27:50]: a typical release holds 20–30 ideas, each worth 1–2%. As the solver speeds up, old bottlenecks fade and new ones appear, and much of the work is meeting and fixing them.
- **Parallelism and nodes** [49:43–49:58]: every release works to solve fewer nodes, which reduces exploitable parallelism. The default parallel gain is a little over twice, on average over a broad set.

## 2. Practices, grouped by layer

Each practice lists the events where it shows. Cross-era recurrence is the point of this section.

### Layer 4 · Experiment design and execution

- **P1. The baseline is the strongest honest comparator, chosen for the question asked.**
  - Speedup baselines are made fast first (E1, E2).
  - Comparisons are against the widely used best codes, and results are renormalized to the best of them once known (E8: MMD, AMD, METIS, then AMD).
  - New defaults are tested against the previous version with its best known tuning, not only its defaults (E9).
  - The strongest published rival heuristic is included (E10: local branching).
  - When the question is about the parallel algorithm itself, the baseline is that code on one processor, and the choice is said openly (E4).
  - [practice, P across 1989–2010; stated 2013–2020]
- **P2. Test sets: real users' problems plus public collections, filtered by runtime, fixed before the runs.**
  - Customer and partner matrices: Delta's fleet LP and NASA's rotor model (E4); SGI customer matrices and LPs (E8); the CPLEX library (E9); customer and public models (E14, E15, E19, E21).
  - Runtime filters: under 100 s dropped (E9); under 0.01 s and over two hours dropped, then the threshold varied to show how the answer changes (E14); only models some release can solve (E15).
  - Pre-selection stated outright (E8).
  - The limits of the set are named: matrix sizes unrepresentative of large machines (E3); only models already solvable (E21); too small to conclude (E15, SOS).
  - [practice and stated, P]
- **P3. Diagnose by accounting: predict from measured parts, compare, chase the gap.**
  - Lock time predicted one speedup, the measurement fell short, idle time and grain size explained it (E1).
  - A load-balance bound, then row, column and diagonal decomposition, then instrumentation and critical-path analysis (E4).
  - Barrier per-stage runtime fractions, and the root-time share used as an Amdahl bound (E14).
  - Nodes are not solved faster but problems are, so fewer nodes are being solved (E14).
  - [practice, P 1989, 1994; stated, P 2013]
- **P4. Ablation in both directions, and per-ingredient reporting.**
  - Each feature off from defaults; all cuts off, then each back on (E9).
  - Per-step improvements by problem class, including a step that hurts a second metric (E8).
  - Each presolve class disabled while sub-MIP behaviour is held fixed to avoid confounding (E15).
  - [practice, P; E9 and E15 co-authored]
- **P5. Try the obvious alternatives and report why they were dropped** (E2 domains and reordering; E4 four alternatives; E14 concurrent-MIP strategies against seeds; E15 Euclidean gcd, simple probing). [practice, P]
- **P6. Treat run-to-run variability as both measurement noise and a resource.**
  - A seed changed one model's runtime by a factor of 22 (E14).
  - Seed-diversified concurrent and distributed MIP (E14).
  - Variant roots on helper threads (E19).
  - Determinism enforced by work counters so that runs repeat (E19).
  - [stated, P]
- **P7. Measure the machine as part of judging the algorithm.**
  - The SGI bus (E2); iPSC/860 against Paragon bandwidth (E3); barrier speedup ceilings (E14); memory-bandwidth benchmarks before judging GPU LP (E21).
  - [practice and stated, P]

### Layer 5 · Judging results

- **P8. Geometric means of ratios, win and loss counts, and a split by difficulty instead of one headline number.**
  - Easy, solved-only-by-new, unsolved (gap ratio) and both-solved groups (E9).
  - Dual simplex wins on more models while barrier is faster on average (E14).
  - Counts of models at least 10% faster or slower (E15).
  - Geometric means since at least 1997 (E8, E9, E14, E15, E19).
  - [practice, P]
- **P9. Report the price next to the gain.**
  - Ordering time 3.8–6.0 times AMD's (E8, S5) and about 2.7 times MMD's (S16); minimum local fill's runtime (E8); 67% on the worst matrix (E7, S17); the cost of determinism (E19); new strategies that stopped paying (E4, E14).
  - [practice, P]
- **P10. Test received numbers and beliefs** (minimum degree against minimum local fill, E8; Held–Karp-based C_OPT against cited constants, E6; tolerance claims for PDHG, E21). [practice and stated, P; E6 co-authored]

### Layers 2–3 · Where problems and ideas came from

- **Machine trends**: memory hierarchies (E2), distributed memory (E3–E4), multicore as the founding design premise at Gurobi (E13), GPUs evaluated sceptically (E21). [practice and stated, P]
- **Paying users' bottlenecks**:
  - airline fleet LPs were the target of the parallel barrier work (E4, E7);
  - a customer who needed any good feasible solution is the first worked example in the 2000 paper (E9);
  - NoRel was built for models whose root LP is too expensive (E17);
  - grid-operator SCUC (E18).
  - [practice P; observed S]
- **Local search moved inside MIP as sub-MIPs**, kept domain-independent: RINS and guided dives (E10), polishing's mutation and combination over a solution pool (E11), NoRel (E17). [practice P; observed S]

### Layer 6 · Expression

- Few papers after 2007. DBLP has nothing between 2007 and the 2020 presolve paper [S25].
- From 2006 his outputs are patents (E11, E18), product features (E10, E11, E17) and technical talks that carry internal test-set numbers (E14, E19, E21, E22).
- Co-authored computational reports present version-over-version tables (E9; Bixby–Rothberg 2007 and the 2004 progress report, not read).
- [practice, P]

### Layer 7 · Organization

- Division of labour at CPLEX: Gu on cuts and most of presolve, Rothberg on node presolve, probing and bound strengthening, with the first heuristics in the same passage (E9).
- He kept feeding ideas through CPLEX off-site meetings while off the team (E12).
- He worked with an ILOG-employed PhD student, Danna, on RINS (E10).
- At Gurobi, the founders coded and Bixby tested (E13); the team extended his first NoRel implementation (E17); support staff tune customer models with distributed tuning (E19).
- [observed, S; practice, P]

## 3. Failures, abandoned directions, retractions

1. **1989.** Parallel ATMS: modest speedups, finer grains blew up the work, and he concluded new insight was needed. No further AI work followed (E1). [practice, P; that he dropped it is inferred]
2. **1992.** His own panel methods judged unfit for large parallel machines by his own framework; replaced by 2-D blocks (E3). [practice, P]
3. **1994.** Four load-balance alternatives dropped, including one that balanced better but ran no faster, and an intuition about block size that proved wrong (E4). [practice, P]
4. **1993–94.** The Intel parallel MIP code left no public trace (E5). [observed, S; gap]
5. **About 2006–08.** Moved off CPLEX to ILOG's semiconductor product before leaving ILOG (E12). [observed, S]
6. **2013.** Diversified concurrent-MIP strategies lost to plain seed changes (E14). [stated, P]
7. **2016.** Presolve reductions that did not pay or could not be evaluated (E15). [practice, P, co-authored]
8. **2018.** Gurobi retracted a benchmark claim built on a self-selected MIPLIB subset (E16). This is the clearest retraction on record in his orbit; his personal role is not documented. [practice of the company; observed, S]
9. **2020.** Highly non-deterministic algorithms excluded from the product as more trouble than they are worth (E19). [stated, P]

## 4. Era and resource context

| Period | Position | Machines in the experiments | Team and partners | Test material |
|---|---|---|---|---|
| 1989–1992 | Stanford PhD student (DARPA, ONR fellowship) | Encore Multimax (16 × 0.75 MIPS), DECstation 3100, SGI 4D/380 (8 × `R3000`) | Advisor Gupta; ORNL (Ng, Peyton) | AI traces from de Kleer and Forbus; Harwell–Boeing BCSSTK matrices |
| 1993–1994 | Intel Supercomputer Systems Division, Beaverton (OSTI affiliations) | iPSC/860, Paragon up to 196 nodes | Schreiber (NASA Ames RIACS); Gupta, Singh | Dense, grids, Harwell–Boeing; NASA rotor model; Delta fleet LP |
| 1995–1997 | Silicon Graphics, Mountain View (OSTI affiliations 1995–98) | SGI multiprocessors (8 processors in Bixby's account); workstations with 16–32 MB for out-of-core work | CPLEX (Lustig, Bixby); Sandia (Hendrickson); Yale (Eisenstat); AT&T (Johnson) | SGI customer matrices; NETLIB LPs; random and TSPLIB TSP instances |
| 1997–2005 | CPLEX team, then senior director of CPLEX R&D (his profile) | 500 MHz DEC Alpha 21264 (2000 paper) | About 15 developers by 2008 (Trick's estimate); Gu, Wunderling, Fenelon; PhD student Danna | CPLEX model library (proprietary); MIPLIB 3.0 |
| about 2006–2008 | ILOG FPO, a semiconductor product (Lustig, Achterberg) | not documented | not documented | not documented |
| 2008– | Gurobi co-founder; COO about 2013 (profile), CEO in 2019–2020 (video descriptions), Chairman and Chief Scientist by 2025 | Quad-core i7-3770K (2013, 2016); 16-core AMD EPYC (2020); GPU and Grace CPU systems (2025) | Gu, Bixby, Achterberg and a development team; PNNL and MISO staff (patent) | Internal LP sets (1,242, about 1,300, 2,576 models) and MIP library (3,182 solvable models in 2016); MIPLIB 2010 |

Seniority: from 1997 his experiments ran on a company's proprietary model library and fleet of machines. A researcher without such a library can copy the rules (P1–P10) but not the test material.

## 5. Contradictions (kept, not reconciled)

1. **Speedup baseline.** In 1989 and 1992 the baseline was the fast sequential code, and he insisted on it (E1, E2). In 1994 it was the parallel code on one processor, with the reason given (E4). In 2013 dual simplex was an arbitrary baseline, and in 2020 the concurrent default (E14, E19).
2. **Length of his CPLEX leadership.**
   - His profile: joined 1997, led R&D 1998–2005 [S30].
   - The 2019 video description: led the CPLEX team for ten years [S28].
   - Lustig (2008): off CPLEX for two years [S34].
   - Achterberg: not on CPLEX when he arrived [S33].
3. **Founding story.**
   - His profile: three founders founded Gurobi in 2008 [S30].
   - Bixby: Gu and Rothberg planned it first and he asked to join [S31, S32].
   - Mittelmann: first results in late 2008 after 18 months, nine of them coding by Gu and Rothberg [S35]. Eighteen months does not fit a 2008 start unless the planning began earlier; unresolved.
4. **Never behind the state of the art?**
   - 2013: none of Gurobi's 2009–2013 versions was behind the state of the art [S26 46:30–46:39].
   - Mittelmann's 11 November 2011 MIPLIB 2010 table, as reproduced on his slide [S35 slide 16]: Gurobi's scaled shifted geometric mean was 1.06 and 1.07 against CPLEX's 1.00 at 4 and 12 threads, though ahead (1.00 against 1.25) at one thread. By 9 August 2012 Gurobi led at all three thread counts [S35 slide 18]. The test sets and metrics differ from Gurobi's internal ones; the solver versions were not read from the slides.
5. **Variability: exploited or suppressed?** In 2013, seed-diversified concurrent and distributed MIP were the best strategies (E14). In 2020, non-deterministic algorithms cause more trouble than they are worth and are excluded unless only mildly non-deterministic (E19). Deterministic work counters reconcile the two in the code, but the stated attitudes pull apart.
6. **Defaults against tuning.** The 2000 paper argues for good defaults and automatic switch-off, yet says some models will always need tuning or reformulation (E9). In 2020 Gurobi's support team does a fair amount of customer tuning (E19). The prior's "robust defaults over per-model tuning" holds for the product's defaults but not for the company's practice.
7. **RINS against local branching.** RINS was published as beating local branching (E10), yet CPLEX added local branching in 9.1 while Rothberg led R&D [S38]. The rationale is unknown.

## 6. Gaps (what could not be found or read)

1. Thesis full text (DTIC and Stanford refuse automated access). The 1990–1993 ACM and World Scientific papers were not readable either: TOMS 17(3):313–334, 1991, DOI 10.1145/114697.116809; SC'90, DOI 10.1109/SUPERC.1990.130025; Int. J. High Speed Comput. 5(4):537–593, 1993, DOI 10.1142/S0129053393000232. Their experimental details (cache simulation, machines) rest on the thesis abstract and the 1992 ORNL paper.
2. The Intel parallel MIP code (Bixby's account): no paper, report or second account.
3. "Gigaflops in linear programming" (1996) not read. The parallel barrier story rests on Bixby's two accounts and the 1994 fleet matrix.
4. Full texts of RINS (2005), polishing (2007), Bixby–Rothberg (2007) and the 2004 progress report: test sets, CPLEX versions, time limits and machines unknown.
5. Whether and when solution polishing shipped in CPLEX, and whether it was on by default: the IBM documentation page needs JavaScript; not verified. That it shipped is settled in 05 §1.2 (later papers use it as a CPLEX switch); the first release stays open. Polishing was off by default: IBM's CPLEX 22.1.1 parameter reference still lists the deprecated polishing time with "default: 0.0 (zero) seconds" ([IBM](https://www.ibm.com/docs/en/icos/22.1.1?topic=parameters-time-spent-polishing-solution-deprecated), read 2026-12-22).
6. The patent-cited talk "It's a Beautiful Day in the Neighborhood — Local Search in Mixed Integer Programming": date and venue not found. It may be the 2005 MIP workshop RINS talk Achterberg recalls [inferred, unverified].
7. A lead from the MILP Team's Fischetti notes: Fischetti's January 2004 feasibility-pump slides reportedly credit Rothberg with better CPLEX results by turning preprocessing off. The slide host could not be reached in this run; unverified.
8. Gurobi internals: no public code, change logs or per-author release notes. Who wrote Gurobi's barrier and its in-house Cholesky (2013 talk) is not stated. The NoRel release version is not verified. No statement of the internal acceptance rule for a change (seeds per test, thresholds) beyond the talks.
9. His personal role in the 2018 retraction and the 2024 withdrawal.
10. No OpenReview threads, rebuttals, errata or retracted papers of his were found (DBLP and Crossref lookups; not exhaustive).
11. The 2025 webinar's captions are garbled; its numbers are paraphrased with low confidence.

## 7. Differences from the prior

| Prior item | Verdict | What changed, with source |
|---|---|---|
| Method 1: fit the algorithm to the machine | **deepened** | Dated cases with machines and numbers: Encore Multimax 1989 (E1); SGI 4D/380 bus 1992 (E2); Paragon against iPSC/860 bandwidth 1996 (E3); 196-node Paragon load-balance diagnosis 1994 (E4); barrier stage breakdown on 12 cores 2013 (E14); work-unit determinism 2020 (E19); memory-bandwidth benchmarks for GPU LP 2025 (E21). New: he dropped his own panel method when his own model showed its ceiling [S3]. |
| Method 2: orderings judged empirically over many matrices | **deepened** | BEND 1997 fixed the test suite before the runs, compared with MMD, AMD and METIS, then normalized to AMD, and reported each ingredient and the runtime cost [S5]. The minimum-local-fill result that goes against popular belief [S14]. |
| Method 3: the MIP solver as its own subroutine (RINS, guided dives, polishing) | **deepened, plus new** | RINS baselines and metrics [S8]; RINS in CPLEX 9.0 [S38, S39]; polishing timeline (submitted Aug 2005, patent filed Mar 2006, granted 2014) and mechanism [S9, S10]. New: CPLEX's node presolve, probing and bound strengthening were his, and probably the first node heuristics (Bixby's passage does not name who added them); node presolve came with a switch-off default, the heuristics with a root race [S6, S31]; NoRel at Gurobi was his idea and first implementation [S33]. |
| Method 4: benchmark-driven engineering on customer libraries, one component switched off at a time, robust defaults over tuning | **deepened; partly overturned** | Dated test-set rules (E9 2000, E14 2013, E15 2016, E21 2025). Ablation ran in both directions (E9). 20–30 ideas of 1–2% per release (E22). Overturned in part: the 2000 internal set was built as models that are difficult but solvable when tuning is allowed, not as models the solver handles badly. Tuning stayed part of practice: tuned 6.0 was a baseline in 2000, and the support team tunes customers' models in 2020. New: the 2018 retraction and 2024 withdrawal happened at company level during his tenure, with his role undocumented (E16, E20). |
| Method 5: few papers, co-written progress reports, many practitioner talks | **deepened** | Publications stop between 2007 and 2020 [S25]. Patents (2006, 2019) and technical talks with internal test-set data carry the later evidence (E11, E14, E18, E19, E21). |
| Fact 1: co-founded Gurobi after years on the CPLEX team | **deepened, with a qualification** | He had been off CPLEX for about two years, on ILOG's semiconductor product [S34, S33]. Gu and he planned the company first and Bixby joined [S31, S32]. |
| Fact 2: sparse factorization with Gupta, Hendrickson, Eisenstat before MIP | **deepened, plus new** | Also Schreiber, Ng and Peyton, Singh, and Johnson, Bentley and McGeoch (TSP experiments) [S2, S4, S17, S19–S21]. New: the first paper was a parallel AI system (ATMS, 1989) that he did not pursue [S1]. |
| Fact 3: RINS with Danna and Le Pape; polishing became a CPLEX feature | **RINS part deepened; polishing-in-CPLEX unverified here, confirmed in 05 §1.2** | RINS was in CPLEX 9.0 [S38, S39]. Polishing was patented by ILOG/IBM [S10]; first release not verified (Gaps 5). |
| Unsure 1: which components were his (barrier at CPLEX and Gurobi? confusion with Lustig) | **deepened** | First parallel barrier in CPLEX via the SGI partnership [S31 p. 3; S32]. CPLEX MIP: node presolve, probing, bound strengthening, and probably the first heuristics [S31 p. 4]. Gurobi's Cholesky is in-house per the 2013 talk [S26 57:16], author unspecified. |
| Unsure 2: path from Stanford to CPLEX; current title | **resolved** | Intel Supercomputer Systems Division (1993–94) and Silicon Graphics (on records from February 1995 to a 1998 journal paper; he joined CPLEX in 1997 per his profile), per OSTI affiliations [S12, S16, S18, S19, S20; S30]. In 2025 he is Chief Scientist and Chairman of the Board [S29]. |
| Unsure 3: are the brackets, seeds and per-reduction ablations his or Achterberg's? | **partly answered** | The bracket and affected-model conventions are credited to Achterberg and Wunderling in the presolve paper [S7 p. 3]. Rothberg's own record shows runtime-threshold filtering, geometric means and two-way ablation from 1997–2000, and seed-variability analysis in 2013 (E8, E9, E14). |
| Common picture: the public face of commercial MIP performance | **deepened** | Talks with internal numbers (E14, E19, E21, E22). The 2018 retraction shows the risk that comes with that role (E16). |

## 8. Sources

Read level in brackets. P = primary, S = secondary.

- S1. E. Rothberg, A. Gupta, "Experiences Implementing a Parallel ATMS on a Shared-Memory Multiprocessor", IJCAI 1989, pp. 199–205, http://ijcai.org/Proceedings/89-1/Papers/032.pdf [full] (P)
- S2. E. Rothberg, A. Gupta, E. Ng, B. Peyton, "Parallel sparse Cholesky factorization algorithms for shared-memory multiprocessor systems", 7th IMACS Int. Conf. on Computer Methods for PDEs, New Brunswick, June 1992; ORNL CONF-9206185-2, OSTI 10159845, https://www.osti.gov/servlets/purl/10159845 [full] (P)
- S3. E. Rothberg, "Exploiting the memory hierarchy in sequential and parallel sparse Cholesky factorization", PhD thesis, Stanford University, November 1992, STAN-CS-92-1459, DTIC AD-A262849, OSTI 6363278 [abstract] (P)
- S4. E. Rothberg, R. Schreiber, "Improved load distribution in parallel sparse Cholesky factorization", RIACS-TR-94-13 / NASA-CR-196380, August 1994, NTRS 19940033143; published in Supercomputing '94, pp. 783–792, DOI 10.1109/SUPERC.1994.344344 [report full; published version not read] (P)
- S5. B. Hendrickson, E. Rothberg, "Effective sparse matrix ordering: Just around the BEND", 8th SIAM Conf. on Parallel Processing for Scientific Computing, Minneapolis, March 1997; SAND-97-0176C, OSTI 448063, https://www.osti.gov/servlets/purl/448063 [scanned; PDF pp. 8–9 read as images] (P)
- S6. R. E. Bixby, M. Fenelon, Z. Gu, E. Rothberg, R. Wunderling, "MIP: Theory and Practice — Closing the Gap", in System Modelling and Optimization (19th IFIP TC7 conference), Kluwer 2000, pp. 19–50, DOI 10.1007/978-0-387-35514-6_2; ILOG preprint read at https://miplib2010.zib.de/miplib2003/paper/bixbyfenelongurothbergwunderling2000.pdf [§§1, 3, 4] (P, co-authored)
- S7. T. Achterberg, R. E. Bixby, Z. Gu, E. Rothberg, D. Weninger, "Presolve Reductions in Mixed Integer Programming", ZIB-Report 16-44 (cover September 2016, title page 9 December 2016), https://opus4.kobv.de/opus4-zib/files/6037/Presolve.pdf; INFORMS J. Comput. 32(2):473–506, 2020, DOI 10.1287/ijoc.2018.0857 [report §1.1, parts of §3, §9; journal not read] (P, co-authored)
- S8. E. Danna, E. Rothberg, C. Le Pape, "Exploring relaxation induced neighborhoods to improve MIP solutions", Math. Program. 102(1):71–90, 2005 (online 21 May 2004), DOI 10.1007/s10107-004-0518-7 [abstract, affiliations] (P, co-authored)
- S9. E. Rothberg, "An Evolutionary Algorithm for Polishing Mixed Integer Programming Solutions", INFORMS J. Comput. 19(4):534–541, 2007, DOI 10.1287/ijoc.1060.0189 [abstract] (P)
- S10. E. E. Rothberg, "Method and system for optimizing mixed integer programming solutions", US 8,924,341 B2 (application 11/378,575 filed 17 March 2006; US 2009/0228417 A1; granted 30 December 2014), https://patents.google.com/patent/US8924341 [abstract, parts of description, citations] (P)
- S11. J. T. Holzer, Y. Chen, F. Pan, E. Rothberg, "Fast simultaneous feasibility testing and applications for electrical power grids", US 11,418,030 (priority 3 May 2019, granted 16 August 2022), https://patents.google.com/patent/US11418030B2/en; OSTI 1925007 [OSTI abstract, partial description] (P, co-invented)
- S12. E. Rothberg, A. Gupta, "An Efficient Block-Oriented Approach to Parallel Sparse Cholesky Factorization", SIAM J. Sci. Comput. 15(6):1413–1439, 1994, DOI 10.1137/0915085; conference version Supercomputing '93, pp. 503–512, DOI 10.1145/169627.169791, OSTI 46246 [abstracts] (P)
- S13. E. Rothberg, "Performance of Panel and Block Approaches to Sparse Cholesky Factorization on the iPSC/860 and Paragon Multicomputers", SIAM J. Sci. Comput. 17(3):699–713, 1996, DOI 10.1137/S106482759426715X [abstract] (P)
- S14. E. Rothberg, S. C. Eisenstat, "Node Selection Strategies for Bottom-Up Sparse Matrix Ordering", SIAM J. Matrix Anal. Appl. 19(3):682–695, 1998, DOI 10.1137/S0895479896302692 [abstract] (P)
- S15. E. Rothberg, B. Hendrickson, "Sparse Matrix Ordering Methods for Interior Point Linear Programming", INFORMS J. Comput. 10(1):107–113, 1998, DOI 10.1287/ijoc.10.1.107 [abstract] (P)
- S16. B. Hendrickson, E. Rothberg, "Improving the Run Time and Quality of Nested Dissection Ordering", SIAM J. Sci. Comput. 20(2):468–489, 1998, DOI 10.1137/S1064827596300656, OSTI 343676 [abstract] (P)
- S17. E. Rothberg, R. Schreiber, "Efficient Methods for Out-of-Core Sparse Cholesky Factorization", SIAM J. Sci. Comput. 21(1):129–144, 1999, DOI 10.1137/S1064827597322975 [abstract] (P)
- S18. E. Rothberg, R. Schreiber, "Efficient Parallel Sparse Cholesky Factorization", Proc. 7th SIAM Conf. on Parallel Processing for Scientific Computing, February 1995, pp. 407–412, OSTI 125543 [abstract] (P)
- S19. E. Rothberg, J. P. Singh, A. Gupta, "Working Sets, Cache Sizes, and Node Granularity Issues for Large-Scale Multiprocessors", ISCA 1993, pp. 14–25, DOI 10.1145/165123.165126, OSTI 6110564 [abstract] (P)
- S20. D. S. Johnson, L. A. McGeoch, E. E. Rothberg, "Asymptotic Experimental Analysis for the Held-Karp Traveling Salesman Bound", SODA 1996, pp. 341–350, OSTI 416817 [abstract] (P, co-authored)
- S21. D. Johnson, J. Bentley, L. McGeoch, E. Rothberg, "Running time vs. tour quality for the traveling salesman problem", talk abstract, 15th ISMP, Ann Arbor, August 1994, OSTI 36171 [abstract] (P, co-authored)
- S22. I. J. Lustig, E. Rothberg, "Gigaflops in linear programming", Oper. Res. Lett. 18(4):157–165, 1996, DOI 10.1016/0167-6377(96)83270-6 [metadata only, not read] (P)
- S23. R. E. Bixby, E. Rothberg, "Progress in computational mixed integer programming — A look back from the other side of the tipping point", Ann. Oper. Res. 149(1):37–41, 2007, DOI 10.1007/s10479-006-0091-y [metadata and affiliations only, not read] (P)
- S24. R. E. Bixby, M. Fenelon, Z. Gu, E. Rothberg, R. Wunderling, "Mixed-Integer Programming: A Progress Report", The Sharpest Cut, SIAM 2004, pp. 309–325, DOI 10.1137/1.9780898718805.ch18 [metadata only, not read] (P)
- S25. DBLP person records 82/5663 and 15/5276, via the DBLP SPARQL endpoint (scripts/dblp_works.py), 2026-12-04 (S, bibliographic)
- S26. E. Rothberg, "Parallelism in Linear and Mixed Integer Programming", Simons Institute workshop on Parallel and Distributed Algorithms for Inference and Optimization, 24 October 2013, https://www.youtube.com/watch?v=PhEhQhGDCvs (event page per the description: simons.berkeley.edu/talks/ed-rothberg-2013-10-24) [channel-provided English subtitles, read in parts] (P, stated)
- S27. E. Rothberg, Gurobi webinar "How to Exploit Parallelism in Linear Programming and Mixed-Integer Programming", uploaded 21 August 2020, https://www.youtube.com/watch?v=FJz1UxaMWRQ; the description names him as presenter [automatic captions, parts] (P, stated)
- S28. "Fireside Chat with Dr. Ed Rothberg (Gurobi Optimization CEO) and Mike Watson of Opex Analytics", uploaded 16 September 2019, https://www.youtube.com/watch?v=GM-h4RfzLUQ [automatic captions without speaker labels, parts] (P, stated)
- S29. E. Rothberg, Gurobi webinar "New Options for Solving Giant LPs", uploaded 20 March 2025, https://www.youtube.com/watch?v=B9rKByy2ym4 [automatic captions, garbled; paraphrase only] (P, stated)
- S30. E. Rothberg, "Gurobi Optimization", INFORMS O.R. & Analytics Success Stories, industry profile, undated (about 2013: the text counts five years since founding and calls him COO), https://www.informs.org/Impact/O.R.-Analytics-Success-Stories/Industry-Profiles/Gurobi-Optimization [full] (P, stated)
- S31. "Bob Bixby" interview, Optima 101, September 2016, pp. 3–4, https://mathopt.zib.de/Optima-Issues/optima101.pdf [relevant pages] (S, observed by a co-founder)
- S32. "Subject to: Robert Bixby", YouTube channel "Subject to", uploaded 7 December 2023, https://www.youtube.com/watch?v=47BZgFhEFJ8 [automatic captions re-fetched in this run; passages 1:28:07–1:30:15, 1:33:12–1:33:32, 1:56:51, 2:04:31] (S, observed)
- S33. "Subject to: Tobias Achterberg", uploaded 17 August 2023, https://www.youtube.com/watch?v=8bhIW27vCUQ [automatic captions re-fetched in this run; passages 40:04–40:21, 45:03–45:17, 57:48, 59:28–59:42] (S, observed by a colleague)
- S34. M. Trick, "Bixby, Gu, and Rothberg leave ILOG", blog post with I. Lustig's comment, 13 April 2008, https://mat.tepper.cmu.edu/blog/index.php/2008/04/13/bixby-gu-and-rothberg-leave-ilog/ [full] (S)
- S35. H. D. Mittelmann, "Benchmarking Optimization Software — a (Hi)Story", EURO 2019 slides, https://plato.asu.edu/talks/euro2019.pdf [slides 13, 16, 18, 21–30, including the reproduced Gurobi announcement of 7 November 2018] (S)
- S36. H. D. Mittelmann, "Benchmarks for Optimization Software", note "End of a benchmarking era", https://plato.asu.edu/bench.html, read 2026-12-04 (S)
- S37. Gurobi Team, "An Update on Gurobi's Participation in the Mittelmann Benchmarks", Gurobi blog, undated on the page, https://www.gurobi.com/resources/blog/an-update-on-gurobi-s-participation-in-the-mittelmann-benchmarks [full] (S, company statement)
- S38. M. Fischetti, A. Lodi, "Local Branching: Basics and Extensions", Optima 72, January 2006, https://mathopt.zib.de/Optima-Issues/optima72.pdf [relevant passages] (S, observed)
- S39. E. Danna, "Intégration des techniques de recherche locale à la programmation linéaire en nombres entiers", PhD thesis, Université d'Avignon, 2004, NNT 2004AVIG0132, theses.fr record [abstract] (S, observed)
