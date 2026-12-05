# Edward Rothberg: peer critique (research agent 05)

- **Researcher:** Edward (Ed) Rothberg. DBLP 82/5663 (27 records, 1989-2020) and 15/5276 "Edward E. Rothberg" (2 records), as exported by this workflow's DBLP SPARQL query on 2026-12-04
- **Dimension:** 05, peer critique: blind spots, limits of applicability, judgements shown wrong or revised; for each critique, the critic, the source, and whether and how it was answered
- **Research date:** 2026-12-04
- **Sources consulted:** 61 (56 primary, 5 secondary), listed under Sources. Another 13 of Rothberg's own papers are cited by identifier only (bibliographic check, text not read). 44 of the 61 carry a DOI or an arXiv id; the rest carry a RePEc handle, HAL id, report number, YouTube id or URL
- **WebSearch calls used:** 3 of 5. Everything else came from curl on the Semantic Scholar Graph API, OpenAlex, Crossref, the arXiv API, Unpaywall, publisher and author pages, and the Internet Archive
- **Local corpus:** at the start of this run, `references/sources/{papers,talks,essays,software}` held only `.gitkeep`, so there is no user-supplied material. During the run, sibling agents saved automatic-caption transcript excerpts in `talks/`; two of them are used here and marked as such. `private/` was not opened
- **Prior:** `00-prior.md` was read first. See "Differences from the prior" at the end

## How to read this note

**How the critiques were found.** Semantic Scholar citation contexts were pulled for 20 of his works, the 1992 thesis included: about 2,260 citing records, about 1,300 with the citing sentence extracted. These were filtered with contrast and limitation keywords (however, unlike, drawback, outperform, expensive, requires...). Each candidate was then checked in full text wherever an open copy existed (arXiv, author pages, Springer open access, the Berkeley tech-report server, UPCommons). DBLP, ZIB OPUS, HAL and CiteSeerX returned bot challenges, so several critiques rest only on the sentence Semantic Scholar extracted from the critic's paper. Those are marked **ctx**.

**Tags.**
- **[stated]**: Rothberg's own words.
- **[practice]**: what he did, documented in papers, code or records. Company acts during his tenure are marked *company-level* and are not attributed to him personally unless a source does so.
- **[observed]**: what others report or argue.
- **[inferred]**: my inference.

**Source and reading depth.**
- **primary**: the critic's or Rothberg's own document. **secondary**: someone reporting on it.
- **full**: the full text, or the whole relevant section, was read. **abs**: the abstract only. **ctx**: only the citing sentence(s) extracted by Semantic Scholar, with the rest of the paper not read.

**Quotation policy.** Copyright limits apply, so the note uses one verbatim quote (in 1.6). Everything else is a faithful paraphrase, marked "paraphrase" and never placed in quotation marks, with page numbers wherever a full text was read.

**Era and resource map** (the context for every item below):
- **A. 1989-1999, Stanford and then Silicon Graphics** (he was at SGI by 1996-97, per the acknowledgement in Demmel, Gilbert & Li 1997): sparse Cholesky factorization and fill-reducing orderings on workstations, shared-memory multiprocessors and the distributed-memory iPSC/860 and Paragon. Two- and three-author papers; some test matrices were proprietary.
- **B. 1997-2008, ILOG CPLEX** (R&D lead 1998-2005, per the team.json hint): RINS and guided dives (shipped in CPLEX 9), solution polishing (2007), and the progress reports of 2000, 2004 and 2007. All experiments ran inside closed code.
- **C. 2008 on, Gurobi** (COO to 2015, CEO 2015-2022, Chairman and Chief Scientist since 2023, per the hint; listed as CEO and Co-Founder on Gurobi's 2020 webinar page): the presolve study (ZIB report 2016, IJOC 2020) on an internal test set; the public benchmark disputes of 2018 and 2024; GPU and first-order LP work, 2020-2026. In 2026 a single Grace Hopper GH200 system was available for GPU testing.

---

## 1. Limits of applicability, method by method

### 1.1 RINS and guided dives
Paper: Danna, Rothberg & Le Pape, Math. Program. 102(1):71-90, 2005, DOI 10.1007/s10107-004-0518-7. Full text not read (closed access).

Era B. RINS shipped as the `MIPEmphasis = 4` setting of ILOG CPLEX 9. Source: Danna, 4OR 2(4), 2004, DOI 10.1007/s10288-004-0042-x (ctx) [observed, primary, from a co-author].

**C1. Improvement heuristics presuppose an incumbent.** [observed, primary, ctx]
- **Critics, round 1.** Fischetti, Glover & Lodi, "The feasibility pump", Math. Program. 104(1):91-104, 2005, DOI 10.1007/s10107-004-0570-3. Paraphrase: successful local-search methods for general MIP, namely local branching and RINS/guided dives, can be applied only once a first feasible solution is known. The feasibility pump is offered to supply that solution, and its least-infeasible point could seed a RINS-style recovery.
- **Critics, round 2.** Fischetti & Lodi, C&OR 35(5):1436-1445, 2008, DOI 10.1016/j.cor.2006.08.004, and Fischetti, Lodi & Salvagnin, "Just MIP it!", Matheuristics (Annals of Information Systems 10), dated 2009 by OpenAlex, DOI 10.1007/978-1-4419-1306-7_2. Paraphrase: RINS, like the other refining heuristics, needs a starting feasible solution, and that is a problem for some difficult MIPs.
- **The same point once more.** Lodi, Malaguti, Stier-Moses & Bonino, Mgmt Sci 62(4), 2016, DOI 10.1287/mnsc.2015.2174 (ctx): local branching and RINS improve a given feasible solution, whereas their own method starts from a fractional one (paraphrase).
- **Scope of the critique.** It targets the whole class of improvement heuristics, the critics' own local branching included. It is not aimed at RINS alone.
- **Answered?** No reply by Rothberg was found. The field's practical answer was a portfolio [observed, ctx]. In a preliminary study, Fischetti, Lodi & Salvagnin did better overall by pursuing feasibility with an artificial objective alone and then improving the solution with standard local branching or RINS (paraphrase).

**C2. RINS is coupled to the solver's internal incumbent, and a rival premise.** [observed, primary, abs+ctx]
- **Critic.** Fischetti & Monaci, "Proximity search for 0-1 mixed-integer convex programming", J. Heuristics 20(6):709-731, 2014, DOI 10.1007/s10732-014-9266-x.
- **The coupling.** In their proximity-search implementations the MIP solver could not update its internal incumbent, so RINS never fired. They considered an ad hoc RINS fed from an external, infeasible reference solution instead of the internal incumbent, and rejected it, because its implementation details would contaminate the experiment (ctx, paraphrase).
- **The rival premise.** The abstract states that enumerative MIP methods naturally explore around the relaxation solution, and that better heuristic performance should come from searching around an integer solution (paraphrase). This is a direct challenge to relaxation-induced neighbourhoods.
- **They also credit it.** The same paper calls RINS one of the most effective refinement heuristics, and asks for future hybrids of proximity search, local branching and RINS (ctx).
- **Era.** CPLEX 12.5.1, 2013-14 (ctx).
- **Answered?** Not found.

**C3. The sub-MIP must be small enough to be worth solving.** [observed, primary]
- Berthold & Gleixner, "Undercover", Math. Program. 144:315-346, 2014, DOI 10.1007/s10107-013-0635-2 (ctx). Paraphrase: inside a MIP solver, fixing-based LNS heuristics such as RINS, DINS and RENS usually need a large enough share of variables fixed to give an easy sub-MIP.
- Gomes, Santos & Souza, HM 2013, LNCS 7919, DOI 10.1007/978-3-642-38516-2_1 (abs). They adapt RINS to use pre-processing information and to search for the ideal number of fixings, producing sub-problems of controlled size, on COIN-OR CBC.
- [inferred] The original fixing rule does not control sub-MIP size by itself.
- **Answered?** Not found.

**C4. Root-node cost can consume the time budget.** [observed, primary, full]
- **Critic.** Baena, Castro & González, "Fix-and-relax approaches for controlled tabular adjustment", C&OR 58:41-52, 2015, DOI 10.1016/j.cor.2014.11.018. Read in preprint UPC-DEIO DR 2013-02, revised Oct 2014, p. 20.
- **Finding** (paraphrase). CPLEX ran RINS at node 0 for every positive frequency. Being expensive, RINS used most of the time budget there, so the frequency setting made no difference. Their problem-specific fix-and-relax heuristic still beat CPLEX with RINS at frequency 50. Local branching clearly beat RINS (frequency 0) on only one instance.
- **Era.** A CPLEX 12.x implementation, after Rothberg's CPLEX tenure; the exact version was not checked.
- **Answered?** Not applicable.

**C5. A rival heuristic claimed to beat it, under the RINS authors' own protocol.** [observed, primary, abs+ctx]
- **Critic.** Ghosh, "DINS, a MIP improvement heuristic", IPCO 2007, LNCS 4513, pp. 310-323, DOI 10.1007/978-3-540-72792-7_24.
- **Claim** (abstract, paraphrase). On standard benchmark problems, DINS (distance-induced neighbourhoods) outperformed local branching, RINS and default CPLEX.
- **Protocol copied from Danna et al.** (ctx) [observed]:
  - the "poor" start was CPLEX's first solution, and the "good" start was CPLEX's solution after one CPU hour;
  - instances were grouped by spread;
  - local branching ran with p = 10 and a node limit of 1000;
  - RINS ran as CPLEX 9.13 with `MIPEmphasis = 4`, frequency 100, node limit 1000.
- **Answered?** Not found. See Contradiction 1.

**Fairness caveat on the 2005 comparison** [observed, ctx; inferred implication]. Ghosh describes local branching as re-engineered by Danna et al. Kiziltan, Lodi, Milano & Parisini (J. Heuristics 18(3), 2012, DOI 10.1007/s10732-011-9190-2) note that CPLEX's local branching differs from the original description and cite Danna et al. for the details. So the 2005 comparison set RINS against a version of local branching that the RINS authors had re-engineered themselves.

**Counter-evidence** [observed, ctx]:
- Ghiani, Laporte & Manni (C&OR 2015, DOI 10.1016/j.cor.2014.09.006; secondary) restate Danna et al.'s finding that RINS beat CPLEX and local branching.
- Salvagnin, Roberti & Fischetti (MPC 17(1):111-139, 2025, online 2024, DOI 10.1007/s12532-024-00269-5) argue that solution quality is better obtained from sub-MIP local searches such as RINS or local branching (paraphrase).

### 1.2 Solution polishing
Paper: Rothberg, INFORMS J. Comput. 19(4):534-541, 2007, DOI 10.1287/ijoc.1060.0189. Not read.

- **Little critique exists.** Among 113 citing records with extracted contexts, polishing is mostly used as a CPLEX switch or cited as a general refinement procedure [observed]. Fischetti & Monaci 2014, for example, list it as a general MIP refinement procedure (ctx).
- **The one cost remark.** Verhaeghe, Nijssen, Pesant, Quimper & Schaus, Constraints 25(3-4):226-250, 2020, DOI 10.1007/s10601-020-09312-3 (ctx, paraphrase): polishing is time-consuming, but it helps when the search stagnates. [observed, primary]
- **Independent invention, not critique.** Berthold's diploma thesis ("Primal Heuristics for Mixed Integer Programs", TU Berlin, 09.2006; title and date checked on his ZIB homepage; ctx) describes his Crossover heuristic as close in idea to the recombination step of Rothberg's evolutionary algorithm but different in detail. His 2007 RENS report says the two were developed independently (ctx). [observed, primary]
- **Answered?** Not applicable.

### 1.3 Presolve study
Paper: Achterberg, Bixby, Gu, Rothberg & Weninger; ZIB report 2016; INFORMS J. Comput. 32(2):473-506, 2020, DOI 10.1287/ijoc.2018.0857. Not read (closed; the OPUS copy is behind a bot wall).

Era C. Per the SCIP 10 report, the paper's measurements were made on Gurobi's internal test set.

**C6. The definition of implied integrality changed between versions and is incomplete.** [observed, primary, full]
- **Critic.** van der Hulst & Walter, "Implied Integrality in Mixed-Integer Optimization", IPCO 2025, arXiv 2504.07209v2, p. 1.
- **The two definitions** (paraphrase). In the 2016 report, a continuous variable is implied integer if it is integral in every feasible solution. In the 2020 journal version, a set of continuous variables is implied integer if, whenever an optimum exists, an optimum exists with those variables integral.
- **The gaps** (paraphrase). Neither definition says which integer variables cause the implication, and existing detection works one variable at a time.
- **Their alternative.** Detection via totally unimodular submatrices labels 18.8% of MIPLIB 2017 variables implied integer after presolve, against 3.3% for state-of-the-art techniques (abstract).
- **Answered?** No reply found. [practice, as reported by the critics] The authors themselves had changed the definition between the report and the journal.

**C7. A reported gain did not transfer to another solver.** [observed, primary, full]
- **Critic.** Hojny et al., "The SCIP Optimization Suite 10.0", arXiv 2511.18580v1, 2025, PDF pp. 12-13.
- **Credit given.** The primal and dual implied-integer detection methods had long existed in solvers, but the 2020 paper was the first to describe them in detail. The report recalls Gurobi's reported reduction of 13% in solving time and 18% in nodes, on internal models that take more than 10 s (paraphrase).
- **SCIP's result** (paraphrase). After re-tuning many parameters around SCIP's new TU-based detection, the performance impact was still only roughly neutral, which the SCIP authors set sharply against Gurobi's result. Implied-integer detection is therefore not enabled by default in SCIP 10.0.
- **Caveat.** This is not a replication. The detector, the solver and the test set (MIPLIB 2017 rather than an internal set) all differ.
- **Answered?** Not found.

**C8. Heavy presolve may not pay in a new regime.** [observed, primary, full]
- **Critic.** Cederberg & Boyd, "Presolving for GPU-Accelerated First-Order LP Solvers", arXiv 2604.23951v1, 2026, pp. 4, 10, 12.
- **Finding** (paraphrase). PSLP, a solver-independent LP presolver that implements only fast and medium reductions, captured about 90% of the size reduction achieved by Gurobi's presolver, which they take as described in the 2020 paper. PSLP was over 6 and 11 times faster on two standard LP sets. The authors question whether the slow reductions are worth their time for GPU first-order solvers.
- **Caveats.** LP only, and the comparison measures problem size, not MIP solve time.
- **Answered?** Not found (the preprint is from 2026).
- **Context** [secondary, ctx]. Zhang, Ploskas & Sahinidis (MPC 2026, DOI 10.1007/s12532-026-00316-3) cite experimental reports showing that presolve gives more than tenfold speed-ups in CPLEX and Gurobi (paraphrase). Semantic Scholar links this passage to the 2020 paper; I did not check their reference list.

**C9. Diminishing returns read off the ablations.** [observed, primary, full p. 1]
- Xu, Zhou & Pokutta, "Agentic MIP Research", arXiv 2605.09186v1, 2026. Paraphrase: the 2020 ablations show that, even after extensive mining for structure, a successful new plugin typically improves overall performance by a modest 3-5%.
- This is an outsider's reading. I did not check it against the 2020 tables.
- **Answered?** Not found.

**C10. Closed code and brief descriptions limit reuse.** [observed, primary, ctx]
- Dai & Chen, "Parallelized Conflict Graph Cut Generation", arXiv 2311.03706 (MPC): they re-implemented a standard presolve component as a standalone tool because they have no internal access to any MIP solver (paraphrase).
- Brito & Santos, "Preprocessing and cutting planes with conflict graphs", arXiv 1909.07780: they generalised Gurobi's clique merging from the brief description in the 2020 paper (paraphrase).
- **Answered?** Not found. [inferred] With closed code, the paper's descriptions are all that outsiders can build on.

### 1.4 Parallel sparse Cholesky factorization (era A)

**C11. Asymptotic scalability of the 2-D block fan-out scheme.** [observed, primary, ctx]
- **Critic.** Gupta, Karypis & Kumar, "Highly scalable parallel algorithms for sparse matrix factorization", IEEE TPDS 8(5):502-520, 1997, DOI 10.1109/71.598277.
- **Finding in the TPDS paper** (ctx, paraphrase). For Rothberg & Gupta's scheme, with communication overhead of at least Θ(N√p log p), they derive an isoefficiency lower bound worse than that of their own subtree-to-subcube multifrontal scheme. The exponents are garbled in the extracted text, so check the paper before reusing the formulas.
- **The same group's related texts** (ctx; venues unverified, so not listed as sources): Kumar & Gupta's 1995 "Analysis and design of scalable parallel algorithms for scientific computing", and a later A. Gupta text on scalable sparse solvers. They name Rothberg & Gupta's as the best 2-D scheme implemented to date, and claim a communication reduction of at least a factor Θ(log p) over it.
- **Related claim.** Karypis & Kumar, Frontiers '95, DOI 10.1109/FMPC.1995.380454 (ctx), claim the lowest communication overhead of all known parallel formulations.
- **Rival school.** Minnesota (Kumar, Karypis, A. Gupta) against the Stanford block fan-out approach.
- **Era.** Distributed-memory machines, 1993-1997.
- **Answered?** No reply found. Rothberg & Schreiber's work on load distribution (SC'94, DOI 10.1109/SUPERC.1994.344344, not read) tackled load balance, a different weakness [inferred].

**C12. 2-D blocking costs too much synchronisation on SMPs with modest parallelism.** [observed, primary, full]
- **Critic.** Demmel, Gilbert & Li, UCB//CSD-97-943, Feb 1997, pp. 8-9; journal version SIAM J. Matrix Anal. Appl. 20(4):915-952, 1999, DOI 10.1137/S0895479897317685.
- **Finding** (paraphrase). Blocking the matrix by rows and columns, citing Gupta & Kumar 1995 and Rothberg 1996 (SISC 17(3)), introduces too much synchronisation overhead to pay off on SMPs with modest parallelism, so they schedule panels instead.
- **Similar choice elsewhere.** Heath & Raghavan, SHPCC 1994, DOI 10.1109/SHPCC.1994.296662 (ctx), chose a 1-D column mapping even though they credited 2-D assignments (citing Rothberg 1993 and Schreiber 1992) with better theoretical scalability.
- **Critic and target collaborated.** The same Berkeley report thanks Rothberg, then at Silicon Graphics, both for access to the SGI Power Challenge and for helping improve the algorithm's performance (p. 38) [observed].
- **Answered?** Not found.

**C13. A Rothberg idea failed to transfer to sparse LU.** [observed, primary, full]
- **Source.** Demmel, Eisenstat, Gilbert, Li & Liu, "A supernodal approach to sparse partial pivoting", SIAM J. Matrix Anal. Appl. 20(3):720-755, 1999, DOI 10.1137/S0895479895291765.
- **Finding** (p. 731, paraphrase). A compressed sparse-accumulator scheme suggested by Rothberg paid too much for its double indirection, and was less effective than their own 2-D blocking.
- **Acknowledgement** (p. 753). Rothberg suggested their ops-per-ref statistic and gave them access to an SGI MIPS `R8000`.

**C14. Parallel barrier details were not disclosed.** [observed, primary, ctx; metadata and abstract checked on RePEc]
- **Critic.** E. D. Andersen & K. D. Andersen, "A parallel interior-point algorithm for linear programming on a shared memory machine", CORE Discussion Paper 1998008, UCLouvain, 1998 (RePEc:cor:louvco:1998008). It describes parallelising the XPRESS interior-point code, a competitor's, on an SGI multiprocessor.
- **Target.** Lustig & Rothberg, "Gigaflops in linear programming", Oper. Res. Lett. 18(4):157-165, 1996, DOI 10.1016/0167-6377(96)83270-6 (not read).
- **Finding** (paraphrase). Lustig & Rothberg used an unspecified preprocessing of the elimination tree to find the sparse, cheap parts that do not parallelise well. Andersen & Andersen, by contrast, describe their own parallelisation methods in detail.
- **Answered?** Not found.

**C15. The out-of-core preference for left-looking was challenged.** [observed, primary, ctx]
- **Target.** Rothberg & Schreiber, SISC 21(1):129-144, 1999, DOI 10.1137/S1064827597322975 (not read). As Agullo et al. summarise it, they compared the I/O volume and performance of left-looking, right-looking and multifrontal methods. Agullo et al. attribute a preference for left-looking methods, on the grounds that multifrontal methods carry large frontal matrices, jointly to Rothberg & Schreiber and one other uniprocessor study.
- **Rebuttal.** Agullo, Guermouche & L'Excellent, "Towards a Parallel Out-of-core Multifrontal Solver: Preliminary Study", INRIA research report, 2007, HAL inria-00130278 (ctx). Paraphrase: large frontal matrices can themselves be processed out of core, and they matter less in parallel because they can be distributed across processors.
- **Concurrence.** Rotkin & Toledo, ACM TOMS 30(1):19-46, 2004, DOI 10.1145/974781.974783 (ctx), agree with Rothberg & Schreiber that well-designed out-of-core factorizations spend little time waiting for I/O, and built on that.
- **A credited practice** [observed, ctx]. Agullo's PhD thesis ("On the Out-Of-Core Factorization of Large Sparse Matrices", 2008, DBLP phd/hal/Agullo08 via Semantic Scholar) names Rothberg & Schreiber as the only authors to insert artificial delays whenever a disk read or write came back faster than physical disk access, so that timings stayed realistic and reproducible.
- See Contradiction 4.

### 1.5 Fill-reducing orderings (era A)

**C16. Reproducibility: proprietary matrices and unavailable software.** [observed, primary, ctx]
- **Unavailable software.** A. Gupta, "Fast and effective algorithms for graph partitioning and sparse-matrix ordering", IBM J. Res. Dev. 41(1.2):171-183, 1997, DOI 10.1147/rd.411.0171. The context comes from the 1996 IBM research-report version. Paraphrase: Hendrickson & Rothberg and Ashcraft & Liu reported orderings better than METIS, but their software was not available for a direct comparison with WGPP. Whether the sentence survives in the journal version was not checked.
- **Proprietary matrices.** Ng & Raghavan, "Performance of greedy ordering heuristics for sparse Cholesky factorization", SIAM J. Matrix Anal. Appl. 20(4):902-914, 1999, DOI 10.1137/S0895479897319313. Paraphrase: four matrices used in Rothberg's and Rothberg & Eisenstat's studies were proprietary and unavailable to them.
- **Answered?** Not found.

**C17. Quality of the approximate-fill scores.** [observed, primary, ctx]
- **Ng & Raghavan, the critique.** Rothberg & Eisenstat's AMF, AMMF and AMIND scores use only the edges of the most recently formed clique, whereas their own MMDF uses edges from as many cliques as can easily be identified (paraphrase).
- **Ng & Raghavan, the measurement.** Their own numbers put AMMF slightly ahead. Relative to MMD, AMMF needed 25% fewer factorization operations by geometric mean (22% by median), against 21% for MMDF.
- **Reissig.** Electrical Engineering 89(8):639-652, 2007, DOI 10.1007/s00202-006-0042-2. Reissig records that the last term of the approximate-fill bound is explained differently in two places. Rothberg & Eisenstat explain it as the number of edges removed; another cited source treats it as a correction term that improves the fill approximation. He then proposes tighter bounds.
- **Summary elsewhere** [secondary]. Davis, Rajamanickam & Sid-Lakhdar, Acta Numerica 25:383-566, 2016, DOI 10.1017/S0962492916000076, summarise Reissig's tighter bound and his comparisons with Rothberg & Eisenstat and with Ng & Raghavan.
- **Answered?** Not found.

**Counter-evidence** [observed, ctx]:
- Pellegrini, Roman & Amestoy (Concurrency: Pract. Exp. 12(2-3):69-84, 2000) confirm that hybrid nested-dissection plus minimum-degree orderings beat pure minimum degree, in agreement with others including Hendrickson & Rothberg. They cite that pair's finding that ordering the separators last, with minimum degree, can give significant reductions in nonzeros and operation count (the extracted context is truncated).
- Duff & Uçar (2012, DOI 10.1201/b11644-3; secondary) report that Hendrickson & Rothberg developed their method concurrently with Ashcraft & Liu.
- Gupta's 1996 report names Rothberg & Hendrickson as the exception that ordered interior-point LP matrices rather than finite-element ones.

### 1.6 Factorization-based barrier against GPU first-order LP: a rival school and his answer (era C)

**C18. Rival benchmark claims.** [observed, primary, abs]
- **Lu & Yang** (cuPDLP.jl, arXiv 2311.12180, Nov 2023). Their abstract claims an affirmative answer to whether GPUs are useful for LP, with performance comparable to Gurobi on standard benchmark sets (paraphrase).
- **Lu et al.** (cuPDLP-C, arXiv 2312.14832) extend the comparison.
- **Applegate et al.** (PDLP, arXiv 2501.07018, 2025). On 11 giant LPs, Gurobi's barrier solved 3 and exceeded the 1 TB memory limit on the other 8; simplex solved 3 within six days (paraphrase).
- **Why this targets him** [inferred]. These comparisons hit the memory and fill limits of factorization-based interior-point methods, the method family his 1990s papers optimised. Whether he wrote Gurobi's barrier code is not established.

**Answer at company level** [observed, primary, full].
- **Source.** Gurobi blog by Touretzky, Luce, Torres Sanchez & Tasseff, "Using GPUs to Solve LPs vs. MIPs: What's the Difference?", undated, refers to version 13.0.
- **Counter-points** (paraphrase). Gurobi counts crossover time when it benchmarks LPs on GPUs. Other benchmarks may leave crossover out and use looser PDHG tolerances. Most of today's LPs and MIPs still run better with barrier or simplex.

**His own answer** [stated + practice, primary, full]. Rothberg (sole author), "Hybridizing PDHG and Interior-Point Methods", arXiv 2603.03150v1, 3 March 2026.
- **The method.** Inside Gurobi 13.0, whose PDHG closely follows cuPDLP+ according to the paper, he warm-started the interior-point method from a low-accuracy PDHG solution.
- **The reframing** (p. 1, paraphrase). He argues that the interior-point method's reputation for being hard to warm-start was formed in a different setting: re-optimising a modified problem, rather than starting near an optimum of the same problem.
- **His verdict on PDHG** (p. 12): "despite significant anecdotal wins, PDHG does not show significant advantages" against existing alternatives over a broad test set, even with very loose tolerances.
- **Losses reported against his own method.** On the 43-model public Mittelmann LP set, the cold-started interior-point solver was the overall winner (p. 9). His hybrid solved 35 of 43 (p. 9), although it was the fastest of the PDHG-based ways to raise accuracy. Head to head, the hybrid was more than 10% faster than the cold-started solver in 6 cases, and the cold-started solver was more than 10% faster in 16 (p. 12).
- **Gains reported.** On a 2,298-model mix of public and customer LPs, the warm-started interior-point solve converged in about 83-87% of the cases where it was invoked. On models both variants solved, it cut iterations to about 0.55 or 0.35 of a cold start, depending on the PDHG tolerance (pp. 6, 11).
- **Failed variants recorded.** Recomputing and perturbing slacks gave smaller residuals but worse convergence (p. 5). The reverse hybrid, an interior-point start for PDHG, showed no consistent advantage, and he calls the hope for one perhaps wishful (p. 12).
- **Open questions he concedes.** The breadth of applicability is hard to evaluate (p. 13). GPU interior-point advantages look modest now, but GPUs are a fast-moving target (p. 12).
- **Engagement with the rival school.** He thanks Haihao Lu, the lead author of the rival cuPDLP work, for comments (p. 13).
- **Resources.** A single GH200 system, which he calls a limiting resource, plus a CPU cluster for the broad set (p. 6).

**His spoken answer, a year earlier** [stated, primary via automatic captions].
- **Source.** The webinar "New Options for Solving Giant LPs", YouTube B9rKByy2ym4 on the Gurobi channel (title and channel checked with YouTube oEmbed). Gurobi's event page dates it 2 Dec 2024; the saved transcript header gives a YouTube upload date of 2025-03-20; I did not reconcile the two dates.
- **How I read it.** A sibling agent in this run saved an automatic-caption excerpt at `sources/talks/giant-lps-2025-webinar.excerpt.transcript.txt`. The captions are not speaker-checked, so everything below is paraphrase.
- **Hardware fairness** (about 12:38-14:02). He took issue with a recent paper and a recent blog post that ran PDHG on the newest Nvidia Hopper GPU but compared it with CPUs several years old: a 2020 desktop processor (AMD Ryzen 9 5900X) and a 2021 16-core server processor (AMD EPYC 7313P). His argument: if the GPU method gets the best hardware, the alternatives should too.
- **A bias in his own data** (about 11:40-11:55). His LP test set holds only models Gurobi can solve, because people formulate models they can solve and Gurobi keeps the ones it solves. So models it cannot solve are missing from his own runtime profile.
- **Status and limits** (about 26:21-26:52 and 58:07-59:49):
  - no GPU method was in a release yet;
  - the barrier code was essentially the one Gurobi had used for about 15 years, and its factorization scaled well to 32 cores, with little experience beyond 64;
  - this was his only venture beyond modest parallelism, and he said it was premature for him to say what hardware he would want.
- **MIP on GPUs** (about 1:00:20-1:00:58). General-purpose MIP on GPUs will be hard, and speeding up one phase may not move the total solve time much. This is a stated expectation, as of 2025.

---

## 2. Judgements shown wrong or revised: dated events

**E1. November 2018: a benchmark claim was retracted.** Company-level; Rothberg was CEO. [observed + practice (company); primary]
- **Situation.**
  - MIPLIB 2017 was released at the INFORMS 2018 Annual Meeting. Its benchmark set has 240 instances, and per Mittelmann only the full set is a benchmark set. Gurobi was represented on the MIPLIB committee (Mittelmann, EURO 2019 slide 28).
  - Mittelmann's full-set run of 1 Nov 2018 (CPLEX 12.8.0, Gurobi 8.1.0, Xpress 8.5.1; 12 threads) gave scaled shifted geometric means of 1.48 for CPLEX, 1 for Gurobi and 2.01 for Xpress, with 195, 212 and 180 instances solved (slide 35).
  - Background [observed]: in 2009, Trick's blog had already judged instance-level wins between CPLEX 12.1 and Gurobi 1.1.2 unpredictable, and parallel speed-ups quite unpredictable.
- **Options open.** Advertise the full-set result (Gurobi ahead, about 1.5x over CPLEX at 12 threads), or a subset.
- **What was done** (Mittelmann slide 28; Gurobi announcement). At the INFORMS 2018 Gurobi workshop and in marketing material, including a tweet, Gurobi claimed speed-ups of 2.69x over CPLEX and 5.51x over Xpress on 99 MIPLIB 2017 instances it had selected itself. The claim was worded so that it read as an independent analysis by Mittelmann.
  - [inferred] The slides do not give the thread count behind the 2.69x figure, so comparing it with the 1.48 ratio is only indicative.
- **What came of it.**
  - Gurobi's announcement of 7 Nov 2018, archived at plato.asu.edu/ftp/apology.pdf (paraphrase):
    - the published figures were incorrect, and the claims were retracted in full;
    - Gurobi had thought its subset selection fair and now saw that it was not;
    - it described that subset choice as a basic flaw in how it had analysed the results;
    - Mittelmann had only produced the log files;
    - it apologised to the MIPLIB 2017 committee, to Mittelmann, and to IBM and FICO.
  - Per Mittelmann (slides 29 and 36; bench page):
    - the apology was delivered in his session on the last day of the conference;
    - Achterberg and Gu drafted a paper analysing what had happened;
    - IBM and FICO asked for their results to be removed from all of his benchmarks, and he then removed Gurobi's as well.
  - The draft, "Good Benchmarking Practices - And What Happens If They Are Ignored" (Achterberg, Gu & Winkler, Gurobi, dated 13 Dec 2018), appears in the slides. I found no published version in OpenAlex or Crossref.
  - FICO published "FICO Withdraws from the Mittelmann Benchmarks" (Bastert, 27 Dec 2018). Only the excerpt in the slides was read.
- **The norm involved** (Gleixner et al., MIPLIB 2017, MPC 13:443-490, 2021, p. 445, paraphrase). The benchmark set was built to compare the overall performance of general-purpose solvers, and its selection was designed to avoid bias toward any one solver.
- **Later explanation.**
  - The company's is the retraction itself.
  - Rothberg's own words on the episode: none found, and no source names his personal role.
  - Mittelmann's lessons (slide 38, paraphrase): optimisation software is a cut-throat business, even very smart people overstep, and users now have to benchmark for themselves again.

**E2. 2020 to 2025: the GPU judgement was revised.** Company-level; Rothberg was CEO, then Chief Scientist. [observed (company statements) + practice; primary, full]
- **2020** (support article "Does Gurobi support GPUs?"; Wayback snapshot of 2020-09-23, article updated 2020-09-01). Gurobi said all the evidence so far showed GPUs to be ill-suited to LP, MIP and QP solvers (paraphrase):
  - the very sparse linear algebra of LP lacks the parallelism GPUs need;
  - the SIMD execution model does not suit tree-search nodes that each need different computations.
- **Link to Rothberg** [inferred]. The article sent readers to Rothberg's webinar "How to Exploit Parallelism in Linear and Mixed-Integer Programming" (page published 2020-08-21; presenter listed as Ed Rothberg, CEO and Co-Founder). Its summary promised to discuss whether distributed computing and GPUs would help broadly. The archived slide deck is truncated and its body text is font-encoded.
- **His own 2020 words were more nuanced** [stated, primary via automatic captions].
  - **Source.** YouTube FJz1UxaMWRQ on the Gurobi channel (checked with oEmbed); a sibling agent saved a caption excerpt at `sources/talks/gurobi-2020-parallelism-webinar.methodology-passages.excerpt.transcript.txt`.
  - **On GPUs** (about 51:03-51:27, paraphrase). Every MIP node has its own basis and bounds, so hardware that needs hundreds or thousands of cores doing the same thing is hard to use for MIP. But there were some opportunities: factorization and barrier can exploit a GPU. The rest of that passage is cut from the excerpt.
  - **On quantum computing** (about 52:12-52:49). He called it still a science project, with its future still some way off.
  - **The contrast.** The support article's flat wording and his own spoken hedge differ (Contradiction 5).
- **The wording stayed in place.** Snapshots of 2024-08-05 (article updated 2023-09-27) and 2025-03-24 still carry it.
- **Pressure from outside.** cuPDLP.jl (Nov 2023) and PDLP (2025); see C18.
- **2 Dec 2024.** Rothberg's webinar "New Options for Solving Giant LPs" presented Gurobi's first GPU benchmark results, on Grace Hopper (per the rewritten support article). The video was not watched; an automatic-caption excerpt was read (see 1.6).
- **Rewrite** (between the 2025-03-24 and 2025-06-22 snapshots). The old text was kept and labelled 2023. Gurobi said what had changed (paraphrase): usable GPU sparse linear-algebra libraries, and GPU implementations of barrier and PDHG. It announced an NVIDIA partnership and welcomed cuOpt's open-source PDLP.
- **2025-26.** Gurobi 13.0 ships PDHG on the GPU (company blog), followed by his March 2026 paper (1.6).
- **His explanation.** No first-person retrospective found. The 2026 paper hedges rather than recants (see 1.6).

**E3. August 2024: Gurobi withdrew from the Mittelmann benchmarks.** Company-level; Rothberg was Chairman and Chief Scientist. [observed, primary, full]
- **Gurobi's stated reasons** ("An Update on Gurobi's Participation in the Mittelmann Benchmarks", credited to the Gurobi Team, undated; paraphrase):
  - many test-set sizes no longer match current best practice for benchmarking;
  - rigorous solution checking and detection of solver over-tuning, including tuning by machine learning, demand more time and resources than the administrators have;
  - hence the benchmarks are less useful to practitioners than they were.
- **Mittelmann's record.** Gurobi withdrew in August 2024 and its results were removed. MindOpt followed on 24 Dec 2024.
- **Answered by others?** None found beyond Mittelmann's record. See Contradiction 6.

**E4. 2016 to 2020 to 2025: implied integers.** The definition changed between the report and the journal version (C6), and SCIP's 2025 attempt did not reproduce the reported gain (C7).

**E5. 1999 to 2007: the out-of-core judgement was contested.** See C15.

---

## 3. Recurring blind spots across eras [inferred unless tagged otherwise]

**P1. Evidence outsiders cannot rerun.** The same complaint recurs from 1996 to 2026:
- proprietary matrices (Ng & Raghavan 1999);
- ordering software not released (Gupta 1996/97);
- an unspecified parallelisation step (Andersen & Andersen 1998);
- an internal test set behind a published gain (SCIP 10, 2025);
- no access to solver internals (Dai & Chen).

Counterpoint [practice]: his 2026 paper reports results on the public 43-model Mittelmann LP set alongside a mixed public and customer set.

**P2. Improvement-first heuristics.** RINS and polishing presuppose an incumbent (C1, C2) and can spend the root's time budget (C4). The rival school answered by building construction heuristics (the feasibility pump) and integer-centred neighbourhoods (proximity search).

**P3. Machine-specific engineering ages with the machine.** The 2-D blocking tuned for distributed memory ran into SMP synchronisation costs (C12). The CPU-oriented barrier ran into GPU-era memory and parallelism limits (C18), and the 2020 GPU judgement was revised (E2).

**P4. Wins depend on the test set.**
- E1: a self-selected subset;
- C5 and Contradiction 1: DINS against RINS;
- C7: an internal set against MIPLIB 2017.

Rothberg turned this argument on PDHG himself [stated]: in the 2024-25 webinar he faulted rival comparisons for pairing the newest GPU with old CPUs, and in 2026 he set broad test sets against anecdotal wins. In the same webinar he named his own test set's bias: it keeps only models Gurobi can solve.

## 4. Rothberg as critic (how he engages rivals)

- **2005.** The RINS paper compared against a version of local branching that its own authors had re-engineered (C5 caveat). The local-branching and feasibility-pump school replied with the incumbent-dependence critique and with the feasibility pump (C1) [observed].
- **1999.** Rothberg & Schreiber argued against multifrontal methods out of core; the multifrontal (MUMPS) group rebutted in 2007 (C15) [observed].
- **1994.** Singh, Rothberg & Gupta, SPAA 1994, DOI 10.1145/181014.181329. The title asks whether modelling communication in parallel algorithms is a fruitful interaction between theory and systems. Not read (abstract withheld by the publisher in Semantic Scholar), so its position is not characterised here.
- **2007, a yardstick others adopted.** Achterberg & Raack (MPC 2(2):125-165, 2010, DOI 10.1007/s12532-010-0015-3; ctx) designed their multi-commodity-flow separator to add almost no overhead on instances outside its class. They cite a remark by Bixby & Rothberg (2007) cautioning against judging a new method only within a single problem class (paraphrase) [observed]. [inferred] The same broad-set yardstick returns in his 2026 verdict on PDHG.
- **2024-25 (webinar).** He took issue with rival benchmarks for pairing the newest GPU with old CPUs, admitted that his own test set keeps only models Gurobi can solve, and declined to name an ideal architecture, saying he first needed to understand existing machines better (1.6) [stated, via automatic captions, paraphrase].
- **2026.** He argued from broad test sets, reported his own method's losses and failed variants, kept the cold-started baseline as the winner, and thanked the rival school's lead author (1.6) [stated + practice].

## 5. Map onto the seven layers (framework section 1)

| Layer | What peer critique shows | Items |
|---|---|---|
| 1 Taste | What counts as a fair win: full versus self-selected sets, broad sets versus anecdotal wins | E1, E3, 1.6, P4 |
| 2 Problem choice | No peer critique found | none |
| 3 Idea generation | Rival neighbourhood philosophies: relaxation-induced, integer-centred, distance-induced | C2, C5 |
| 4 Experiment and execution | Machine models and their limits; root time budget; artificial disk delays credited as reproducibility care | C4, C11-C15, C18 |
| 5 Result judgement | Gains that fail to transfer; diminishing returns; candid negative results in 2026 | C7, C9, 1.6 |
| 6 Expression | Disclosure and availability criticised (unspecified methods, unreleased code, proprietary data) | C14, C16, P1 |
| 7 Organisation | Company-level benchmark decisions; personal role unknown | E1, E3 |

---

## Contradictions (kept, not reconciled)

1. **RINS, DINS and local branching.**
   - Danna et al. (2005), as restated by Ghiani et al. 2015: RINS beat local branching and default CPLEX.
   - Ghosh (2007), using the same protocol: DINS beat RINS, local branching and CPLEX.
   - Baena et al. (2015): a problem-specific heuristic beat CPLEX with RINS, and local branching was about level with RINS except on one instance.
   - Salvagnin, Roberti & Fischetti (2025): sub-MIP searches such as RINS are the right tool for solution quality.
2. **Implied integers.**
   - Gurobi (2020 paper): 13% less time and 18% fewer nodes on internal models of more than 10 s.
   - SCIP 10 (2025): roughly neutral, even with a detector that finds far more implied integers (18.8% against 3.3% of MIPLIB 2017 variables).
3. **2-D sparse Cholesky.**
   - For: 2-D layouts scale better (Jacquelin, Lin & Yang, TOMS 2016, DOI 10.1145/2786977; Lee, Kim, Hong & Lee, SAC 2000, DOI 10.1145/338407.338535, say Rothberg showed 2-D block fan-out beating a 1-D panel multifrontal method).
   - Against: an asymptotic isoefficiency case for subtree-to-subcube (Gupta, Karypis & Kumar 1997); too much synchronisation on SMPs (Demmel, Gilbert & Li 1997); a 1-D mapping chosen despite the theory (Heath & Raghavan 1994).
4. **Out-of-core factorization.** Rothberg & Schreiber (1999) prefer left-looking over multifrontal. Agullo et al. (2007) rebut. Rotkin & Toledo (2004) agree that I/O waiting is small.
5. **GPUs for LP.**
   - Gurobi 2020-2025: not well suited (support article).
   - Rothberg 2020, spoken: some opportunity, because factorization and barrier can exploit a GPU.
   - cuPDLP 2023: comparable to Gurobi on standard sets.
   - PDLP 2025: Gurobi's barrier ran out of 1 TB on 8 of 11 giant LPs.
   - Gurobi blog: rival benchmarks may omit crossover and loosen tolerances.
   - Rothberg, 2024-25 webinar: rival comparisons pair the newest GPU with old CPUs.
   - Rothberg 2026: no significant PDHG advantage over a broad set, and the cold-started interior-point method wins on the Mittelmann set.
   - The test sets (giant against modest), tolerances and crossover accounting all differ.
6. **Public benchmarks.** In 2018 Gurobi advertised results on a self-selected subset of a public benchmark set and then retracted them. In 2024 it left public benchmarks, citing set sizes and the risk of over-tuning to public sets. Mittelmann's view: users must now benchmark for themselves.
7. **Presolve cost and benefit.** A simple, fast LP presolver captures about 90% of the size reduction of Gurobi's presolver (Cederberg & Boyd 2026). Others cite the 2020 study for presolve's tenfold-plus overall effect (Zhang, Ploskas & Sahinidis 2026). The metrics (size against solve time) and regimes (LP on GPU against MIP) differ.

## Gaps (what I could not find or read)

- **Rothberg's critiqued papers were not read** (closed access): RINS 2005, polishing 2007, presolve 2020, "Gigaflops" 1996, the "tipping point" paper 2007, Rothberg & Schreiber 1999, Rothberg & Gupta 1994 and Rothberg 1996. I cannot say whether these papers anticipated the critiques.
- **No reply by Rothberg was found** to any of these:
  - the isoefficiency critique (C11);
  - the SMP-overhead and failed-transfer findings (C12, C13);
  - the disclosure remark (C14);
  - the proprietary-matrix and unavailable-software remarks (C16);
  - the incumbent-dependence critique (C1);
  - the implied-integer definition and non-transfer (C6, C7);
  - the presolve cost-benefit result (C8).
- **No first-person account** of the 2018 retraction, the 2020 GPU position or the 2024 withdrawal. No source assigns him a personal role in any of them.
- **Recordings not watched.** I did not watch the 2020 and 2024-25 webinars. I read only the automatic-caption excerpts that sibling agents saved in `sources/talks/`. Those captions are not speaker-checked, and the excerpts cut parts of the GPU passages. The archived 2020 slide deck is truncated and its body text font-encoded, so its GPU slides were not read.
- **Benchmarking documents:** the Achterberg, Gu & Winkler draft of 2018 was not found in print, and only its abstract was seen. The FICO blog post was read only as an excerpt in the slides.
- **Bot walls** at DBLP, ZIB OPUS, HAL and CiteSeerX meant several texts were seen only as Semantic Scholar contexts: Berthold's 2006 thesis, Agullo's 2008 thesis, Agullo et al. 2007, the 1996 report version of A. Gupta's paper, and the 1997 TPDS paper of Gupta, Karypis & Kumar.
- **Leads dropped because their venue could not be verified:**
  - S. J. Maher's 2018 preprint "Large neighbourhood Benders' search" (contexts say RINS performed strongly and DINS less so). The published version, J. Heuristics 27(4):615-648, 2021, DOI 10.1007/s10732-021-09467-z, was checked and does not contain that comparison.
  - A Cacchiani & Hemmelmayr ePubWU working paper (contexts say RINS and local branching do not extend easily to branch-and-price).
  - A Fischetti & Lodi note, "Local branching: basics and extensions" (contexts acknowledge Danna et al.'s hard-fixing results).
- **Performance variability:** I did not check whether the 2000 and 2004 progress studies controlled for it. Danna's 2008 talk was not found; Lodi & Tramontani 2013 (DOI 10.1287/educ.2013.0112) was not read. Koch et al. 2022 summarise the 2004 numbers without disputing them (758 instances; CPLEX 5.0 against 8.0; geometric-mean speed-up of about 12), so no critique of those studies was found.
- **ISCA 1993 working-set claims** (Rothberg, Singh & Gupta): citing contexts were scanned and no explicit critique was found. Not pursued (outside the MILP developer focus).
- **Public review records** (OpenReview or rebuttals) do not exist for his journal-era papers.

## Differences from the prior

1. **Deepened.** Prior method 1, "fit the algorithm to the machine; judged by measured speed". Peers bounded where his machine-specific designs hold:
   - an asymptotic isoefficiency critique (Gupta, Karypis & Kumar 1997);
   - SMP synchronisation costs of 2-D blocking (Demmel, Gilbert & Li 1997);
   - a 1-D mapping chosen in practice despite 2-D theory (Heath & Raghavan 1994);
   - a Rothberg idea that failed to transfer to sparse LU (Demmel et al. 1999, p. 731).
2. **Deepened, and new.** Prior method 2, "orderings judged empirically over many matrices". A rival group independently confirmed AMMF's gain, 25% fewer operations than MMD by geometric mean (Ng & Raghavan 1999). But his evidence was criticised as not rerunnable: proprietary matrices (Ng & Raghavan) and software not available for comparison (A. Gupta 1996/97). The prior had none of this.
3. **Deepened.** Prior method 3, "the MIP solver as its own subroutine (RINS, guided dives, polishing)". The boundaries are now documented, each with its critic:
   - an incumbent is needed (feasibility pump 2005; Fischetti & Lodi 2008);
   - RINS is coupled to the solver's internal incumbent (Fischetti & Monaci 2014);
   - the share of fixed variables must be high enough (Berthold & Gleixner 2014);
   - RINS can use up the root's time (Baena et al. 2015);
   - a rival claimed superiority (Ghosh 2007).

   Polishing drew almost no critique, apart from its cost (Verhaeghe et al. 2020).
4. **Deepened, with a counter-example, and new.** Prior method 4, "benchmark-driven engineering on internal libraries". An internal-set gain did not transfer to SCIP (SCIP 10, 2025). At company level there was a 2018 retraction of a claim built on a subset, and a 2024 exit from public benchmarks. The prior presented benchmark-driven engineering only as a strength.
5. **New.** Prior method 5, "few papers". He is still writing computational papers in 2026: a sole-authored arXiv paper (2603.03150) that reports its own method's losses and failed variants, and answers a rival school.
6. **Deepened.** Prior fact 1, "co-founded Gurobi 2008". Mittelmann's slide 13 says Bixby presented Gurobi's first results at INFORMS in Washington, DC, in late 2008, after 18 months of work, 9 of which were code development by Gu and Rothberg. [observed, primary (observer)]
7. **Deepened, partly resolving prior uncertainty 2.** He was at Silicon Graphics around 1996-97 (acknowledgement in Demmel, Gilbert & Li 1997). The prior's "possibly Intel" guess was not checked. His titles are now dated: CEO and Co-Founder in Aug 2020 (Gurobi webinar page); Chief Scientist and Chairman of the Board in Dec 2024 (webinar page); called the Gurobi founder in the 2025 support article.
8. **Prior uncertainty 1 ("did he write Gurobi's barrier code?") is still unresolved.** New evidence:
   - hands-on barrier work in 2026: the warm start inside Gurobi 13.0 (arXiv 2603.03150);
   - in the 2024-25 webinar he describes the barrier code as Gurobi's own, essentially unchanged for about 15 years (automatic captions, paraphrase).

   Authorship of the barrier code is still not established.
9. **Prior uncertainty 3 ("benchmarking conventions: his or Achterberg's?") is deepened but unresolved.** After the 2018 incident, the written analysis of benchmarking practice was drafted by Achterberg, Gu and Winkler, not by Rothberg (Mittelmann's slides).
10. **Deepened.** Prior fact 3, "polishing became a CPLEX feature". Confirmed through how others use it, and RINS was dated to CPLEX 9's `MIPEmphasis = 4` (Danna, 4OR 2004).
11. **Overturned:** none. Nothing found contradicts a prior claim outright. The closest is the prior's purely positive framing of benchmark-driven performance claims, qualified by E1, E3 and C7.

## Sources

Finding aids (not counted): this workflow's DBLP SPARQL export for 82/5663 and 15/5276 (2026-12-04); the Semantic Scholar Graph API citation-context pulls for 20 Rothberg works (2026-12-04).

**Rothberg's works, cited by identifier only** (bibliographic check, text not read): Danna, Rothberg & Le Pape 2005, DOI 10.1007/s10107-004-0518-7 · Rothberg 2007, DOI 10.1287/ijoc.1060.0189 · Achterberg, Bixby, Gu, Rothberg & Weninger 2020, DOI 10.1287/ijoc.2018.0857 · Lustig & Rothberg 1996, DOI 10.1016/0167-6377(96)83270-6 · Rothberg & Schreiber 1999, DOI 10.1137/S1064827597322975 · Rothberg & Gupta 1994, DOI 10.1137/0915085 · Rothberg 1996, DOI 10.1137/S106482759426715X · Rothberg & Eisenstat 1998, DOI 10.1137/S0895479896302692 · Hendrickson & Rothberg 1998, DOI 10.1137/S1064827596300656 · Rothberg & Schreiber 1994, DOI 10.1109/SUPERC.1994.344344 · Bixby & Rothberg 2007, DOI 10.1007/s10479-006-0091-y · Singh, Rothberg & Gupta 1994, DOI 10.1145/181014.181329 · Bixby, Fenelon, Gu, Rothberg & Wunderling 2004, DOI 10.1137/1.9780898718805.ch18

**Consulted (61):**
1. Rothberg, "Hybridizing PDHG and Interior-Point Methods", 2026-03-03, arXiv 2603.03150v1. Primary, full
2. Hojny et al., "The SCIP Optimization Suite 10.0", 2025-11, arXiv 2511.18580v1. Primary, full section (pp. 12-13)
3. van der Hulst & Walter, "Implied Integrality in Mixed-Integer Optimization", IPCO 2025, arXiv 2504.07209v2. Primary, full introduction
4. Cederberg & Boyd, "Presolving for GPU-Accelerated First-Order LP Solvers", 2026-04, arXiv 2604.23951v1. Primary, full sections
5. Xu, Zhou & Pokutta, "Agentic MIP Research: Accelerated Constraint Handler Generation", 2026-05, arXiv 2605.09186v1. Primary, p. 1
6. Dai & Chen, "Parallelized Conflict Graph Cut Generation", arXiv 2311.03706 (MPC). Primary, ctx
7. Brito & Santos, "Preprocessing and cutting planes with conflict graphs", arXiv 1909.07780. Primary, ctx
8. Zhang, Ploskas & Sahinidis, "A novel linear optimization presolve technique based on Fourier-Motzkin elimination", MPC 2026, DOI 10.1007/s12532-026-00316-3. Secondary, ctx
9. Fischetti, Glover & Lodi, "The feasibility pump", Math. Program. 104(1):91-104, 2005, DOI 10.1007/s10107-004-0570-3. Primary, ctx
10. Fischetti & Lodi, "Repairing MIP infeasibility through local branching", C&OR 35(5):1436-1445, 2008, DOI 10.1016/j.cor.2006.08.004. Primary, ctx
11. Fischetti, Lodi & Salvagnin, "Just MIP it!", Matheuristics (Annals of Information Systems 10):39-70, dated 2009 by OpenAlex, DOI 10.1007/978-1-4419-1306-7_2. Primary, ctx
12. Lodi, Malaguti, Stier-Moses & Bonino, "Design and Control of Public-Service Contracts...", Mgmt Sci 62(4):1165-1187, 2016, DOI 10.1287/mnsc.2015.2174. Primary, ctx
13. Fischetti & Monaci, "Proximity search for 0-1 mixed-integer convex programming", J. Heuristics 20(6):709-731, 2014, DOI 10.1007/s10732-014-9266-x. Primary, abs+ctx
14. Berthold & Gleixner, "Undercover: a primal MINLP heuristic exploring a largest sub-MIP", Math. Program. 144:315-346, 2014, DOI 10.1007/s10107-013-0635-2. Primary, ctx
15. Gomes, Santos & Souza, "A Pre-processing Aware RINS Based MIP Heuristic", HM 2013, LNCS 7919, DOI 10.1007/978-3-642-38516-2_1. Primary, abs
16. Baena, Castro & González, "Fix-and-relax approaches for controlled tabular adjustment", C&OR 58:41-52, 2015, DOI 10.1016/j.cor.2014.11.018 (preprint UPC-DEIO DR 2013-02). Primary, full section
17. Ghosh, "DINS, a MIP Improvement Heuristic", IPCO 2007, LNCS 4513:310-323, DOI 10.1007/978-3-540-72792-7_24. Primary, abs+ctx
18. Ghiani, Laporte & Manni, "Model-based automatic neighborhood design by unsupervised learning", C&OR 2015, DOI 10.1016/j.cor.2014.09.006. Secondary, ctx
19. Salvagnin, Roberti & Fischetti, "A fix-propagate-repair heuristic for mixed integer programming", MPC 17(1):111-139, 2025 (online 2024), DOI 10.1007/s12532-024-00269-5. Primary, ctx
20. Kiziltan, Lodi, Milano & Parisini, "Bounding, filtering and diversification in CP-based local branching", J. Heuristics 18(3):353-374, 2012 (online 2011), DOI 10.1007/s10732-011-9190-2. Primary, ctx
21. Danna, "Integrating local search techniques into mixed integer programming", 4OR 2(4):321-324, 2004, DOI 10.1007/s10288-004-0042-x. Primary, ctx
22. Berthold, "RENS: the optimal rounding", MPC 6(1):33-54, 2014, DOI 10.1007/s12532-013-0060-9. Primary, abs+ctx
23. Berthold, "Primal Heuristics for Mixed Integer Programs", diploma thesis, TU Berlin, 09.2006 (ZIB OPUS docId 1029; metadata from www.zib.de/userpage/berthold/). Primary, ctx
24. Verhaeghe, Nijssen, Pesant, Quimper & Schaus, "Learning optimal decision trees using constraint programming", Constraints 25(3-4):226-250, 2020, DOI 10.1007/s10601-020-09312-3. Primary, ctx
25. Gupta, Karypis & Kumar, "Highly scalable parallel algorithms for sparse matrix factorization", IEEE TPDS 8(5):502-520, 1997, DOI 10.1109/71.598277. Primary, ctx
26. Karypis & Kumar, "A high performance sparse Cholesky factorization algorithm for scalable parallel computers", Frontiers '95, pp. 140-147, DOI 10.1109/FMPC.1995.380454. Primary, ctx
27. Heath & Raghavan, "Performance of a fully parallel sparse solver", SHPCC 1994, pp. 334-341, DOI 10.1109/SHPCC.1994.296662. Primary, ctx
28. Demmel, Gilbert & Li, "An Asynchronous Parallel Supernodal Algorithm for Sparse Gaussian Elimination", UCB//CSD-97-943, 1997-02-27 (SIMAX 20(4):915-952, 1999, DOI 10.1137/S0895479897317685). Primary, full sections
29. Demmel, Eisenstat, Gilbert, Li & Liu, "A supernodal approach to sparse partial pivoting", SIMAX 20(3):720-755, 1999, DOI 10.1137/S0895479895291765. Primary, full sections
30. Andersen & Andersen, "A parallel interior-point algorithm for linear programming on a shared memory machine", CORE DP 1998008, 1998, RePEc:cor:louvco:1998008. Primary, abstract (RePEc) + ctx
31. Agullo, Guermouche & L'Excellent, "Towards a Parallel Out-of-core Multifrontal Solver: Preliminary Study", INRIA report, 2007, HAL inria-00130278. Primary, ctx
32. Agullo, "On the Out-Of-Core Factorization of Large Sparse Matrices", PhD thesis, 2008 (DBLP phd/hal/Agullo08, via Semantic Scholar). Primary, ctx
33. Rotkin & Toledo, "The design and implementation of a new out-of-core sparse Cholesky factorization method", ACM TOMS 30(1):19-46, 2004, DOI 10.1145/974781.974783. Primary, ctx
34. A. Gupta, "Fast and effective algorithms for graph partitioning and sparse-matrix ordering", IBM J. Res. Dev. 41(1.2):171-183, 1997, DOI 10.1147/rd.411.0171 (context from the 1996 IBM report version). Primary, ctx
35. Ng & Raghavan, "Performance of Greedy Ordering Heuristics for Sparse Cholesky Factorization", SIMAX 20(4):902-914, 1999, DOI 10.1137/S0895479897319313. Primary, ctx
36. Reissig, "Local fill reduction techniques for sparse symmetric linear systems", Electrical Engineering 89(8):639-652, 2007, DOI 10.1007/s00202-006-0042-2. Primary, ctx
37. Davis, Rajamanickam & Sid-Lakhdar, "A survey of direct methods for sparse linear systems", Acta Numerica 25:383-566, 2016, DOI 10.1017/S0962492916000076. Secondary, ctx
38. Pellegrini, Roman & Amestoy, "Hybridizing nested dissection and halo approximate minimum degree for efficient sparse matrix ordering", Concurrency: Pract. Exp. 12(2-3):69-84, 2000, DOI 10.1002/(SICI)1096-9128(200002/03)12:2/3<69::AID-CPE472>3.0.CO;2-W. Primary, ctx
39. Duff & Uçar, "Combinatorial Problems in Solving Linear Systems", in Combinatorial Scientific Computing, 2012, DOI 10.1201/b11644-3. Secondary, ctx
40. Lu & Yang, "cuPDLP.jl: A GPU Implementation of Restarted PDHG for LP in Julia", 2023-11, arXiv 2311.12180. Primary, abs
41. Lu, Yang, Hu, Huangfu, Liu, Liu, Ye & Zhang, "cuPDLP-C", 2023-12, arXiv 2312.14832. Primary, abs
42. Applegate, Díaz, Hinder, Lu, Lubin, O'Donoghue & Schudy, "PDLP: A Practical First-Order Method for Large-Scale Linear Programming", 2025-01, arXiv 2501.07018. Primary, abs
43. Touretzky, Luce, Torres Sanchez & Tasseff, "Using GPUs to Solve LPs vs. MIPs: What's the Difference?", Gurobi blog, undated (refers to v13.0), https://www.gurobi.com/resources/blog/using-gpus-to-solve-lps-vs-mips-what-s-the-difference. Primary (company), full
44. Gurobi support article "Does Gurobi support GPUs?", Wayback snapshots 2020-09-23, 2024-08-05, 2025-03-24 and 2025-06-22 of support.gurobi.com/hc/en-us/articles/360012237852. Primary (company), full
45. Gurobi webinar page "How to Exploit Parallelism in Linear and Mixed-Integer Programming", published 2020-08-21, presenter Rothberg (Wayback 2020-09-20), with the slide PDF (Wayback 2020-11-28, truncated). Primary, summary only
46. Gurobi webinar page "New Options for Solving Giant LPs", 2024-12-02, https://www.gurobi.com/resources/webinar-events/new-options-for-solving-giant-lps. Primary (company), description only; video not watched
47. Gurobi announcement of 2018-11-07 (retraction), as archived at https://plato.asu.edu/ftp/apology.pdf. Primary (company), full
48. Mittelmann, "Benchmarking Optimization Software - a (Hi)Story", EURO 2019 slides, https://plato.asu.edu/talks/euro2019.pdf. Primary (observer), full
49. Mittelmann, "Benchmarks for Optimization Software", https://plato.asu.edu/bench.html, read 2026-12-04. Primary (observer), header read
50. Gurobi Team, "An Update on Gurobi's Participation in the Mittelmann Benchmarks", undated (Aug 2024 per Mittelmann), https://www.gurobi.com/resources/blog/an-update-on-gurobi-s-participation-in-the-mittelmann-benchmarks. Primary (company), full
51. Achterberg, Gu & Winkler, "Good Benchmarking Practices - And What Happens If They Are Ignored", Gurobi draft, 2018-12-13. Seen only as title and abstract in source 48; no publication found. Primary, abs
52. Bastert, "FICO Withdraws from the Mittelmann Benchmarks", FICO community blog, 2018-12-27. Seen only as an excerpt in source 48. Primary, excerpt
53. Gleixner et al., "MIPLIB 2017: data-driven compilation of the 6th mixed-integer programming library", MPC 13:443-490, 2021, DOI 10.1007/s12532-020-00194-3. Primary, passage p. 445
54. Koch, Berthold, Pedersen & Vanaret, "Progress in mathematical programming solvers from 2001 to 2020", EURO J. Comput. Optim. 10:100031, 2022, DOI 10.1016/j.ejco.2022.100031 (arXiv 2206.09787). Secondary (regarding the 2004 study), sections read
55. Trick, "Mittelmann's Benchmarks CPLEX verus Gurobi", blog, 2009-08-17, https://mat.tepper.cmu.edu/blog/index.php/2009/08/17/mittelmanns-benchmarks-cplex-verus-gurobi. Primary (observer), full
56. Achterberg & Raack, "The Mcf-separator", MPC 2(2):125-165, 2010, DOI 10.1007/s12532-010-0015-3. Primary, ctx (applies a Bixby-Rothberg remark: add no overhead on instances outside a method's class)
57. Jacquelin, Lin & Yang, "PSelInv", ACM TOMS 43(3), 2016, DOI 10.1145/2786977 (arXiv 1404.0447). Primary, ctx
58. Lee, Kim, Hong & Lee, "Task scheduling using a block dependency DAG for block-oriented sparse Cholesky factorization", ACM SAC 2000, DOI 10.1145/338407.338535. Primary, ctx
59. Maher, "Enhancing large neighbourhood search heuristics for Benders' decomposition", J. Heuristics 27(4):615-648, 2021, DOI 10.1007/s10732-021-09467-z. Primary, full text checked only to confirm the absence of the 2018 preprint's RINS/DINS comparison
60. Rothberg, webinar "How to Exploit Parallelism in Linear Programming and Mixed-Integer Programming", YouTube FJz1UxaMWRQ, Gurobi channel, uploaded 2020-08-21 per the transcript header (title and channel checked with oEmbed); read as the automatic-caption excerpt `sources/talks/gurobi-2020-parallelism-webinar.methodology-passages.excerpt.transcript.txt`, saved by a sibling agent in this run. Primary (his words), captions not speaker-checked
61. Rothberg, webinar "New Options for Solving Giant LPs", YouTube B9rKByy2ym4, Gurobi channel, uploaded 2025-03-20 per the transcript header (event page dated 2024-12-02; title and channel checked with oEmbed); read as the automatic-caption excerpt `sources/talks/giant-lps-2025-webinar.excerpt.transcript.txt`, saved by a sibling agent in this run. Primary (his words), captions not speaker-checked
