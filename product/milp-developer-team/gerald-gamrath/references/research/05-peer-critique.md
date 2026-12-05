# Gerald Gamrath: peer critique (research agent 05)

- **Researcher:** Gerald Gamrath. DBLP pid 77/8030 (13 records, 2010-2023, as exported by this workflow's DBLP SPARQL query on 2026-12-05); ORCID 0000-0001-6141-5937; Semantic Scholar author 3041834 (30 papers listed)
- **Dimension:** 05, peer critique: blind spots, limits of applicability, judgements shown wrong or revised; for each critique, the critic, the source, and whether and how it was answered
- **Research date:** 2026-12-05
- **Sources consulted:** 66, listed under Sources (19 of his own documents or pages, 47 by others; a 20th item of his, G20, is listed but was seen as metadata only). 60 carry a DOI or an arXiv id; the other 6 carry a thesis record, a report number or a URL. Reading depth is marked on every line
- **WebSearch calls used:** 2 of 5. Everything else came from curl on the Semantic Scholar Graph API, OpenAlex, Crossref, DataCite, the arXiv API, the DBLP SPARQL endpoint, publisher, repository and vendor-hosted PDFs, and one WebFetch
- **Local corpus:** at the start of this run `references/sources/{papers,talks,essays,software}` held only `.gitkeep`, so there is no user-supplied material. `private/` was not opened. No talk transcript was saved
- **Prior:** `00-prior.md` was read first. See "Differences from the prior" at the end

## How to read this note

**How the critiques were found.** Semantic Scholar citation contexts were pulled for 19 of his works (the 2010 GCG paper and diploma thesis, the branching, presolve, reoptimization, SCIP-Jack, heuristics, degeneracy and supply-chain papers, his PhD thesis, the SCIP 3.2 and 7.0 reports, MIPLIB 2010 and MIPLIB 2017): 1,602 citing records, 957 of them with the citing sentence extracted. These were filtered with contrast and limitation keywords. OpenAlex supplied the citing-work lists (with abstracts) for 13 works. Every candidate with an open copy (arXiv, Springer open access, Optimization Online, Dagstuhl, DepositOnce, repository preprints) was downloaded and the passage citing him was read in context. ZIB OPUS and DBLP's web pages answered with bot challenges, HAL and the AAAI site returned HTML instead of PDFs, and several journals are closed, so some critiques rest only on the sentence Semantic Scholar extracted. Those are marked **ctx**.

**Tags.**
- **[stated]**: Gamrath's own words (paraphrased here, see the quotation policy).
- **[practice]**: what he did, documented in papers, code or release reports. Results of co-authored work are team results; his personal share is named only where a source names it.
- **[observed]**: what others report or argue.
- **[inferred]**: my inference.

**Source and reading depth.**
- **primary**: the critic's or Gamrath's own document. **secondary**: someone reporting on it.
- **full**: the full text, or the whole relevant section, was read. **part**: the named sections or pages were read. **abs**: abstract only. **ctx**: only the citing sentence(s) extracted by Semantic Scholar.

**Quotation policy.** Copyright limits apply, so this note uses one verbatim quote (section 1.1, item D1). Critique items are labelled by section (D for decomposition, R reoptimization, F fix-and-propagate, S SCIP-Jack, M MIPLIB); source labels are G (his own) and C (others). Everything else is a faithful paraphrase, marked "paraphrase" where it reports someone's argument, and is never placed in quotation marks. Titles are in italics.

**Page references.** For journal articles read in the publisher's version, pages are the journal's. For preprints, pages are those of the preprint read (named in Sources). His PhD thesis is cited by its printed page numbers.

**Era and resource map** (the context for every item below):
- **A. 2009-2012, diploma thesis and GCG.** Diploma thesis *Generic Branch-Cut-and-Price* at TU Berlin, submitted 16 March 2010, written at ZIB under PD Dr. M. Lübbecke (title page). GCG 0.7 on SCIP 1.2.0.5 with CPLEX 12.1, run on Core2 Quad desktops with 4 or 16 GB (G1 §4). Two-author work; he presented GCG talks in 2011 and 2012 (homepage, G18).
- **B. 2011-2019, SCIP core developer at ZIB.** PhD student for more than nine years, supervised first by Martin Grötschel, then by Thorsten Koch; reviewers Koch and Domenico Salvagnin; defence 20 March 2020 (thesis front matter, G12). SCIP 3.x-6.x; the reoptimization experiments, for instance, ran SCIP 3.1.0.1 with CPLEX 12.6 on one Xeon with 16 GB (G7 p. 9). Release reports carry about 20 authors (21 on G15). Long cooperation with SAP on supply-network planning, his main ZIB project (G13, G18). DIMACS Challenge 2014 (SCIP-Jack). MIPLIB 2017 compilation (2016-2018).
- **C. October 2019 - February 2020, I²DAMO GmbH.** He headed SCIP development for release 7.0 (homepage, G18).
- **D. Since February 2020, COPT.** Develops the Cardinal Optimizer in a cooperation with Cardinal Operations (G18). Closed code: the only public account of his COPT work found is the abstract of his MIP Workshop 2024 talk (G19).

---

## 1. Limits of applicability, method by method

### 1.1 Generic Dantzig-Wolfe decomposition: GCG (era A)
Paper: Gamrath & Lübbecke, SEA 2010, LNCS 6049, pp. 239-252, DOI 10.1007/978-3-642-13193-6_21 (G1), read in full in the Optimization Online preprint. The critiques after about 2012 target GCG as developed further by Lübbecke's group (GCG 2.x and 3.0, with automatic structure detection by Bergner and others), not the GCG 0.7 code of 2010; his DBLP record (13 records, exported 2026-12-05) has no GCG paper after 2010, while his homepage lists GCG talks in 2011 and 2012 (G18) [practice].

**D1. The structure has to be supplied; deciding whether and how to decompose is the real problem.** [stated, primary, full] then [observed, primary]
- **His own limits, 2010.** Paraphrase: the block structure had to be given in an extra input file (G1 §3.1); a tailored approach was expected to beat the generic one, hence the customization hooks (G1 §3.7), in the authors' words: "It is to be expected that a tailor-made approach will outperform a generic one" (G1 §3.7). The closing section left open whether decomposition beats branch-and-cut on a significant share of models whose structure is unknown, and called deciding whether and how to decompose a much harder question (paraphrase, G1 §5).
- **Critic, 2023.** Basso & Ceselli, Math. Program. Comput. 15:153-194, DOI 10.1007/s12532-022-00230-4 (C9) [part]. Paraphrase: GCG is the state of the art (p. 154); automatic decomposition is the main obstacle to making decomposition solvers like GCG as effective as generic branch-and-cut, which needs no input beyond the model (p. 159).
- **Critic, 2022-23.** Hansknecht, Joormann, Korn, Morscheck & Stiller, EJOR 304:779-796, DOI 10.1016/j.ejor.2022.04.016 (C17) [ctx]. Paraphrase: generic column generation has progressed (citing G1), but a problem's structure cannot in general be recognized automatically, so integer-programming software still has to be adapted to the problem.
- **Critic with a benchmark, 2022.** Yıldız, Boland & Savelsbergh, Oper. Res. 70:1854-1872, DOI 10.1287/opre.2021.2210 (C11) [part, preprint]. They ran GCG from the SCIP Optimization Suite 7.0 at default settings and told it the linking constraints, because letting it detect the structure itself performed significantly worse (paraphrase, preprint p. 16).
- **Answered?** By Gamrath: pre-empted in 2010, not answered later. By the GCG group: automatic detection (Bergner et al., Math. Program. 149:391-424, 2015, DOI 10.1007/s10107-014-0761-5, C13, ctx) and learned prediction of whether to decompose (Kruber, Lübbecke & Parmentier, CPAIOR 2017, DOI 10.1007/978-3-319-59776-8_16, C14, not read). Basso & Ceselli report the 2015 result as: generic detectors plus a decomposition solver beat CPLEX on a subset of general MIPLIB models, but averages were mixed (paraphrase, C9 p. 155) [observed, secondary for C13].

**D2. Pricing by a general MIP solver is slow.** [observed, primary, ctx]
- **Critic, 2014.** Rambau & Schwarz, Optim. Methods Softw. 29:353-375, DOI 10.1080/10556788.2013.768993 (C12). Paraphrase: solving every pricing problem by integer programming, as GCG does, is most probably not competitive for their laser-sharing vehicle-routing problem. A judgement in passing, not a benchmark.
- **His own data agree in part** [practice, primary, full]. On the capacitated p-median sets, swapping GCG's default MIP pricing for a dynamic-programming knapsack solver cut the shifted geometric mean time by more than 60%; still, generic GCG beat plain SCIP on those sets (G1 §4.1, Table 1).
- **Answered?** No reply found. The 2010 design already offered pricing-solver plugins for this case (G1 §3.7).

**D3. Rival benchmarks of GCG.** [observed, primary]
- **Decomposition branching, 2022** (C11, part). On weighted set covering and regionalized p-median instances, decomposition branching explored far fewer nodes and was much faster than CPLEX and significantly outperformed the Dantzig-Wolfe implementation in SCIP (paraphrase, preprint pp. 1, 4).
- **Data-driven decomposition, 2023** (C9, part). On 30 unstructured MIPLIB 2017 instances with GCG 3.0.1: at the root node the three GCG configurations hit the 2-hour limit in 43-47% of runs against about 20% for the data-driven framework, which was more than twice as fast as GCG and GCG-Full in mean time over the instances that did not time out (Observation 3, p. 174). The data-driven runs, however, ended in undocumented solver errors on another 18% of the instances, 5-6 per run against 0-1 for the GCG configurations (Table 2 and text, pp. 174-175). Bounds against default GCG, per data-driven run: better on 6-8 instances, equal on 14-15, worse on 3, with the 5-6 instances that had computational issues left out (Table 3, p. 175); the paper's almost 50% equal, about 23% better and 10% worse are shares of all 30 instances (Observation 4, p. 175). In preliminary tests the authors also met frequent undocumented solver errors with some GCG settings (p. 170). The commercial SAS community-detection decomposition (Khaniyev et al., C15) was compared too.
- **Random sampling, 2020** (Basso, Ceselli & Tettamanzi, Ann. Oper. Res. 284:501-526, DOI 10.1007/s10479-018-3067-9, C10, ctx). GCG's detectors did better on most perturbations of fiber, failed to produce a solution on most perturbations of p2756, and on rout reached a slightly better bound only after hours where random decompositions came close in seconds (paraphrase).
- **Era.** 2018-2023; C9 used GCG 2.1.1 for training runs and GCG 3.0.1 for the comparisons, on SCIP 7.0.0 with CPLEX 12.6.3 (pp. 168-170); not Gamrath's code.
- **Answered?** No reply by Gamrath or the GCG authors found in this run.

**Rival schools around GCG** [observed, primary unless marked]
- DIP (Ralphs, Galati): Wang & Ralphs, CPAIOR 2013, DOI 10.1007/978-3-642-38171-3_31 (C16, ctx) present GCG as an approach similar to DIP and their hypergraph-detection study as following the study done for GCG's development (paraphrase). Convergent, not hostile.
- Community detection: Khaniyev, Elhedhli & Erenay, INFORMS J. Comput. 30:570-587, DOI 10.1287/ijoc.2017.0797 (C15, abs) replace graph or hypergraph partitioning, the device of the existing detectors, citing a major drawback of those methods (paraphrase of the abstract).
- Model-class genericity: the VRPSolver of Pessoa, Sadykov, Uchoa & Vanderbeck, Math. Program. 183:483-523, DOI 10.1007/s10107-020-01523-z (C19, searched) is generic for vehicle-routing-type models with resource-constrained path pricing, not for arbitrary MIPs. It never mentions GCG; reading it as a rival bet is [inferred].
- Uptake in the same family: Lübbecke, Maher & Witt, Discrete Optim. 39:100626, DOI 10.1016/j.disopt.2021.100626 (C18, ctx) single out the domain propagation of G1 as an exception to problem-specific branch-and-price techniques (paraphrase).

### 1.2 Strong branching with domain propagation, and how branching rules are measured (era B)
Papers: Gamrath, CPAIOR 2013, DOI 10.1007/978-3-642-38171-3_25 (G3, metadata); Gamrath, EURO J. Comput. Optim. 2:99-122, 2014, DOI 10.1007/s13675-014-0021-8 (G4, content via thesis ch. 3); Gamrath & Schubert, OR Proceedings 2017 (2018), pp. 165-170, DOI 10.1007/978-3-319-89920-6_23 (G9, content via thesis ch. 2).

- **His results** [practice, primary, full]. In SCIP's default hybrid branching, propagation inside strong branching cut average tree size by 8.2% and time by 5.8%; the method has been a SCIP default since release 3.1 (thesis pp. 75-76). In a full-strong-branching setting, time fell by almost 20% and nodes by more than 25% (thesis p. 61).
- **No direct critique found.** Citing sentences describe it as an improvement (Hendel, CPAIOR 2015, DOI 10.1007/978-3-319-18008-3_14, C46, ctx; Berthold & Salvagnin, CPAIOR 2013, DOI 10.1007/978-3-642-38171-3_3, C45, ctx).
- **His measurement became others' critique of strong-branching imitation** [observed, primary]:
  - Scavuzzo, Aardal, Lodi & Yorke-Smith, Math. Program. 217:123-166 (online 2024), DOI 10.1007/s10107-024-02130-y (C20, part). Paraphrase: Gamrath and Schubert showed that standard strong branching profits from by-products of scoring (bound tightenings, statistics); an imitator cannot, so even perfect imitation would perform worse than expected (p. 141).
  - Scavuzzo et al., NeurIPS 35 (2022), DOI 10.52202/068431-1345, arXiv 2205.11107 (C21, ctx). Paraphrase: strong-branching side effects such as early infeasibility detection do not fit the branching MDP (citing G9); strong branching can be ineffective when the LP is uninformative or dual degenerate (citing G11); in their analysis strong-branching scores were in most cases not discriminative, a problem for rules that lean on them, such as SCIP's default or an imitation policy.
  - González-Rodríguez et al., INFORMS J. Comput. 38:1490-1502 (2026), DOI 10.1287/ijoc.2024.0775, arXiv 2406.03626 (C22, part). They use G9 to argue that no imitator can match the tree reduction of a strong-branching implementation that detects infeasible children (paraphrase, arXiv v1 pp. 2-3).
  - Feng & Yang (SORREL), AAAI 39:11212-11220 (2025), DOI 10.1609/aaai.v39i11.33219 (C24, ctx): full strong branching is costly and becomes suboptimal when the LP relaxation is uninformative, citing G11 (paraphrase).
- **Theory uptake, not critique.** Shah, Dey & Molinaro, INFORMS J. Comput. 38:53-66 (2026), DOI 10.1287/ijoc.2024.0709, arXiv 2402.05213 (C23, part) implemented full strong branching as a pure oracle, without side effects, to allow fair node counting in the sense of G9 (paraphrase, arXiv v1 p. 9); per their abstract, they prove that any rule branching only on fractional variables is non-monotone with respect to added cuts.
- **Answered?** Nothing to answer; the ML papers build on his point. [inferred] The critique he supplied is aimed at a practice (node counts of side-effect rules), not at his own method.

### 1.3 Lookahead branching (era B, 2017-2020)
Source: thesis ch. 4, joint work with Christoph Schubert, a master's student he supervised at ZIB (thesis pp. 5, 77). Self-critique only; no outside critique found.
- [practice, primary, full] Full-scale lookahead cut tree size by up to 50% against full strong branching but was impractical because of its time (thesis pp. 77, 118). The abbreviated version cut nodes by 20.8% with an 18.8% slowdown (p. 118); a pseudocost-ranked variant beat full strong branching on average in time and nodes (pp. 118-119).
- [stated, primary, full] He was sceptical that lookahead could be used inside state-of-the-art hybrid rules, which do far fewer strong-branching calls, so its overhead weighs more; good predictors of when it pays would be needed (paraphrase, p. 119).
- The correction of his student's earlier figures is a dated event in 2, E4.

### 1.4 Branching on multi-aggregated variables (era B, 2015)
Paper: Gamrath, Melchiori, Berthold, Gleixner & Salvagnin, CPAIOR 2015, LNCS 9075, pp. 141-156, DOI 10.1007/978-3-319-18008-3_10 (G5, content via thesis ch. 6). Self-critique only; no outside critique found (the one Semantic Scholar context is empty).
- [stated, primary, full] On general MIP instances the extra overhead did not pay off: multi-aggregated disjunctions brought no significant benefit and were rarely chosen, though a few extra instances were solved. On resource-allocation and scheduling models the gains were significant (paraphrase, thesis pp. 185-186; Table 6.6 lists, for one subset, 211 against 200 instances solved).
- [stated] Preconditions he named: propagation and conflict analysis would have to handle general disjunctions efficiently, and adding and removing rows slows current simplex codes; a detector should switch the rule on only where the structure is present (paraphrase, p. 186).
- [inferred] No later paper of his takes up these preconditions (DBLP list); the method stayed a scheduling-class tool.

### 1.5 Dual degeneracy and cloud branching (era B, 2017-2020)
Papers: Berthold, Gamrath & Salvagnin, ZIB-Report 19-17 (2019) (G20, metadata); Gamrath, Berthold & Salvagnin, EURO J. Comput. Optim. 8:241-261, 2020, DOI 10.1007/s13675-020-00130-z (G11, content via thesis ch. 5).
- [practice, primary, full] Cloud intervals cut tree size by 37.1% (most-infeasible), 27.9% (pseudocost) and 17.7% (reliability branching) on models needing at least 100 nodes; full strong cloud branching cut time by 18.4% on hard instances (thesis p. 166).
- [stated, primary, full] For SCIP's default hybrid branching, sampling a cloud of optimal LP solutions was too slow with the available methods; he built a degeneracy-aware hybrid rule instead that switches strong branching off at highly degenerate nodes, 15.3% faster on affected instances and a SCIP default since 7.0 (paraphrase, p. 166).
- **Reception.** Used as evidence against strong-branching imitation (1.2) and adopted as a signal: Adegbindin, Dietrich & Pender, arXiv 2611.16543 (2026) (C42, part) use his classical degeneracy rate to decide when to race extra seeded SCIP runs. No critique of the study itself found.

### 1.6 Reoptimization (era B, 2014-2016)
Paper: Gamrath, Hiller & Witzig, SEA 2015, LNCS 9125, pp. 181-192, DOI 10.1007/978-3-319-20086-6_14 (G7), read in the ZIB preprint on Optimization Online (§4-5, pp. 9-11). Feature shipped in SCIP 3.2 (G15 §2.1).

**Scope stated by the authors** [practice, primary, full]
- Tested on two applications only: sequences of GCG pricing problems for vertex colouring (COLOR02/03/04) and k-constrained shortest paths; SCIP 3.1.0.1 with CPLEX 12.6, one Xeon E3-1290 V2, 16 GB, 3600 s per sequence (pp. 9-10).
- Dual presolving and propagation were switched off, because their gains were outweighed by the larger search frontier the dual-reduction handling causes; frontiers above 2000 nodes or objectives with similarity below 0.8 were solved from scratch (p. 10).
- Result (Table 1, p. 10, which counts a run faster or slower only at a 5% margin against plain SCIP): the best configuration per set, all three heuristics on vertex colouring and weak compression alone on shortest paths, was slower on none of the 47 and 66 sequences, and the authors conclude that plain SCIP solved no instance faster than ReoptSCIP; other ReoptSCIP variants were slower on up to 5 of 47 and 11 of 66 sequences. The compression heuristics made vertex colouring about 1.4 times faster; but the trivial-negation heuristic helped much less inside ReoptSCIP than inside plain SCIP, because the gain of constructing an optimal solution was used up by proving its optimality (paraphrase, pp. 10-11).
- SCIP 3.2 restricted the feature to mixed-binary programs whose feasible region does not grow, and announced an extension to general MIP (G15 §2.1, §9).

**R1. Prior general-MILP reoptimization handles only particular changes or does not scale.** [observed, primary, part]
- **Critics.** Bolusani, Besançon, Gleixner, Berthold, D'Ambrosio, Muñoz, Paat & Thomopulos, Math. Program. Comput. 16:255-266 (2024), DOI 10.1007/s12532-024-00256-w (C7). Paraphrase: research on MILP reoptimization is limited; the two general-MILP works they cite (Ralphs & Güzelsoy 2006; Witzig's 2014 master's thesis) handle only changes in specific parts of the model; most of the literature is application-specific or not scalable enough for practice (p. 256).
- **Link to G7.** Patel (C6) names G7 as the SCIP implementation, focused mainly on objective changes, and Witzig's thesis as its detailed description (paraphrase, arXiv p. 2) [observed].
- **Answered?** No reply found. Patel's prize-winning competition entry reused earlier solutions, branching history (pseudocosts) and automated parameter tuning (C6 abstract) [observed]; the abstract does not mention reusing the search tree, and reading this as a verdict on tree reuse is [inferred].

**R2. A warm start does not shorten the proof.** [observed, primary, part]
- **Critics.** Bertsimas & Stellato, INFORMS J. Comput. 34:2229-2248 (2022), DOI 10.1287/ijoc.2022.1181, arXiv 1907.02206 (C4). Paraphrase: warm starts may fail to help because old solutions are infeasible, because solvers' own heuristics find as good a solution anyway, and because most branch-and-bound time goes into proving optimality, which a warm-started solution does not reduce (citing G7 §4) (arXiv v4 pp. 7-8). Their answer is to learn the optimal strategy offline instead.
- **Scope of the reading.** G7 §4 concluded that reoptimization made SCIP significantly faster on its test sets; the cited observation concerns the trivial-negation solution construction (G7 pp. 10-11). Kept under Contradictions.

**R3. Reusing the tree is an open problem.** [observed, primary, ctx] Dragotto, Clarke, Fisac & Stellato, arXiv 2311.03350 (2023) (C8): the small literature on parametric MIP and reoptimization mostly reuses branch-and-cut tree information (citing G7 among others), and exploiting it raises unsolved challenges (paraphrase).

**Positive reading.** Marcucci & Tedrake, IEEE Trans. Autom. Control 66:2433-2448 (2021), DOI 10.1109/tac.2020.3007688, arXiv 1910.08251 (C5, part) present G7 as showing how presolving, propagation and strong branching can be handled when the previous frontier is reused (paraphrase) [observed].

### 1.7 Presolving (era B, 2015)
Paper: Gamrath, Koch, Martin, Miltenberger & Weninger, Math. Program. Comput. 7:367-398, DOI 10.1007/s12532-015-0083-5 (G6, not read in this run). No direct critique of it was found in the 40 citing sentences or in the open texts below.
- **Certification gap** [observed, primary, part]. Hoen, Oertel, Gleixner & Nordström, CPAIOR 2024, DOI 10.1007/978-3-031-60597-0_20, arXiv 2401.09277 (C29). Paraphrase: solvers are known to return wrong answers; the exact-MIP certificate format VIPR cannot verify dual presolve reductions, which may cut off feasible solutions as long as one optimum survives, so certificates assumed presolve was correct (arXiv v2 p. 2). They then certify dominated-variable reductions, citing G6 and the Gurobi study for the definition (p. 10). [inferred] This limits the use of G6-type dual reductions in verified solving; it was answered by others, for 0-1 ILPs only.
- **Successor designs** [observed, primary, part]. PaPILO (Gleixner, Gottwald & Hoen, INFORMS J. Comput. 35:1329-1341, 2023, DOI 10.1287/ijoc.2022.0171, arXiv 2206.10709, C30) credits G6 for one presolver and claims to be the first solver-independent, parallel and multi-precision presolve library; switching it off in SCIP costs 6% (arXiv v3 pp. 3, 6). Gemander et al., EURO J. Comput. Optim. 8:205-240 (2020), DOI 10.1007/s13675-020-00129-6 (C31) cite G6 as background only. The 2026 COPT-adjacent presolve papers of Dai & Chen (Math. Program. Comput. 18:999-1034, DOI 10.1007/s12532-026-00314-5, C32), Wang, Chen & Dai (arXiv 2607.10767, C33) and Chen et al. (arXiv 2607.04313, C34) cite G6 as background with no critique (part).
- **His own field data** [practice, primary, full]. On SAP supply-network models the probing presolver found few reductions at a high cost on large instances and was switched off or reduced (G13 §9, p. 18).
- **Outside measurement in Gurobi** [observed, primary, part]. Achterberg, Bixby, Gu, Rothberg & Weninger, *Presolve Reductions in Mixed Integer Programming*, INFORMS J. Comput. 32:473-506 (2020), DOI 10.1287/ijoc.2018.0857, read in its 2016 ZIB-Report version as linked from Gurobi's help pages (C47). The report cites G6 three times, for penalty variables, dominated columns and disconnected components (pp. 39, 42, 52). For dominated columns it limits the pairwise search: only variables with an infinite or implied bound count as dominating, the candidates to be dominated are the other variables of one shortest suitable row, and a 32-bit signature of each column's row indices rules out pairs before an explicit column scan (paraphrase, p. 43). The authors report the gain as marginal: 3% of run time on the affected models in the at-least-10-second bracket, about 1% overall (p. 43; Table 26, p. 44). A vendor result, measured on Gurobi 6.5 and Gurobi's own model library (§1.1) by four Gurobi developers and Weninger (Erlangen); [inferred] it measures, in another solver, a reduction for which the report points to G6, and is not a critique of G6.

### 1.8 Structure-driven fix-and-propagate heuristics (era B, 2014-2019)
Papers: Gamrath, Berthold, Heinz & Winkler, Mathematics for Industry 13 (2016), pp. 37-53, DOI 10.1007/978-4-431-55420-2_3 (G17, metadata); Math. Program. Comput. 11:675-702 (2019), DOI 10.1007/s12532-019-00159-1 (G10, content via thesis ch. 7).

**His design choices** [practice, primary, full]. On an infeasible fixing, backtrack one level and forbid that value; if that fails too, stop rather than backtrack further, to save effort; at most 10 backtracks, because repeated backtracking means the structure misses something essential; then solve the LP of the restricted problem, round, and run a quick LNS sub-MIP (thesis pp. 194-196). The clique variant picks the clique with the most unfixed variables and fixes its cheapest variable to 1 (pp. 197-198). The three heuristics found a solution at the start on almost 60% of the MMMC instances, cut time on hard instances by more than 8% and have been SCIP defaults since 5.0 (p. 220).

**F1. Fix-and-propagate cannot recover from early mistakes.** [observed, primary, full]
- **Critics.** Salvagnin, Roberti & Fischetti, Math. Program. Comput. 17:111-139 (2025), DOI 10.1007/s12532-024-00269-5 (C1). Paraphrase: fix-and-propagate (folklore, citing G10 among four sources) cannot undo old wrong turns, since one-level backtracking only catches the latest one, and it depends heavily on variable and value ordering (p. 113). Their fix: interleave a WalkSAT-style repair step after each propagation. A preliminary version placed second in the MIP 2022 Computational Competition and the method gave a small gain inside FICO Xpress (p. 137).
- **The critic is close.** Salvagnin co-authored G5 and G11 and reviewed Gamrath's thesis (G12 front matter) [observed]. [inferred] This is critique from inside the school, and it targets exactly the trade-off the thesis documents: stopping instead of deep backtracking, then handing the partial fixing to LP rounding and an LNS sub-MIP.
- **Answered?** No reply found; by 2024 Gamrath was working on COPT.

**F2. A different family won the LP-free competition.** [observed, primary, part]
- Luteberget & Sartor, *Feasibility Jump*, Math. Program. Comput. 15:365-388 (2023), DOI 10.1007/s12532-023-00234-8 (C2). The MIP 2022 Computational Competition asked for LP-free heuristics; their Lagrangian local search won first place and became an Xpress 9.0 default (p. 365). They class G10 with the propagation methods, ordering fixings by clique table or variable-bound graph (p. 366), and list structure-exploiting heuristics such as G10 as a direction for their own problem-agnostic method (p. 386).
- [inferred] Neither C1 nor C2 ran SCIP's structure-driven heuristics as a baseline, so no head-to-head result exists.

**F3. Uptake.** Mexi, Besançon, Bolusani, Chmiela, Hoen & Gleixner, *Scylla*, Lecture Notes in Operations Research, pp. 65-72 (2025), DOI 10.1007/978-3-031-58405-3_9, arXiv 2307.03466 (C3, part) use fix-and-propagate, citing G10, as a proven building block (arXiv v2 §2.3).

### 1.9 SCIP-Jack, Steiner tree problems (era B, 2014-2017)
Paper: Gamrath, Koch, Maher, Rehfeldt & Shinano, Math. Program. Comput. 9:231-296 (2017), DOI 10.1007/s12532-016-0114-x (G8, not read). The authors are listed alphabetically, so his share is unknown [inferred]. Later versions are by Rehfeldt and Koch.
- **S1. Reporting and memory** [observed, primary, ctx]. Leitner, Ljubić, Luipersbeck & Sinnl, INFORMS J. Comput. 30:402-420 (2018), DOI 10.1287/ijoc.2017.0788 (C27) took SCIP-Jack's published results (cited as Gamrath et al. 2015) for two instances instead of rerunning it, and noted that time to the best upper bound was not reported and that instance hiv-1 exceeded 48 GB of memory, against their own 1 h and 16 GB limits (paraphrase).
- **S2. Dynamic programming wins on few-terminal and industrial classes** [observed, primary]. Iwata & Shigemura, AAAI 33:1520-1527 (2019), DOI 10.1609/aaai.v33i01.33011520 (C25, ctx and abs): their pruned DP beat SCIP-Jack on the VLSI and group sets from industrial applications, SCIP-Jack won on the geometric Rectilinear and Vienna sets, and the abstract calls the DP competitive with branch-and-cut. Fichte, Hecher & Schidler, ICTAI 2020, pp. 293-300, DOI 10.1109/ictai50040.2020.00054, arXiv 2011.04593 (C26, part): SCIP-Jack 6.0.2 solved the most instances overall, their DS-based solver 237 fewer and Pruned 39 fewer still; but both solved more vlsi instances than SCIP-Jack, Pruned also more group instances, while SCIP-Jack solved about 40 and 80 more rectilinear and random instances; with few terminals the DS solver was usually much faster (paraphrase, arXiv pp. 16-17). Their Table 2 also appears to show a large gap on the PACE 2018 set, but its extracted layout was garbled, so no figure from it is used here.
- **Answered?** By the later SCIP-Jack team, through new reductions: Rehfeldt, Koch & Maher, Networks 73:206-233 (2019), DOI 10.1002/net.21857 (C28, ctx) report all eight ACTMOD instances solved at least three times faster than by any DIMACS Challenge group. [inferred] That implies the 2014 entry was not the fastest there.
- **Era.** DIMACS Challenge 2014 and PACE 2018; the MPC paper's title names parallelization extensions (G8).

### 1.10 MIPLIB 2017 (era B, 2016-2021)
Paper: Gleixner, Hendel, Gamrath et al., Math. Program. Comput. 13:443-490 (2021), DOI 10.1007/s12532-020-00194-3 (G14, part). He is third author; the 13 authors after the first three are in alphabetical order, so the first three places presumably reflect contribution [inferred from the author list]. Selected from 5721 instances by solving MIPs that encode diversity and balancedness (abstract, p. 443); large homogeneous submissions were thinned out (§5).
- **M1. Too heterogeneous and too small for machine learning** [observed, primary, ctx]. Qian & Morris, arXiv 2506.01728 (2025) (C36): MIPLIB has too few samples and too much variation in size and structure to train deep models. Cai, Huang & Dilkina, FAIA (ECAI 2024), DOI 10.3233/FAIA240768 (C37): they avoided heterogeneous sets such as MIPLIB because training on mixed distributions was hard. Maudet & Danoy, arXiv 2507.11063 (2025) (C40): ML-enhanced techniques evaluated on MIPLIB 2017 have often given mixed results. Huang et al., arXiv 2406.06954 (2024) (C41) build a distributional MIPLIB; their citing sentence only describes MIPLIB's heterogeneity, so reading their library as a reply is [inferred]. (All paraphrase.)
- **M2. No natural-language descriptions** [observed, primary, ctx]. AhmadiTeshnizi et al., *OptiMUS-0.3*, arXiv 2407.19633 (2024) (C38); Li et al., arXiv 2602.10450 (2026) (C39) build MIPLIB-NL from MIPLIB 2017 for that reason.
- **M3. Numerics labels partly reflect solver disagreement** [observed, primary, ctx]. Hoen & Gleixner, LNCS pp. 35-50 (2025), DOI 10.1007/978-3-031-95976-9_3 (C35): 193 collection instances carry the numerics tag, partly because solvers returned inconsistent results during compilation (paraphrase).
- **Answered?** Not by the authors. [inferred] M1 attacks the stated design goal (diversity for solver benchmarking), not an error in executing it.

### 1.11 SAP supply-network planning (era B, 2010-2016)
Paper: Gamrath, Gleixner, Koch, Miltenberger, Kniasew, Schlögel, Martin & Weninger, J. Comput. Math. 37:866-888, DOI 10.4208/jcm.1905-m2019-0055 (G13), read in the ZIB preprint (§9-10).
- [practice, primary, full] From SCIP 1.2.0 to 3.1.0 solution quality rose release by release, and in the end every instance but one got a solution within the tight time limits; the failure was an LP with more than 5 million variables and constraints (p. 17). Gains came partly from customized parameters: probing reduced or off, heuristics more aggressive, focus on solutions over proofs (p. 18).
- **Critique found:** none. Follow-ups use it (Yıldız et al. C11 p. 2 take from G6 that 34 of 41 SCM instances split into independent subproblems; Halbig, Göß & Weninger, J. Heuristics 31:36, 2025, DOI 10.1007/s10732-025-09572-3, C43, part, build decomposition heuristics on the same SAP data).

### 1.12 COPT (era D, since 2020)
- **No public critique of his COPT work was found.** COPT is closed code. His MIP Workshop 2024 talk abstract names new presolve reductions from precedence graphs, symmetry relations and improved probing, each with computational results (G19, abs); no slides, video or Q&A were checked.
- One WebSearch for public criticism of COPT benchmark claims returned nothing naming COPT. A FICO blog post on benchmark abuse it surfaced (Oliver Bastert, 15 November 2018, read via WebFetch, C44) names no competitor and does not mention COPT.

---

## 2. Judgements shown wrong or revised: dated events

**E1. 2009-2010, a generic branch-and-price solver inside SCIP.** *Situation, as the 2010 paper put it:* branch-and-price applications were almost all ad hoc and needed expert knowledge, while branch-and-cut had generic implementations; of the generic decomposition codes (BaPCod, DIP, G12) only DIP was public (paraphrase, G1 §1). *Options:* a problem-specific code; another stand-alone generic framework; or a generic layer added to an existing MIP solver. *What he did (with Lübbecke):* the third option, GCG 0.7 as SCIP plugins with two synchronized SCIP instances, so that it would gain from every improvement of SCIP itself; the structure was read from a file (G1 §1, §3.1). The paper predicted a public generic implementation needing little user interaction within months rather than years (paraphrase, G1 §1). *What came of it:* strong results on bin packing (all 540 instances in under 90 minutes), RAP (56 of 70 solved against SCIP's 5) and p-median (G1 §4); a GCG 1.0 talk at INFORMS 2012 (G18), the release date not checked; then a decade of critiques that detection and generic pricing limit it (1.1). *His later explanation:* none found; the 2010 paper had already named both limits and doubted full automatism (G1 §1, §3.7, §5) [practice + stated].

**E2. 2014-2015, tree-reuse reoptimization.** *Situation:* sequences of similar MIPs from column generation and applications. *Options:* restart from scratch, pass only the last solution, or rebuild the old search frontier. *What he did (with Hiller and Witzig):* rebuilt the frontier, compressed it heuristically, and switched off dual reductions in tests (G7 pp. 9-10). *What came of it:* faster on two applications; shipped for mixed-binary programs in SCIP 3.2 with a promise to extend it to general MIP (G15 §9); in 2022-2024 others read the line as narrow or non-scalable (1.6). *Later explanation:* none found. Whether the general-MIP extension happened was not checked; the SCIP 7.0 report text has no match for reoptimization (G16, searched).

**E3. 2015, branching on multi-aggregations.** *Situation:* presolve's multi-aggregations remove variables that encode decisions. *What he did:* added their disjunctions to full strong branching. *What came of it:* no benefit on general MIP, clear gains on scheduling (1.4). *His explanation (thesis 2020):* the rest of the solver does not yet handle general disjunctions well; detect the structure and switch the rule on there only (p. 186) [stated].

**E4. 2017-2020, correcting a supervised student's result.** *Situation:* Schubert's 2017 master's thesis on multi-level lookahead branching reported its benefit against full strong branching. *What he did:* in his own thesis he re-ran the comparison and corrected the figures: the master's thesis had scored the reference full-strong-branching run with an inferior method, which overstated lookahead's gain (paraphrase, thesis p. 77); he also showed how the dual-bound score used there can postpone the best branching decision again and again (pp. 91-92). *What came of it:* a smaller but real effect, a sceptical verdict on hybrid use (p. 119), and the rule in SCIP 7.0 as an option for small trees [practice + stated]. A retracted claim, by the supervisor.

**E5. 2019-2020, cloud branching versus its cost.** *Situation:* dual degeneracy is common (G11). *Options:* sample a cloud of LP optima at every node, or use cheap degeneracy measures. *What he did:* both; the cloud version won on full strong branching, the cheap one became the default (1.5). *Explanation:* sampling was too slow for hybrid branching with current methods (thesis p. 166) [stated].

**E6. 2014-2019, one-level backtracking in fix-and-propagate.** *Situation:* a dive guided by a global structure can go wrong early. *Options:* deep backtracking, repair, or stop and hand over to an LP and LNS sub-MIP. *What he did:* stop after a second failure, at most 10 backtracks, then LP rounding and a quick sub-MIP (thesis pp. 194-196). *What came of it:* SCIP default since 5.0; in 2024 Salvagnin, Roberti and Fischetti named the inability to fix old mistakes as the weakness of fix-and-propagate and added repair (1.8). *Explanation:* effort control (thesis p. 194) [stated].

**E7. 2014-2020, SCIP-Jack after the DIMACS Challenge.** The 2014 entry was improved by new reductions after the challenge (C28, ctx), and dynamic-programming solvers later beat SCIP-Jack on few-terminal and industrial classes (C25, C26). Gamrath's own part after 2017 is not documented [inferred from authorship].

**E8. 2013, Gamrath as internal critic of cloud branching.** Berthold & Salvagnin thanked Gerald Gamrath and four anonymous reviewers for constructive criticism of *Cloud Branching* (CPAIOR 2013, C45, ctx) [observed]. Six years later he co-authored its extension and found the cloud too expensive for hybrid branching (E5).

---

## 3. Recurring blind spots across eras [inferred unless tagged]
1. **Gains concentrate on structured subclasses.** Multi-aggregated branching pays on scheduling only (1.4), GCG on known block structure (1.1), the SAP work on one model family with tuned parameters (1.11). His own texts say so [stated]; the critics' point is that general detection is the bottleneck.
2. **Evaluation inside one solver family.** Nearly every result is SCIP against SCIP; rivals evaluate across CPLEX, Xpress, SAS and DP codes (C9, C11, C25, C26), where the picture is more mixed.
3. **Dual reductions versus reuse and proof.** The presolve line relies on dual reductions; the reoptimization line switched them off (1.6); exact-MIP certificates could not cover them until 2024 (1.7).
4. **Reporting gaps others had to work around.** Time to the best bound and memory in SCIP-Jack (C27); two applications for reoptimization (1.6); every second p-median instance left out in 2010 to save effort (G1 §4.1) [practice].
5. **Since 2020 nothing is open to outside checking.** COPT is closed, so outside critics can test none of his recent work (1.12).
6. **Critique from inside the network.** Most named critics are co-authors or successors (Salvagnin, the GCG group, Gleixner's group); outside critics are mainly the ML-for-branching community, Steiner-tree DP authors and decomposition rivals.

## 4. Gamrath as critic (how he engages)
- **Of measurement practice.** Tree size as reported can mislead for rules with side effects; his thought experiment of a super-strong branching that solves child sub-MIPs would solve every instance at the root (paraphrase, thesis pp. 51-52). Hence the fair node number (G9).
- **Of his own and his student's results.** Corrected the overstated lookahead gain (E4); printed negative averages (1.4, 1.5); named limits of GCG before anyone else did (1.1).
- **Of colleagues' work, internally.** Acknowledged for criticism of *Cloud Branching* (E8).
- **No published reply to an outside critic was found.** His habit, as the record shows it, is to pre-empt in conclusions and outlooks, not to answer afterwards.

## 5. Map onto the seven layers (framework §一)
| Layer | What the critique evidence adds |
|---|---|
| 1 Taste | Generic, inside-the-solver, default-on methods; critics accept the taste but dispute its reach (GCG detection, structure-specific gains). |
| 2 Problem choice | Weak spots of SCIP and SAP's models; MIPLIB 2017 chosen for diversity, which ML critics find unsuitable for training. |
| 3 Idea generation | Reuse what the search computed (propagation in strong branching, tree reuse, global structures); critics show where reuse fails (proof time, early fixing mistakes). |
| 4 Execution | Single-solver experiments with shifted geometric means; critics flag missing time-to-bound and memory figures and narrow application sets. |
| 5 Result judgement | Negative averages printed and a student's overestimate corrected; no claim of his found refuted by others. |
| 6 Expression | Limits stated in conclusions and outlooks, sometimes as promises (general-MIP reoptimization) whose fate is unchecked. |
| 7 Organization | Critique circulates in a small network (reviewer, co-authors, successor groups); no public debate found. |

---

## Contradictions (kept, not reconciled)
1. **Novelty of clique-ordered fixing.** Salvagnin, Roberti and Fischetti call their clique-cover variable rankings, to their knowledge, novel (C1 p. 119). Luteberget and Sartor describe G10 as ordering fixings by clique-table information (C2 p. 366), and the thesis has a clique-driven fixing rule (pp. 197-198). The mechanics differ (a precomputed cover against dynamic choice of the largest clique).
2. **What G7 §4 shows.** Bertsimas and Stellato cite it for warm starts failing to shorten the proof (C4 pp. 7-8); G7 §4 concludes that reoptimization made SCIP significantly faster on its sets, with the best configuration per set slower on no sequence at its 5% margin and other variants slower on a few (pp. 10-11). Both readings rest on the same section.
3. **What G7 handles.** Marcucci and Tedrake say G7 shows how presolving, propagation and strong branching are handled under frontier reuse (C5); G7 switched dual presolving and propagation off in its experiments (p. 10).
4. **How good GCG's detectors are.** Better on most fiber perturbations but failing on p2756 (C10); at the root more than twice as slow as the data-driven framework (default and Full settings) with roughly twice its timeout rate, yet with fewer solver errors (0-1 against 5-6 per run), equal root bounds in almost half the instances and better ones in about 10% (C9 pp. 174-175); able to beat CPLEX on some general MIPLIB models with mixed averages (C13 via C9).
5. **Status of strong branching.** He calls full strong branching the gold standard for small trees (thesis p. 118) and spent two chapters strengthening it; Scavuzzo et al. found strong-branching scores in most cases non-discriminative in their analysis (C21, ctx) and Shah, Dey and Molinaro prove such rules non-monotone (C23 abstract).
6. **Who wins on Steiner trees.** SCIP-Jack solves the most instances overall (C26 pp. 16-17); DP solvers win on few-terminal, VLSI and group sets (C25, C26).
7. **Dual reductions.** Central to the presolve line (G6, credited for dominated columns by C29) and switched off in the reoptimization line (G7 p. 10).
8. **Generic pricing.** Called most probably uncompetitive (C12, ctx), while generic GCG beat plain SCIP on structured sets and a custom knapsack pricer cut GCG's own time by more than 60% (G1 §4.1).
9. **MIPLIB 2017's diversity.** A design goal for solver benchmarking (G14 p. 443) and an obstacle for training learned components (C36, C37).

## Gaps (what I could not find or read)
- **Gurobi presolve study** (C47): read in part in the 2016 ZIB-Report 16-44 that Gurobi hosts (§6.2, §6.4, §7.3); the closed journal version was not compared with it, though its Crossref reference list includes G6. The three citations of G6 recorded by the team's Rothberg card c04 are confirmed in the report (pp. 39, 42, 52).
- **Full texts behind closed access or bot walls, used as ctx only:** Rambau & Schwarz (C12), Leitner et al. (C27), Iwata & Shigemura (C25; the AAAI PDF returned HTML), Basso, Ceselli & Tettamanzi (C10; HAL returned HTML), Hansknecht et al. (C17), Kruber et al. (C14, not read at all).
- **His own papers not read in this run** (content taken from the thesis): G3-G6, G8-G11; G6 and G8 have no thesis chapter, so their reception was checked only through citing sentences.
- **An unverified rival-school lead:** an Inria Project-Team EDGE activity report (Sadykov, Pessoa, Detienne, Vanderbeck and others; Semantic Scholar corpus id 268282827, no year) says generic branch-cut-and-price with MIP subproblems is rarely competitive with branch-and-cut (ctx). No year or URL could be verified (one WebSearch failed), so it is not used as evidence.
- **Not read:** Clautiaux & Ljubić's 2024 EJOR survey (may assess GCG and presolve progress); Ljubić's Steiner-tree survey (Networks 2021); the final version of Pajor, Uchoa & Werneck (MPC 2018; the 2014 arXiv version has no SCIP-Jack comparison); Sousa, Anjos & Le Digabel (Discrete Optim. 2021), which cites G4; Cheung, Gleixner & Steffy (IPCO 2017), which cites G5.
- **Fate of the SCIP 3.2 promise** to extend reoptimization to general MIP: not checked beyond a text search of the SCIP 7.0 report.
- **His role in the DIMACS 2014 Challenge** (his homepage lists a talk on its competition results) was not established.
- **COPT:** no public critique, no talk slides or video checked, no independent evaluation of his COPT presolve.
- **Public reviews:** none exist for these venues (MPC, EJCO, CPAIOR, SEA reviews are not public); no rejected paper of his was found.
- **Unidentified record:** Semantic Scholar lists *On the Future of Computational Discrete Optimization Research* (with Bergman, Cardonha and others) under his name, with no venue or year.
- **No replies:** no talk, paper or note in which he answers an outside critic was found.

## Differences from the prior
- **Deepened** (practice 1, ideas become plugins judged under defaults): the defaults are documented, with SCIP versions (SB with propagation in 3.1, fix-and-propagate in 5.0, degeneracy-aware hybrid in 7.0; thesis pp. 76, 166, 220), and so are the cases where he reported no default benefit (multi-aggregations, lookahead, cloud sampling; thesis pp. 118-119, 166, 185-186).
- **Deepened and qualified** (practice 2, reuse what the search computed): the reuse line has documented limits: dual reductions off, frontier caps, and others reading the proof cost as unsolved (G7 pp. 10-11; C4, C7, C8).
- **Overturned in part** (practice 3, generic over problem-specific): in his own 2010 paper he expected tailored methods to win and showed a tailored pricer more than 60% faster (G1 §3.7, §4.1); his later gains were class-specific by his own account (thesis p. 186). Critics call automatic decomposition the main obstacle (C9 p. 159).
- **Deepened** (practice 4, careful evaluation): the fair node number is also a critique of others' measurement (thesis pp. 51-52), now used by ML and theory authors (C20-C23); he corrected his student's weak-baseline result (thesis p. 77). New: critics found reporting gaps (C27).
- **Deepened** (practice 5, infrastructure): MIPLIB 2017 is criticized by ML authors for heterogeneity and small size (C36-C41) and its numerics tags partly reflect solver disagreement (C35).
- **Deepened** (most sure 2): the diploma thesis is *Generic Branch-Cut-and-Price*, TU Berlin, 16 March 2010, under PD Dr. M. Lübbecke (title page, G2).
- **Confirmed and dated** (unsure 1): PhD thesis *Enhanced predictions and structure exploitation in branch-and-bound*, TU Berlin 2020, DOI 10.14279/depositonce-10710; supervision by Grötschel, then Koch; reviewers Koch and Salvagnin; defence 20 March 2020 (G12 front matter, DataCite).
- **Confirmed** (unsure 2): I²DAMO from October 2019 heading SCIP 7.0, COPT from February 2020 (G18); first author of the SCIP 3.2 and 7.0 reports (G15, G16).
- **Confirmed** (unsure 3): he is first author of the dual-degeneracy study with Berthold and Salvagnin (G11); the reoptimization paper is his with Hiller and Witzig, with Witzig's 2014 master's thesis as its detailed source (C6).
- **New:** the closest critic of his heuristics (Salvagnin, F1) was his thesis reviewer and co-author; critique of his work mostly arrives as succession from his own network (section 3, item 6).
- **New:** his self-critical measurements (G9, G11) became the main citations in the ML community's case against strong-branching imitation (1.2).

## Sources
Reading depth after each entry. All identifiers were checked in this run with Crossref, DataCite or the arXiv API unless marked otherwise.

**His own (primary)**
- G1. Gamrath, G., Lübbecke, M. E. *Experiments with a Generic Dantzig-Wolfe Decomposition for Integer Programs*. SEA 2010, LNCS 6049, pp. 239-252. DOI 10.1007/978-3-642-13193-6_21. Read in full: preprint https://optimization-online.org/2010/03/2556/. primary
- G2. Gamrath, G. *Generic Branch-Cut-and-Price*. Diplomarbeit, TU Berlin, 16 March 2010; listed on his homepage (G18) and in Semantic Scholar. Title page only, read in a copy fetched by this workflow. primary
- G3. Gamrath, G. *Improving Strong Branching by Propagation*. CPAIOR 2013, LNCS 7874, pp. 347-354. DOI 10.1007/978-3-642-38171-3_25. Metadata only. primary
- G4. Gamrath, G. *Improving strong branching by domain propagation*. EURO J. Comput. Optim. 2:99-122 (2014). DOI 10.1007/s13675-014-0021-8. Content via G12 ch. 3. primary
- G5. Gamrath, G., Melchiori, A., Berthold, T., Gleixner, A. M., Salvagnin, D. *Branching on Multi-aggregated Variables*. CPAIOR 2015, LNCS 9075, pp. 141-156. DOI 10.1007/978-3-319-18008-3_10. Content via G12 ch. 6. primary
- G6. Gamrath, G., Koch, T., Martin, A., Miltenberger, M., Weninger, D. *Progress in presolving for mixed integer programming*. Math. Program. Comput. 7:367-398 (2015). DOI 10.1007/s12532-015-0083-5. Not read. primary
- G7. Gamrath, G., Hiller, B., Witzig, J. *Reoptimization Techniques for MIP Solvers*. SEA 2015, LNCS 9125, pp. 181-192. DOI 10.1007/978-3-319-20086-6_14. Read §4-5: preprint https://optimization-online.org/2015/05/4898/. primary
- G8. Gamrath, G., Koch, T., Maher, S. J., Rehfeldt, D., Shinano, Y. *SCIP-Jack: a solver for STP and variants with parallelization extensions*. Math. Program. Comput. 9:231-296 (2017). DOI 10.1007/s12532-016-0114-x. Not read. primary
- G9. Gamrath, G., Schubert, C. *Measuring the Impact of Branching Rules for Mixed-Integer Programming*. Operations Research Proceedings 2017 (2018), pp. 165-170. DOI 10.1007/978-3-319-89920-6_23. Content via G12 ch. 2. primary
- G10. Gamrath, G., Berthold, T., Heinz, S., Winkler, M. *Structure-driven fix-and-propagate heuristics for mixed integer programming*. Math. Program. Comput. 11:675-702 (2019). DOI 10.1007/s12532-019-00159-1. Content via G12 ch. 7. primary
- G11. Gamrath, G., Berthold, T., Salvagnin, D. *An exploratory computational analysis of dual degeneracy in mixed-integer programming*. EURO J. Comput. Optim. 8:241-261 (2020). DOI 10.1007/s13675-020-00130-z. Content via G12 ch. 5. primary
- G12. Gamrath, G. *Enhanced predictions and structure exploitation in branch-and-bound*. PhD thesis, TU Berlin, 2020. DOI 10.14279/depositonce-10710 (DataCite). Read in part: front matter, §2.2, §2.4, §3.5, ch. 4 intro, §4.5.1, §4.8, §5.6, §6.5, §7.4-7.5, §7.9. primary
- G13. Gamrath, G., Gleixner, A., Koch, T., Miltenberger, M., Kniasew, D., Schlögel, D., Martin, A., Weninger, D. *Tackling Industrial-Scale Supply Chain Problems by Mixed-Integer Programming*. J. Comput. Math. 37:866-888. DOI 10.4208/jcm.1905-m2019-0055. Read §9-10: preprint https://optimization-online.org/2016/11/5741/. primary
- G14. Gleixner, A., Hendel, G., Gamrath, G., Achterberg, T., et al. *MIPLIB 2017: data-driven compilation of the 6th mixed-integer programming library*. Math. Program. Comput. 13:443-490 (2021). DOI 10.1007/s12532-020-00194-3. Read in part (abstract, Table 1, §5). primary
- G15. Gamrath, G., Fischer, T., Gally, T., Gleixner, A. M., et al. *The SCIP Optimization Suite 3.2*. ZIB-Report 15-60, Feb 2016; https://optimization-online.org/2016/03/5360/. Read §2.1 and §9. primary
- G16. Gamrath, G., Anderson, D., Bestuzheva, K., et al. *The SCIP Optimization Suite 7.0*. ZIB-Report 20-10, Mar 2020; https://optimization-online.org/2020/03/7705/. Text searched only. primary
- G17. Gamrath, G., Berthold, T., Heinz, S., Winkler, M. *Structure-Based Primal Heuristics for Mixed Integer Programming*. In: Optimization in the Real World, Mathematics for Industry 13 (2016), pp. 37-53. DOI 10.1007/978-4-431-55420-2_3. Metadata only. primary
- G18. Gamrath, G. Homepage, https://www.zib.de/userpage/gamrath/ (copy saved by this workflow, 2026-12-05; last update 28.11.2020). Read. primary
- G19. Mixed Integer Programming Workshop 2024, program page with the abstract of *New Presolving Techniques in the Cardinal Optimizer*, https://www.mixedinteger.org/2024/ (copy saved by this workflow, 2026-12-05). Read. primary
- G20. Berthold, T., Gamrath, G., Salvagnin, D. *Exploiting Dual Degeneracy in Branching*. ZIB-Report 19-17 (2019), https://opus4.kobv.de/opus4-zib/files/7302/ZR-19-17.pdf (OpenAlex record; file behind a bot challenge). Metadata only; not counted among the 65 sources consulted. primary

**By others**
- C1. Salvagnin, D., Roberti, R., Fischetti, M. *A fix-propagate-repair heuristic for mixed integer programming*. Math. Program. Comput. 17:111-139 (2025). DOI 10.1007/s12532-024-00269-5. Full. primary
- C2. Luteberget, B., Sartor, G. *Feasibility Jump: an LP-free Lagrangian MIP heuristic*. Math. Program. Comput. 15:365-388 (2023). DOI 10.1007/s12532-023-00234-8. Part. primary
- C3. Mexi, G., Besançon, M., Bolusani, S., Chmiela, A., Hoen, A., Gleixner, A. *Scylla: A Matrix-Free Fix-Propagate-and-Project Heuristic for Mixed-Integer Optimization*. LNOR (2025), pp. 65-72. DOI 10.1007/978-3-031-58405-3_9; arXiv 2307.03466. Part. primary
- C4. Bertsimas, D., Stellato, B. *Online Mixed-Integer Optimization in Milliseconds*. INFORMS J. Comput. 34:2229-2248 (2022). DOI 10.1287/ijoc.2022.1181; arXiv 1907.02206. Part (v4 pp. 7-8). primary
- C5. Marcucci, T., Tedrake, R. *Warm Start of Mixed-Integer Programs for Model Predictive Control of Hybrid Systems*. IEEE Trans. Autom. Control 66:2433-2448 (2021). DOI 10.1109/tac.2020.3007688; arXiv 1910.08251. Part. primary
- C6. Patel, K. K. *Progressively strengthening and tuning MIP solvers for reoptimization*. Math. Program. Comput. 16:267-295 (2024). DOI 10.1007/s12532-024-00253-z; arXiv 2308.08986. Part. primary
- C7. Bolusani, S., Besançon, M., Gleixner, A., Berthold, T., D'Ambrosio, C., Muñoz, G., Paat, J., Thomopulos, D. *The MIP Workshop 2023 Computational Competition on reoptimization*. Math. Program. Comput. 16:255-266 (2024). DOI 10.1007/s12532-024-00256-w. Part. primary
- C8. Dragotto, G., Clarke, S., Fisac, J. F., Stellato, B. *Differentiable Cutting-plane Layers for Mixed-integer Linear Optimization*. arXiv 2311.03350 (2023). ctx. primary
- C9. Basso, S., Ceselli, A. *A data driven Dantzig-Wolfe decomposition framework*. Math. Program. Comput. 15:153-194 (2023). DOI 10.1007/s12532-022-00230-4. Part (pp. 154-159, 170-176). primary
- C10. Basso, S., Ceselli, A., Tettamanzi, A. *Random sampling and machine learning to understand good decompositions*. Ann. Oper. Res. 284:501-526 (2020). DOI 10.1007/s10479-018-3067-9. ctx. primary
- C11. Yıldız, B., Boland, N., Savelsbergh, M. *Decomposition Branching for Mixed Integer Programming*. Oper. Res. 70:1854-1872 (2022). DOI 10.1287/opre.2021.2210. Part (preprint pp. 1-4, 16). primary
- C12. Rambau, J., Schwarz, C. *Solving a vehicle routing problem with resource conflicts and makespan objective with an application in car body manufacturing*. Optim. Methods Softw. 29:353-375 (2014). DOI 10.1080/10556788.2013.768993. ctx + abs. primary
- C13. Bergner, M., Caprara, A., Ceselli, A., Furini, F., Lübbecke, M. E., Malaguti, E., Traversi, E. *Automatic Dantzig-Wolfe reformulation of mixed integer programs*. Math. Program. 149:391-424 (2015). DOI 10.1007/s10107-014-0761-5. ctx; result as summarized in C9. secondary
- C14. Kruber, M., Lübbecke, M. E., Parmentier, A. *Learning When to Use a Decomposition*. CPAIOR 2017, LNCS 10335, pp. 202-210. DOI 10.1007/978-3-319-59776-8_16. Not read; described in C9. secondary
- C15. Khaniyev, T., Elhedhli, S., Erenay, F. S. *Structure Detection in Mixed-Integer Programs*. INFORMS J. Comput. 30:570-587 (2018). DOI 10.1287/ijoc.2017.0797. abs. primary
- C16. Wang, J., Ralphs, T. *Computational Experience with Hypergraph-Based Methods for Automatic Decomposition in Discrete Optimization*. CPAIOR 2013, LNCS 7874, pp. 394-402. DOI 10.1007/978-3-642-38171-3_31. ctx. primary
- C17. Hansknecht, C., Joormann, I., Korn, B., Morscheck, F., Stiller, S. *Feeder routing for air-to-air refueling operations*. EJOR 304:779-796 (2023). DOI 10.1016/j.ejor.2022.04.016. ctx. primary
- C18. Lübbecke, M. E., Maher, S. J., Witt, J. T. *Avoiding redundant columns by adding classical Benders cuts to column generation subproblems*. Discrete Optim. 39:100626 (2021). DOI 10.1016/j.disopt.2021.100626. ctx. primary
- C19. Pessoa, A., Sadykov, R., Uchoa, E., Vanderbeck, F. *A generic exact solver for vehicle routing and related problems*. Math. Program. 183:483-523 (2020). DOI 10.1007/s10107-020-01523-z. Searched (author's copy). primary
- C20. Scavuzzo, L., Aardal, K., Lodi, A., Yorke-Smith, N. *Machine learning augmented branch and bound for mixed integer linear programming*. Math. Program. 217:123-166 (online 2024). DOI 10.1007/s10107-024-02130-y. Part (p. 141). primary
- C21. Scavuzzo, L., Chen, F. Y., Chételat, D., Gasse, M., Lodi, A., Yorke-Smith, N., Aardal, K. *Learning to Branch with Tree MDPs*. NeurIPS 35 (2022), pp. 18514-18526. DOI 10.52202/068431-1345; arXiv 2205.11107. ctx. primary
- C22. González-Rodríguez, B., Gómez-Casares, I., Ghaddar, B., González-Díaz, J., Pateiro-López, B. *Learning in Reformulation-Linearization Technique-Based Spatial Branching: Limitations of Strong Branching Imitation*. INFORMS J. Comput. 38:1490-1502 (2026). DOI 10.1287/ijoc.2024.0775; arXiv 2406.03626. Part (v1 pp. 2-3, 13). primary
- C23. Shah, P., Dey, S. S., Molinaro, M. *Non-Monotonicity of Branching Rules with Respect to Linear Relaxations*. INFORMS J. Comput. 38:53-66 (2026). DOI 10.1287/ijoc.2024.0709; arXiv 2402.05213. Part (abstract, v1 p. 9). primary
- C24. Feng, S., Yang, Y. *SORREL: Suboptimal-Demonstration-Guided Reinforcement Learning for Learning to Branch*. AAAI 39:11212-11220 (2025). DOI 10.1609/aaai.v39i11.33219; arXiv 2412.15534. ctx. primary
- C25. Iwata, Y., Shigemura, T. *Separator-Based Pruned Dynamic Programming for Steiner Tree*. AAAI 33:1520-1527 (2019). DOI 10.1609/aaai.v33i01.33011520. ctx + abs. primary
- C26. Fichte, J. K., Hecher, M., Schidler, A. *Solving the Steiner Tree Problem with few Terminals*. ICTAI 2020, pp. 293-300. DOI 10.1109/ictai50040.2020.00054; arXiv 2011.04593. Part (pp. 16-20). primary
- C27. Leitner, M., Ljubić, I., Luipersbeck, M., Sinnl, M. *A Dual Ascent-Based Branch-and-Bound Framework for the Prize-Collecting Steiner Tree and Related Problems*. INFORMS J. Comput. 30:402-420 (2018). DOI 10.1287/ijoc.2017.0788. ctx. primary
- C28. Rehfeldt, D., Koch, T., Maher, S. J. *Reduction techniques for the prize collecting Steiner tree problem and the maximum-weight connected subgraph problem*. Networks 73:206-233 (2019). DOI 10.1002/net.21857. ctx. primary
- C29. Hoen, A., Oertel, A., Gleixner, A., Nordström, J. *Certifying MIP-Based Presolve Reductions for 0-1 Integer Linear Programs*. CPAIOR 2024, LNCS, pp. 310-328. DOI 10.1007/978-3-031-60597-0_20; arXiv 2401.09277. Part (v2 pp. 2, 10). primary
- C30. Gleixner, A., Gottwald, L., Hoen, A. *PaPILO: A Parallel Presolving Library for Integer and Linear Optimization with Multiprecision Support*. INFORMS J. Comput. 35:1329-1341 (2023). DOI 10.1287/ijoc.2022.0171; arXiv 2206.10709. Part (v3 pp. 3, 6). primary
- C31. Gemander, P., Chen, W.-K., Weninger, D., Gottwald, L., Gleixner, A., Martin, A. *Two-row and two-column mixed-integer presolve using hashing-based pairing methods*. EURO J. Comput. Optim. 8:205-240 (2020). DOI 10.1007/s13675-020-00129-6. Part. primary
- C32. Dai, Y., Chen, C. *Serial and parallel two-column probing for mixed-integer programming*. Math. Program. Comput. 18:999-1034 (2026). DOI 10.1007/s12532-026-00314-5 (from the PDF). Part. primary
- C33. Wang, Z.-W., Chen, W.-K., Dai, Y.-H. *Enhancing Presolve in Mixed Integer Programming by Combining Probing and Dual Fixing*. arXiv 2607.10767 (2026). Part. primary
- C34. Chen, W.-K., Li, C.-L., Wang, Z.-W., Dai, Y.-H., et al. *Exploiting Variable Implications in Presolve for Mixed Integer Programming*. arXiv 2607.04313 (2026). Part. primary
- C35. Hoen, A., Gleixner, A. *Analyzing the Numerical Correctness of Branch-and-Bound Decisions for Mixed-Integer Programming*. LNCS (2025), pp. 35-50. DOI 10.1007/978-3-031-95976-9_3. ctx. primary
- C36. Qian, C., Morris, C. *Principled Data Augmentation for Learning to Solve Quadratic Programming Problems*. arXiv 2506.01728 (2025). ctx. primary
- C37. Cai, J., Huang, T., Dilkina, B. *Learning Backdoors for Mixed Integer Linear Programs with Contrastive Learning*. FAIA (ECAI 2024). DOI 10.3233/FAIA240768. ctx. primary
- C38. AhmadiTeshnizi, A., Gao, W., Brunborg, H., Talaei, S., et al. *OptiMUS-0.3: Using Large Language Models to Model and Solve Optimization Problems at Scale*. arXiv 2407.19633 (2024). ctx. primary
- C39. Li, Z., Lu, H., Wei, T., Chen, Y., et al. *Constructing Industrial-Scale Optimization Modeling Benchmark*. arXiv 2602.10450 (2026). ctx. primary
- C40. Maudet, G., Danoy, G. *A Distance Metric for Mixed Integer Programming Instances*. arXiv 2507.11063 (2025). ctx. primary
- C41. Huang, W., Huang, T., Ferber, A. M., Dilkina, B. *Distributional MIPLIB: a Multi-Domain Library for Advancing ML-Guided MILP Methods*. arXiv 2406.06954 (2024). ctx. primary
- C42. Adegbindin, M., Dietrich, B., Pender, J. *To Race or Not to Race? Exploiting Performance Variability in Mixed-Integer Programming via Root-Gated Resource Allocation*. arXiv 2611.16543 (2026). Part (abstract, §1, §3.3). primary
- C43. Halbig, K., Göß, A., Weninger, D. *Exploiting user-supplied Decompositions inside Heuristics*. J. Heuristics 31:36 (2025). DOI 10.1007/s10732-025-09572-3. Part. primary
- C44. Bastert, O. *MIP Benchmarking: Don't Abuse the Standards*. FICO blog, 15 November 2018, https://www.fico.com/blogs/mip-benchmarking-dont-abuse-standards. Read via WebFetch summary. secondary for this note's purpose
- C45. Berthold, T., Salvagnin, D. *Cloud Branching*. CPAIOR 2013, LNCS 7874, pp. 28-43. DOI 10.1007/978-3-642-38171-3_3. ctx (acknowledgement). primary
- C46. Hendel, G. *Enhancing MIP Branching Decisions by Using the Sample Variance of Pseudo Costs*. CPAIOR 2015, LNCS 9075, pp. 199-214. DOI 10.1007/978-3-319-18008-3_14. ctx. primary
- C47. Achterberg, T., Bixby, R. E., Gu, Z., Rothberg, E., Weninger, D. *Presolve Reductions in Mixed Integer Programming*. INFORMS J. Comput. 32:473-506 (2020). DOI 10.1287/ijoc.2018.0857. Part (ZIB-Report 16-44, September 2016, in a copy dated 9 December 2016: pp. 1-3, 39, 42-44, 51-52), read in the copy that Gurobi's help article *How does presolve work?* (https://support.gurobi.com/hc/en-us/articles/360024738352) links: https://support.gurobi.com/hc/article_attachments/37616707559057 (accessed 2026-12-05). primary

**Data services used (not sources):** Semantic Scholar Graph API (author 3041834; citation contexts for 19 works), OpenAlex (citing works for 13 works), Crossref, DataCite, the arXiv API, the DBLP SPARQL endpoint (13 records for pid 77/8030), Gurobi's help-center search API (to find the page that links C47). Search: 2 WebSearch calls (COPT benchmark criticism; an Inria activity-report phrase, which found nothing).
