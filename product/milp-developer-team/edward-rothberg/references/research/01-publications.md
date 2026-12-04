# Edward Rothberg: signature works and the publication landscape (research agent 01)

- Researcher: Edward (Ed) Rothberg; DBLP pids 82/5663 ("Edward Rothberg", 27 records, 1989-2020) and 15/5276 ("Edward E. Rothberg", 2 records); Semantic Scholar author 2706158; no ORCID; no homepage
- Dimension: publication landscape and 3-5 signature works (nuwa research-craft Phase 1, agent 01)
- Research date: 2026-12-04
- Sources consulted: 46 (listed at the end; item 47 is the prior snapshot, which is not a source), 23 of them primary (texts written by Rothberg or his co-author teams, his patent, his quoted statements)
- WebSearch calls used: 5 of 5
- Local corpus: `references/sources/papers|talks|essays|software` held only `.gitkeep` files, so nothing here is from user-supplied material. `private/` was not opened.
- How it was built: DBLP via `scripts/dblp_works.py` (SPARQL); every DOI checked against the Crossref API; Semantic Scholar API (citation counts, abstracts); arXiv listing and abstract pages, with all five arXiv papers read in full and the v1 of arXiv:2607.14483 compared with v2; zbMATH Open API (abstracts and reviews); OSTI API (thesis record, affiliations printed on 1990s papers); Unpaywall (open-access status); ZIB OPUS (ZIB-Report 16-44, read in full); Google Patents plus the USPTO PDF of US 8,924,341 B2 (read); a Gurobi press release (2026-06-16); the Gurobi bio (webinar page, 2022); the INFORMS industry profile of Gurobi; Michael Trick's blog (April 2009). OpenAlex was not used because `OPENALEX_API_KEY` is unset. Google Scholar redirected to a login or sync page, so no Scholar data was used.

Labels: **[stated]** = what Rothberg said or wrote about his own aims and judgments; **[practice]** = what he did (papers, code choices, experiments, filings); **[observed]** = what others reported; **[inferred]** = my inference, with its basis. **P** = primary source, **S** = secondary source. "Not read" means the full text was not opened in this run.

---

## 1. Publication landscape

### 1.1 Size of the record

- DBLP: 27 + 2 records, 1989-2020 (16 articles, 9 + 2 conference papers, the 1992 thesis, 1 book chapter). The split into two pids matches the chase hint in `team.json`. [practice, S]
- Semantic Scholar (2026-12-04): 50 papers, 4,179 citations, h-index 26 (it merges both DBLP names). [observed, S]
- Works with verified identifiers that are not in DBLP: five sole-author arXiv preprints (2025-2026); IEEE Trans. Power Systems 2021; DTIC report 1989; two SHPCC 1994 papers; ORNL conference report 1992 (OSTI); Pothen, Rothberg, Simon, Wang 1994 (zbMATH); ZIB-Report 16-44 (2016); patent US 8,924,341 B2. Report numbers were also found for two DBLP items: the thesis (STAN-CS-92-1459, OSTI) and the PP97 BEND paper (SAND-97-0176C, OSTI). [practice, P/S]
- In total, section 1.9 lists 42 identifiers: DOIs, arXiv ids, report or patent numbers, or a DBLP/zbMATH venue + year + title. Three works appear twice, as a conference or report version and a journal version (SC93/SISC 1994; SHPCC 1994/SISC 1996; ZIB-Report 16-44/IJOC 2020), so there are 39 distinct works.

### 1.2 Topics by five-year period (with era and resources)

| Period | Where he was (verified) | Topics | Representative works | Venues |
|---|---|---|---|---|
| 1989-1992 | Stanford CS PhD student; BS, MS and PhD all at Stanford (Gurobi bio) | Parallel AI systems (parallel ATMS on a 16-node shared-memory Encore Multimax, per the zbMATH review); sparse Cholesky on cache-based workstations; parallel ICCG; cache behaviour of blocked algorithms | IJCAI 1989; DTIC report 1989; SC 1990; ACM TOMS 1991; ASPLOS 1991 (Lam, Rothberg, Wolf); Parallel Computing 1992; thesis 1992 (STAN-CS-92-1459) | IJCAI, SC, TOMS, ASPLOS, Parallel Computing |
| 1993-1997 | Intel Supercomputer Systems Division, Beaverton OR (affiliation on the 1993 ISCA, SC93 and SC94 papers, OSTI); Silicon Graphics, Mountain View CA (on the PP95 paper, OSTI); joined the CPLEX Development Team in 1997 (INFORMS profile) | 2-D block parallel sparse Cholesky; load balance on a 196-node Paragon; distributed-memory performance; multiprocessor architecture studies (working sets, communication models); parallel barrier LP (Lustig and Rothberg 1996); TSP Held-Karp bounds (Johnson, McGeoch, Rothberg 1996); nested-dissection ordering (BEND) | SC93; SISC 1994; ISCA 1993; SPAA 1994; SC94; PP95; Parallel Computing 1995; ORL 1996; SISC 1996; SODA 1996; PP97 | SC, SISC, ISCA, SPAA, SIAM PP, ORL, SODA |
| 1998-2002 | Silicon Graphics on the SISC 1998 paper (OSTI); ILOG CPLEX: "senior director of CPLEX R&D from 1998 through 2005" (INFORMS profile) | Fill-reducing ordering (minimum local fill; nested dissection hybrids; ordering for interior-point LP); out-of-core sparse Cholesky for LP-sized matrices; the CPLEX 6.0 to 6.5 MIP progress report | SISC 1998; SIMAX 1998; IJOC 1998; SISC 1999; IFIP 1999/2000 "MIP: Theory and Practice - Closing the Gap" | SISC, SIMAX, IJOC, IFIP proceedings |
| 2003-2007 | ILOG CPLEX (patent filed 2006 from Palo Alto, CA; assignee IBM) | MIP primal heuristics (RINS and guided dives; evolutionary solution polishing); MIP progress retrospectives; one DSM architecture paper | IEEE TC 2003; The Sharpest Cut 2004; Math. Program. 2005; IJOC 2007; Ann. Oper. Res. 2007; US 8,924,341 B2 (filed 2006) | Math. Program., IJOC, Ann. OR, SIAM/MPS book series |
| 2008-2012 | Gurobi co-founder (2008), COO until 2015 (Gurobi bio) | No paper found | - | - |
| 2013-2017 | COO, then CEO from 2015 (Gurobi bio) | Gurobi presolve (ZIB-Report 16-44, 2016) | ZIB-Report 16-44 | ZIB-Report |
| 2018-2022 | CEO to 2022 (Gurobi bio) | Gurobi presolve (journal version); security-constrained unit commitment with neighbourhood search and polishing | IJOC 2020; IEEE TPWRS 2021 | IJOC, TPWRS |
| 2023-2026 | Chief Scientist and Chairman of the Board (Gurobi bio); "co-founder and Chairman of the Board" (press release 2026-06-16) | First-order LP (PDHG) on GPUs: concurrent crossover, corner push, PDHG/interior-point hybrid, empirical asymptotics with LLM-generated instance families, PDHG inside a MIP solver as a heuristic | arXiv 2510.24429, 2511.13894, 2603.03150, 2604.16192, 2607.14483 | arXiv math.OC (no journal version found) |

[practice, P for the papers; S for affiliations and roles]

### 1.3 Author position: first author, then alphabetical team author, then sole author again

- 1989-1999: first author on most papers with his advisor-era co-authors (Rothberg and Gupta; Rothberg and Schreiber; Rothberg and Eisenstat; Rothberg and Hendrickson in IJOC 1998). The order is non-alphabetical where Rothberg comes first (Rothberg before Gupta, Eisenstat, Hendrickson), which suggests he led those papers. [practice, P; the reading of the order is inferred]
- The CPLEX and Gurobi team papers list their authors alphabetically (Bixby, Fenelon, Gu, Rothberg, Wunderling in 2000 and 2004; Achterberg, Bixby, Gu, Rothberg, Weninger in 2016/2020), as do Lam, Rothberg, Wolf (1991), Johnson, McGeoch, Rothberg (1996) and Lustig, Rothberg (1996). **Author position therefore says nothing about his role in his most-cited team works.** [practice, P]
- He never shows the academic pattern of moving to last author with students. His only sole-author paper before 2025 is the polishing paper (IJOC 2007). From October 2025 to September 2026 all five papers are sole-authored. [practice, P]
- There is a publication gap from 2008 to 2015 (Gurobi founding, COO years). [practice, P (absence in DBLP and Semantic Scholar)] He returned to sole-author research after stepping down as CEO (2022). [inferred from the dates in the Gurobi bio and on arXiv]

### 1.4 Collaboration network and students

Co-author counts over the 40 verified records:

- **Stanford parallel-computing cluster:** Anoop Gupta (11 papers, 1989-1994; the thesis-era co-author; that he supervised the thesis is not shown in the OSTI record [inferred]), Jaswinder Pal Singh (3), Monica S. Lam and Michael E. Wolf (ASPLOS 1991), John L. Hennessy, Mark Heinrich, Chris Holt and Mainak Chaudhuri (IEEE TC 2003).
- **Sparse linear algebra community:** Robert Schreiber (3; NASA Ames on SC94 and PP95 per OSTI), Bruce Hendrickson (3; Sandia), Stanley C. Eisenstat, Esmond Ng and Barry Peyton (ORNL 1992 report), Alex Pothen, Horst Simon and Lie Wang (SIAM Applied Linear Algebra 1994).
- **LP and TSP:** Irvin J. Lustig (ORL 1996); David S. Johnson and Lyle A. McGeoch (SODA 1996).
- **CPLEX/ILOG:** Robert E. Bixby (4), Zonghao Gu (3), Mary Fenelon (2), Roland Wunderling (2), Emilie Danna and Claude Le Pape (RINS).
- **Gurobi:** Tobias Achterberg, Bixby, Gu; Dieter Weninger (Univ. Erlangen-Nürnberg, per the ZIB report).
- **Power systems:** Yonghong Chen, Feng Pan, Jesse Holzer, Yaming Ma, Arun Veeramany (TPWRS 2021; their affiliations were not checked).
- **2025-2026 acknowledgements (readers of his drafts):** Tobias Achterberg, Haihao Lu, Robert Luce and David Torres Sanchez (2510.24429); Luce and Torres Sanchez (2511.13894); Lu and Torres Sanchez (2603.03150); Everett Dutton (2604.16192); Nils-Christian Kempke and Lennart Lahrs, plus Chris Maes "for the reminder that even very noisy dual solution vectors provide valid objective bounds for many LP relaxations" (2607.14483v2, p. 19). [practice, P]
- **Students:** no student of his was found. Emilie Danna (first author of RINS) defended her PhD in June 2004; a search-result summary of her 4OR thesis abstract (DOI 10.1007/s10288-004-0042-x, which is verified) names Claude Le Pape (ILOG) and Philippe Michelon (Avignon) as supervisors. That abstract was not read directly, so this is unverified. [observed, S]

### 1.5 Usual venues

Supercomputing (SC90, SC93, SC94) and SIAM J. Sci. Comput. (4 papers) in the 1990s; then INFORMS J. Computing (1998, 2007, 2020), Math. Programming (2005) and Ann. OR (2007); since 2025 only arXiv math.OC. He has published no journal paper since 2021. [practice, P]

### 1.6 Most-cited works (Semantic Scholar, 2026-12-04; Crossref counts in brackets)

1. Lam, Rothberg, Wolf, "The cache performance and optimizations of blocked algorithms", ASPLOS-IV 1991, DOI 10.1145/106972.106981: 1,136 [Crossref 509 plus three proceedings duplicates]. Not read.
2. Danna, Rothberg, Le Pape, "Exploring relaxation induced neighborhoods to improve MIP solutions", Math. Program. 102(1):71-90, 2005 (online 2004), DOI 10.1007/s10107-004-0518-7: 619 (59 "influential") [416].
3. Bixby, Fenelon, Gu, Rothberg, Wunderling, "MIP: Theory and Practice - Closing the Gap", in System Modelling and Optimization (IFIP TC7 conference, Cambridge, July 1999), Kluwer 2000, pp. 19-49, DOI 10.1007/978-0-387-35514-6_2: 298 + 17 (two Semantic Scholar records) [128].
4. Bixby, Rothberg, "Progress in computational mixed integer programming - A look back from the other side of the tipping point", Ann. Oper. Res. 149(1):37-41, 2007, DOI 10.1007/s10479-006-0091-y: 234 [153].
5. Achterberg, Bixby, Gu, Rothberg, Weninger, "Presolve Reductions in Mixed Integer Programming", INFORMS J. Comput. 32(2):473-506, 2020, DOI 10.1287/ijoc.2018.0857: 202 [141].
6. Johnson, McGeoch, Rothberg, "Asymptotic Experimental Analysis for the Held-Karp Traveling Salesman Bound", SODA 1996, pp. 341-350 (DBLP and zbMATH 0845.90123): 192.
7. Rothberg, "An Evolutionary Algorithm for Polishing Mixed Integer Programming Solutions", INFORMS J. Comput. 19(4):534-541, 2007, DOI 10.1287/ijoc.1060.0189: 180 [127].
8. Hendrickson, Rothberg, "Improving the Run Time and Quality of Nested Dissection Ordering", SIAM J. Sci. Comput. 20(2):468-489, 1998, DOI 10.1137/S1064827596300656: 142 [64].
9. Bixby, Fenelon, Gu, Rothberg, Wunderling, "Mixed-Integer Programming: A Progress Report", in The Sharpest Cut, MPS/SIAM 2004, pp. 309-325, DOI 10.1137/1.9780898718805.ch18: 124 [73].
10. Rothberg, Singh, Gupta, "Working Sets, Cache Sizes, and Node Granularity Issues for Large-Scale Multiprocessors", ISCA 1993, DOI 10.1145/165123.165126: 115.

[observed, S (citation databases)]

### 1.7 Recent works (the last 14 months, all sole-author, all arXiv math.OC, all with the affiliation "Gurobi Optimization, LLC")

- arXiv:2510.24429 (v1 2025-10-28), "Concurrent Crossover for PDHG"
- arXiv:2511.13894 (v1 2025-11-17), "Backing PDHG into a Corner"
- arXiv:2603.03150 (v1 2026-03-03), "Hybridizing PDHG and Interior-Point Methods"
- arXiv:2604.16192 (v1 2026-04-17), "Empirical Asymptotic Runtime Analysis of Linear Programming Algorithms"
- arXiv:2607.14483 (v1 2026-07-16, v2 2026-09-02), "Using a MIP Solver as a PDHG-Based MIP Heuristic"

All five were read in full. Each paper cites the earlier ones, so they form one research programme. No journal versions were found. [practice, P]

### 1.8 Patent

- US 8,924,341 B2, "Method and system for optimizing mixed integer programming solutions". Sole inventor "Edward E. Rothberg, Palo Alto, CA"; assignee International Business Machines Corporation; application 11/378,575, filed 2006-03-17; pre-grant publication US 2009/0228417 A1 (2009-09-10); granted 2014-12-30. It covers the polishing method. [practice, P] Google Patents search needs JavaScript, so no other patents could be listed (see Gaps).

### 1.9 Verified list (identifier; how it was checked)

DBLP = SPARQL record; CR = Crossref API; S2 = Semantic Scholar; OSTI = OSTI API; zb = zbMATH Open; arX = arXiv abstract page.

| Year | Work | Identifier | Checked |
|---|---|---|---|
| 1989 | Rothberg, Gupta, "Experiences Implementing a Parallel ATMS on a Shared-Memory Multiprocessor", IJCAI 1989, 199-205 | venue+year+title | DBLP, zb 0707.68087 |
| 1989 | Rothberg, Gupta, "Fast Sparse Matrix Factorization on Modern Workstations" (report) | DOI 10.21236/ada326885 | CR |
| 1990 | Rothberg, Gupta, "Techniques for improving the performance of sparse matrix factorization on multiprocessor workstations", SC'90, 232-241 | DOI 10.1109/SUPERC.1990.130025 | DBLP, CR |
| 1991 | Rothberg, Gupta, "Efficient sparse matrix factorization on high performance workstations - exploiting the memory hierarchy", ACM TOMS 17(3):313-334 | DOI 10.1145/114697.116809 | DBLP, CR |
| 1991 | Lam, Rothberg, Wolf, "The Cache Performance and Optimizations of Blocked Algorithms", ASPLOS-IV, 63-74 | DOI 10.1145/106972.106981 | DBLP (pid 15/5276), CR |
| 1992 | Rothberg, Gupta, "Parallel ICCG on a hierarchical memory multiprocessor - Addressing the triangular solve bottleneck", Parallel Comput. 18(7):719-741 | DOI 10.1016/0167-8191(92)90041-5 | DBLP, CR |
| 1992 | Rothberg, "Exploiting the memory hierarchy in sequential and parallel sparse Cholesky factorization", Stanford PhD thesis, Nov 1992 | STAN-CS-92-1459 / AD-A262849; OSTI 6363278 | DBLP, OSTI |
| 1992 | Rothberg, Gupta, Ng, Peyton, "Parallel sparse Cholesky factorization algorithms for shared-memory multiprocessor systems" | CONF-9206185-2; OSTI 10159845 | OSTI |
| 1993 | Rothberg, Gupta, "An efficient block-oriented approach to parallel sparse Cholesky factorization", SC'93, 503-512 | DOI 10.1145/169627.169791 (Crossref misspells the name "Rothburg") | DBLP, CR |
| 1993 | Rothberg, Gupta, "An Evaluation of Left-Looking, Right-Looking and Multifrontal Approaches to Sparse Cholesky Factorization on Hierarchical-Memory Machines", Int. J. High Speed Comput. 5(4):537-593 | DOI 10.1142/S0129053393000232 | DBLP, CR |
| 1993 | Rothberg, Singh, Gupta, "Working Sets, Cache Sizes, and Node Granularity Issues for Large-Scale Multiprocessors", ISCA 1993 | DOI 10.1145/165123.165126 | DBLP, CR |
| 1994 | Rothberg, Gupta, "An Efficient Block-Oriented Approach to Parallel Sparse Cholesky Factorization", SIAM J. Sci. Comput. 15(6):1413-1439 | DOI 10.1137/0915085 | DBLP, CR, zb 0813.65062 |
| 1994 | Rothberg, Schreiber, "Improved load distribution in parallel sparse Cholesky factorization", SC'94, 783-792 | DOI 10.1109/SUPERC.1994.344344 | DBLP, CR |
| 1994 | Singh, Rothberg, Gupta, "Modeling Communication in Parallel Algorithms: A Fruitful Interaction Between Theory and Systems?", SPAA 1994, 189-199 | DOI 10.1145/181014.181329 | DBLP, CR |
| 1994 | Rothberg, "Performance of panel and block approaches to sparse Cholesky factorization on the iPSC/860 and Paragon multicomputers", SHPCC 1994, 324-333 | DOI 10.1109/SHPCC.1994.296661 | CR |
| 1994 | S. Gupta, Rothberg, "DME: a distributed matrix environment", SHPCC 1994, 629-636 | DOI 10.1109/SHPCC.1994.296700 | CR |
| 1994 | Pothen, Rothberg, Simon, Wang, "Parallel sparse Cholesky factorization with spectral nested dissection ordering", 5th SIAM Conf. Applied Linear Algebra, 418-422 | venue+year+title | zb 0819.65030 |
| 1995 | Rothberg, "Alternatives for Solving Sparse Triangular Systems on Distributed-Memory Multiprocessors", Parallel Comput. 21(7):1121-1136 | DOI 10.1016/0167-8191(95)00003-7 | DBLP, CR |
| 1995 | Rothberg, Schreiber, "Efficient Parallel Sparse Cholesky Factorization", 7th SIAM Conf. Parallel Processing (PP95), 407-412 | venue+year+title | DBLP, zb 0836.65033, OSTI 125543 |
| 1996 | Lustig, Rothberg, "Gigaflops in linear programming", Oper. Res. Lett. 18(4):157-165 | DOI 10.1016/0167-6377(96)83270-6 | DBLP, CR |
| 1996 | Rothberg, "Performance of Panel and Block Approaches to Sparse Cholesky Factorization on the iPSC/860 and Paragon Multicomputers", SIAM J. Sci. Comput. 17(3):699-713 | DOI 10.1137/S106482759426715X | DBLP, CR |
| 1996 | Johnson, McGeoch, Rothberg, "Asymptotic Experimental Analysis for the Held-Karp Traveling Salesman Bound", SODA 1996, 341-350 | venue+year+title | DBLP (pid 15/5276), zb 0845.90123 |
| 1997 | Hendrickson, Rothberg, "Effective Sparse Matrix Ordering: Just Around the BEND", PP97 | SAND-97-0176C; OSTI 448063 | DBLP, OSTI |
| 1998 | Hendrickson, Rothberg, "Improving the Run Time and Quality of Nested Dissection Ordering", SISC 20(2):468-489 | DOI 10.1137/S1064827596300656 | DBLP, CR |
| 1998 | Rothberg, Eisenstat, "Node Selection Strategies for Bottom-Up Sparse Matrix Ordering", SIMAX 19(3):682-695 | DOI 10.1137/S0895479896302692 | DBLP, CR |
| 1998 | Rothberg, Hendrickson, "Sparse Matrix Ordering Methods for Interior Point Linear Programming", INFORMS J. Comput. 10(1):107-113 | DOI 10.1287/ijoc.10.1.107 | DBLP, CR |
| 1999 | Rothberg, Schreiber, "Efficient Methods for Out-of-Core Sparse Cholesky Factorization", SISC 21(1):129-144 | DOI 10.1137/S1064827597322975 | DBLP, CR |
| 2000 | Bixby, Fenelon, Gu, Rothberg, Wunderling, "MIP: Theory and Practice - Closing the Gap", IFIP AICT 46, 19-49 | DOI 10.1007/978-0-387-35514-6_2 | DBLP, CR, zb 0986.90025 |
| 2003 | Chaudhuri, Heinrich, Holt, Singh, Rothberg, Hennessy, "Latency, Occupancy, and Bandwidth in DSM Multiprocessors: A Performance Evaluation", IEEE TC 52(7):862-880 | DOI 10.1109/TC.2003.1214336 | DBLP, CR |
| 2004 | Bixby, Fenelon, Gu, Rothberg, Wunderling, "Mixed-Integer Programming: A Progress Report", The Sharpest Cut, 309-325 | DOI 10.1137/1.9780898718805.ch18 | DBLP, CR, zb 1152.90542 |
| 2005 | Danna, Rothberg, Le Pape, "Exploring relaxation induced neighborhoods to improve MIP solutions", Math. Program. 102(1):71-90 | DOI 10.1007/s10107-004-0518-7 | DBLP, CR |
| 2006 | Rothberg, US 8,924,341 B2 (filed 2006-03-17, granted 2014-12-30) | patent number | Google Patents, USPTO PDF |
| 2007 | Rothberg, "An Evolutionary Algorithm for Polishing Mixed Integer Programming Solutions", IJOC 19(4):534-541 | DOI 10.1287/ijoc.1060.0189 | DBLP, CR, zb 1241.90092 |
| 2007 | Bixby, Rothberg, "Progress in computational mixed integer programming - A look back from the other side of the tipping point", Ann. OR 149(1):37-41 | DOI 10.1007/s10479-006-0091-y | DBLP, CR |
| 2016 | Achterberg, Bixby, Gu, Rothberg, Weninger, "Presolve Reductions in Mixed Integer Programming", ZIB-Report 16-44 (dated December 9, 2016) | ZIB-Report 16-44 (OPUS docId 6037) | ZIB OPUS, full text |
| 2020 | same authors and title, INFORMS J. Comput. 32(2):473-506 | DOI 10.1287/ijoc.2018.0857 | DBLP, CR |
| 2021 | Chen, Pan, Holzer, Rothberg, Ma, Veeramany, "A High Performance Computing Based Market Economics Driven Neighborhood Search and Polishing Algorithm for Security Constrained Unit Commitment", IEEE TPWRS 36(1):292-302 | DOI 10.1109/TPWRS.2020.3005407 | CR, S2 |
| 2025-2026 | five arXiv preprints (section 1.7) | arXiv:2510.24429, 2511.13894, 2603.03150, 2604.16192, 2607.14483 | arX, full texts |

---

## 2. What he did, as dated events (situation, fork, action, outcome, his later explanation)

**E1 (1992, Stanford PhD thesis): he dropped his own panel methods for large machines.** The situation: he had extended sequential blocked sparse Cholesky to parallel "panel" methods, which worked on small machines. The fork: keep tuning panels, or build a model that shows their limits. He built the model. The thesis abstract (OSTI 6363278) reports a "three-fold speedup over popular existing approaches (e.g., SPARSPAK) on modern workstations", and then that "the thesis shows that panel methods are inappropriate for large-scale parallel machines because they do not expose enough concurrency". What came of it: the 2-D block method (SC93; SISC 1994), whose abstract claims only "slightly higher performance than column (and panel) methods on small parallel machines" and "the potential to provide much higher performance on large parallel machines". He then addressed load balance: block remapping gave "a 20% increase in realized performance on a 196-node Paragon multicomputer", and elimination-tree priorities "another 10% improvement" (PP95 abstract, zbMATH 0836.65033). [practice, P]

**E2 (1994-1996, Intel SSD): he diagnosed a field-level failure into three fixable causes.** SISC 1996 abstract (verbatim): "Sparse Cholesky factorization has historically achieved extremely low performance on distributed-memory multiprocessors. We believe that three issues must be addressed to improve this situation: (1) parallel factorization methods must be based on more efficient sequential methods; (2) parallel machines must provide higher interprocessor communication bandwidth; and (3) the sparse matrices used to evaluate parallel sparse factorization performance should be more representative of the sizes of matrices people would factor on large parallel machines." He then reported 650 double-precision Mflops on 32 Paragon nodes. Point (3) is an early statement that the test set must match the intended use. [stated + practice, P]

**E3 (1998, with Eisenstat): he tested a folk belief and reversed it.** SIMAX 1998 abstract: "Contrary to popular belief, we find that minimum local fill produces significantly better orderings than minimum degree, albeit at a greatly increased runtime." He then made the finding cheap enough to ship: a modification of minimum degree that "reduces factorization work by roughly 25% with only a small increase in runtime". The nested-dissection hybrid with Hendrickson reports "orderings average 39% better than minimum degree ... while requiring roughly 2.7 times the run time of Liu's multiple minimum degree" (SISC 1998 abstract), with the cost stated next to the gain. [practice, P]

**E4 (1996-1999, SGI, then CPLEX from 1997): he moved from general sparse Cholesky to the matrices LP produces.** The papers: parallel barrier LP with Lustig (ORL 1996; the zbMATH keywords are barrier methods, interior point methods, parallelization, multiprocessor; full text not read); fill-reducing orderings evaluated "on a variety of large-scale linear programming problems", where a nested-dissection method beats minimum degree (IJOC 1998 abstract; Rothberg first author); out-of-core factorization aimed at "large problems that arise in interior-point algorithms for linear programming". The out-of-core paper reports its exception in the abstract: "over 77% of its in-core performance on all but one of our 12 test matrices (67% in that one case)" (SISC 1999). He joined the CPLEX Development Team in 1997 (INFORMS profile). [practice, P; the reading of this as a path into LP is inferred]

**E5 (1996, with D. S. Johnson and L. McGeoch): exact LP bounds were used to overturn published constants.** The SODA 1996 summary (zbMATH; the authors' abstract): the Held-Karp bound "can be computed exactly using the simplex method and appropriate separation algorithms" for 30,000+ cities. The result, in the abstract's words (as rendered by zbMATH; formula markup removed): C_OPT "is .7124+-.0002, thus invalidating the commonly cited estimates of .749 and .765 and undermining many claims of good heuristic performance based on those estimates". His exact share is unknown (alphabetical order); that he did the LP computation is inferred from his barrier/LP work of the same years. [practice, P; role inferred]

**E6 (1998-1999, CPLEX 6.0 to 6.5): the team put known theory into the product, with good defaults.** The Sharpest Cut summary (2004, zbMATH; the authors' abstract): "from the early 1970s to as recently as 1998, the underlying solution technology in commercial mixed-integer programming codes remained essentially unchanged". The zbMATH review of the 2000 paper (Noltemeier) says that "a 'barrage' of different techniques and refinements are discussed. The authors focus on good default implementations, such that their combination often produces results that would not have been possible with any one technique, while turning off techniques, which don't pay off, in an early state of computation", with "Extensive experimental results, using CPLEX 6.0 as well as CPLEX 6.5". Rothberg was senior director of CPLEX R&D at the time (INFORMS profile). The full text was not read, and the alphabetical author order hides his role. [observed (review), S; summary P]

**E7 (2003-2005, ILOG): RINS and guided dives (with Danna and Le Pape).** See S3 below. [practice, P]

**E8 (March 2006, ILOG): he patented and then published polishing as sole inventor and sole author.** The fork, as the patent background frames it: use domain-dependent fixing (the Sabre TRIP crew-pairing system's choice of variables "is domain dependent, i.e. it is based upon structural information about the crew repair problem that the method is designed to solve, and therefore is not applicable to general MIP models"); use genetic algorithms on bit strings, where it is "quite difficult to pass desirable solution properties from parents to offspring"; or stay domain-independent and use sub-MIPs as the mutation and crossover operators. He chose the last. His explanation twenty years later (press release, 2026-06-16): "My work focused on the solutions side—opening up problems normally considered out of bounds for MIP, all while staying within that powerful and flexible framework." [practice + stated, P]

**E9 (2008-2009, Gurobi founding): a new solver from a blank slate in about eight months.** Trick (April 2009, observed): "Their main goal over the last year has been to create a top-notch linear and mixed integer programming code. I was surprised that they were able to do this in the March 2008-November 2008 period." Also: "Ed Rothberg presented the stand-alone user interface (to be released May 6), which has been implemented as a customization of the Python shell", and Gurobi was "stating that single-core optimization is nothing but a special case of its multi-core approach". The INFORMS profile adds: "Being faced with a blank slate in 2008 was both a blessing and a curse for the Gurobi founders", and the first version (2009) "was built to exploit the characteristics of modern multi-core architectures". [observed, S]

**E10 (2016/2020, presolve paper): ablation by switching off one reduction at a time, controlled so that the heuristics are not changed by accident.** Gurobi 6.5 on "3182 problem instances from public and commercial sources", described as "the subset of models of our mixed integer programming model library that we have been able to solve within 10000 seconds using some one of the Gurobi releases" (ZIB-Report 16-44, p. 3). Reductions were disabled only in the master MIP: "Note that we always keep the reductions enabled in sub-MIP solves, to avoid an implicit modification of primal heuristic behavior" (p. 3). The table format is credited to others: "We present our results in a similar form to that used in Achterberg and Wunderling [5]" (p. 3). Negative results are printed. Chvátal-Gomory strengthening is "disappointing ... Nevertheless, the reduction is turned on in default Gurobi settings" (p. 12). For simple probing on single equations, "Table 8 tells a different story" (p. 16). Running the Euclidean algorithm on fractional coefficients: "benchmarks results have shown that it degrades the performance" (p. 13). His individual role is unknown. [practice, P (team)]

**E11 (October 2025, concurrent crossover): he refused a win against a weak baseline and built a declared-biased test set.** On the public Mittelmann LP set (43 models), concurrent crossover beat baseline PDHG by 2.08× on the CPU (29 wins, 2 losses) and 1.49× on the GPU. But default Gurobi (concurrent primal simplex, dual simplex and barrier) beat baseline PDHG by 5.10× and 2.75×. His verdict: "In our view, this significantly limits the value of evaluating our approach using this set. If all we have done is close a portion of the sizable performance gap to the default approach, then we are not really evaluating the practical impact of the approach." (2510.24429, p. 7). He then searched the Gurobi library for 90 models where PDHG beat simplex and barrier, mostly "proprietary customer models, so unfortunately we are unable to make this set available" (p. 6): "The intent of studying this (very biased) set is avoid situations where you can reliably beat PDHG by simply not using PDHG." (p. 8). The outcome was 1.53× on the CPU and 1.24× on the GPU. He also declined the product-integration question: "that is an engineering question that we have chosen not to tackle here" (pp. 7-8). The protocol: one-hour limit, shifted geometric mean with a 1-second shift, wins and losses counted at a 10% threshold. [practice + stated, P]

**E12 (November 2025, corner push): an a-priori selection rule and a mostly negative result.** The idea was left open in E11: "Our experiments with a similar approach that tries to push the solution to a corner have shown limited success so far, but we believe that there is scope here." (2510.24429, p. 9). For the test set he chose an online estimate over log-file hindsight: "While we could identify such models a posteriori, by examining log files, our interest is in practical methods that can decide whether to apply a corner push on the fly, so we use our primal push count estimate to make the choice instead." (2511.13894, p. 7). This gave 63 models. Crossover push steps fell to a geometric mean ratio of 0.005 and crossover time to 0.12. But "For around 80% of the models in our test set, the increase in PDHG iteration cost overwhelmed the reduction in crossover cost" (p. 2), and the total time ratio was 2.07, "so this approach can not be applied blindly" (p. 10). The verdict: "The answer there was a more cautious maybe." (p. 12). He recorded a side finding with its bias: "To our surprise, PDHG performed much better on this set than it did on less focused testsets." (p. 8; 1.97× against barrier on this set versus 1.02× on 64 generic hard models). [practice, P]

**E13 (March 2026, PDHG to interior-point warm start): he reported that the baseline won.** He chose a simple centering scheme after trying several (2603.03150, p. 4). He dropped a refinement: "One modification we tried to this centering scheme seemed promising but was ultimately unsuccessful." (p. 5). He dropped the reverse hybrid: "Hoping for a practical benefit was perhaps wishful thinking, and indeed our experiments did not find a consistent advantage." (p. 12). His overall verdict on PDHG: "Our experience is that, despite significant anecdotal wins, PDHG does not show significant advantages versus existing alternatives when considered over a broad test set, even with very loose convergence tolerances." (p. 12). Cold-started barrier was "the overall winner" on the Mittelmann set. He then asked what a fair evaluation would be: "If PDHG wins are currently anecdotal, then perhaps we should look for anecdotal wins for our proposed approach as well." (p. 12). He found 6 cases faster and 16 slower than cold barrier. Resources: "This is a unique resource for us, which limits our ability to do extensive GPU testing on a broad range of large models." (p. 6, of the GH200). He therefore ran 2,298 mixed public and customer LPs on a CPU cluster. [practice + stated, P]

**E14 (April 2026, empirical asymptotics): he rejected the company's own library for this question and generated instance families with an LLM.** His reasons (2604.16192, p. 9): many library models come from technical support, so "a significant fraction of the models in our test set are pathological in some sense"; "If someone wants help with a model, their aim is typically to send us the smallest model that illustrates the issue they are trying to address"; and "Finally, it is rare for us to receive a large family of related models." Method: a prompt to ChatGPT 5.4 Thinking produced generators for six application families, 100 instances each. "For three of our six model families, these instructions alone were sufficient to obtain working models" (p. 7); two needed iteration because the models were infeasible, and one because the generator was too slow. He then fitted power laws in log-log space, with 95% CIs, an R² threshold of 0.7, and alternative functional forms when the fit was poor. On the limits: "we are much less confident that the synthetic data that was used to generate specific instances reflects realistic business scenarios" (p. 9). [practice + stated, P]

**E15 (July to September 2026, PDHG inside the MIP solver): a published claim reversed between versions without comment.** v1 (2026-07-16): "Comparing the two lines, the relative cost for reoptimization with PDHG is roughly 10 times larger than for the default solver." It added "We also tried throwing away the previous solution and starting PDHG from scratch, but that was even less effective." (v1, p. 11), and "LP-heavy" fix-and-dive heuristics were disabled: "Given what we learned about PDHG reoptimization costs, we consider these heuristics to be too expensive to invoke when using PDHG." (v1, p. 12). v1 reported improvements on "roughly 15 of the 87 models" (v1, p. 15). v2 (2026-09-02): "the relative reoptimization costs for PDHG and dual simplex are quite comparable. In other words, PDHG appears to also be quite effective at reoptimizing LP relaxations." (v2, p. 12). The ivu06 example (73 s first solve, then 3,928 s and 2,034 s reoptimizations in v1) was removed, only three features are disabled, and the count became "roughly 20 of the 87 models" (v2, p. 15). The v2 text gives no reason for the reversal. The likeliest explanations are a PDHG warm-start improvement or a re-measurement; neither is confirmed [inferred]. Both versions thank Kempke and Lahrs for feedback "on an earlier draft". [practice, P]

---

## 3. Signature works dissected (framework section 5)

Choice: the five works below cover the most-cited MIP works (RINS, the progress-report line), the one he himself singles out (polishing: sole author, patent, award, his 2026 quote), and the two turning points (the thesis and block methods; the 2025-26 PDHG series). The most-cited paper overall, ASPLOS 1991 with Lam and Wolf, is **not dissected**: its text was not read (ACM pages returned 403), and the alphabetical author order hides his share.

### S1. Thesis and the 2-D block method for parallel sparse Cholesky (1992 to 1994)

- **Origin:** the thesis abstract (P) frames the problem as performance on "sequential and parallel machines with hierarchical memory systems". It finds that "popular existing methods ... produce relatively poor memory hierarchy performance". The 1989 report title ("Fast Sparse Matrix Factorization on Modern Workstations") and the IJCAI 1989 shared-memory work point to a group working on cache-based workstations and shared-memory multiprocessors. Any first-hand origin story is **inferred**: none was found.
- **Why then:** cache-based RISC workstations and the first shared-memory and distributed-memory multiprocessors (Encore Multimax in 1989; iPSC/860 and Paragon in 1993-94). Blocked-algorithm cache analysis appeared at the same time (ASPLOS 1991). [inferred from titles and abstracts]
- **Key insight:** block the factorization so data is reused in fast memory, and on large machines distribute 2-D rectangular blocks, because 1-D panels expose too little concurrency (thesis; SISC 1994 abstract). [practice, P]
- **Minimum evidence:** a three-fold speedup over SPARSPAK on workstations (thesis abstract). For blocks: "slightly higher performance than column (and panel) methods on small parallel machines" (SISC 1994). The claim for large machines was left as "potential". [P]
- **Abandoned path:** his own panel methods, for large-scale machines (thesis). [stated, P]
- **Reception:** SC93 has 107 Semantic Scholar citations and SISC 1994 has 39 Crossref citations. The zbMATH reviewer (Tewarson) summarises it as "simple decomposition strategy, is easy to implement, provides good performance per processor". Load-balance follow-ups came in 1994-95. [observed, S]
- **Method it shows:** model where the time goes (memory traffic, concurrency) before redesigning; measure on real machines and representative matrices; claim only what was measured.

### S2. "MIP: Theory and Practice - Closing the Gap" (presented July 1999; published 2000), with the progress-report line (2004, 2007)

- **Origin:** the CPLEX 6.0 to 6.5 development at ILOG, when Rothberg led CPLEX R&D (1998-2005, INFORMS profile) and Gu joined (1998). The text was not read. Who did what is **inferred to be unknowable** from the alphabetical order.
- **Why then:** "from the early 1970s to as recently as 1998, the underlying solution technology in commercial mixed-integer programming codes remained essentially unchanged" (2004 abstract, zbMATH). The review also lists LP-side advances ("'long step' dual simplex method, fast pricing update, better ordering algorithms for Cholesky factorization, exploiting level-two cache"). Two of these, Cholesky ordering and cache exploitation, are Rothberg's 1990s specialities; that he contributed them to CPLEX is **inferred**.
- **Key insight:** good default implementations of many known techniques (node presolve, node heuristics, six cut families: knapsack covers, GUB covers, flow covers, cliques, implied bounds, Gomory mixed-integer cuts), whose combination does what no single technique does. Techniques that "don't pay off" are switched off early. [observed: Noltemeier's zbMATH review, S]
- **Minimum evidence:** CPLEX 6.0 against 6.5 experiments (review); not read.
- **Abandoned paths:** no evidence (text not read). Left empty.
- **Reception:** 315 Semantic Scholar citations over two records; followed by the 2004 Sharpest Cut chapter (124) and Bixby and Rothberg 2007 (234). The 2016 presolve report, by co-authors including Rothberg, recaps the line's conclusion: "One important conclusion was that presolve together with cutting plane techniques are by far the most important individual tools contributing to the power of modern MIP solvers." (ZIB-Report 16-44, p. 2). In 2026 he cites the 2007 paper for MIP techniques "creating a robust whole from a set of much less robust parts" (2607.14483v2, p. 1). [stated/observed, P/S]
- **Method it shows:** turn theory that has waited for years into defaults; judge by release-over-release experiments on a large model library; then publish component-impact retrospectives.

### S3. RINS and guided dives (Danna, Rothberg, Le Pape; Math. Program. 2005)

- **Origin:** an ILOG collaboration between CPLEX R&D and ILOG's CP and scheduling researchers. Danna's thesis line is "Integrating local search techniques into mixed integer programming" (4OR 2004, verified). A CP-AI-OR'03 job-shop case study is listed by Semantic Scholar but its venue was not verified (see Gaps). Who had the idea is **not known** (not read; first author Danna).
- **Why then:** by 2003 the MIP solver was fast enough to be its own neighbourhood-search engine. Local branching (Fischetti and Lodi), which the patent's references cite, had just appeared. [inferred]
- **Key insight, in Rothberg's own 2026 words:** RINS "uses the current incumbent solution and the current relaxation to identify variables that are good candidates for fixing, leaving a sub-MIP that typically captures a productive neighborhood of the current incumbent" (2607.14483v2, p. 9). The 2006 patent background (Rothberg as sole inventor) describes RINS: "This method constructs a promising neighborhood using information contained in the continuous relaxation of the MIP model. Neighborhood exploration is then formulated as a MIP model itself and solved recursively." Guided dives are "a simple modification of the MIP tree traversal order" (US 8,924,341 B2 background). The USPTO PDF's OCR interleaves two columns, so these sentences were reconstructed; the first also appears in the same words in the Google Patents HTML text. [stated, P]
- **Minimum evidence and abandoned paths:** paper not read. Left empty.
- **Reception:** 619 Semantic Scholar citations (59 influential); 416 Crossref. In 2026 he wrote: "While each of these heuristics plays a role, the most effective by far is RINS" among the 52 heuristics in Gurobi 13.0, and "Note that RINS never works alone." (2607.14483v2, p. 9). [stated, P]
- **Method it shows:** the solver as its own subroutine; agreement between two information sources (incumbent and relaxation) decides what to fix; the heuristic is embedded in the tree search rather than run alone.

### S4. Solution polishing (patent filed 2006; IJOC 2007, sole author)

- **Origin (stated in the patent background, P; OCR columns reconstructed):** "for many MIPs, only solutions that are not provably optimal have been found", and "it is often desirable to find the best known solution using the least amount of resources". Even with recent methods, "current known solution techniques can leave significant optimality gaps for many important models due to non-optimal use of resources (such as time), limited applicability". Local neighbourhood exploration strategies "often yield solution pools that are lacking in diversity". Genetic algorithms find it "quite difficult to pass desirable solution properties from parents to offspring" and are "generally unable to retain linear feasibility in the offspring" (OCR columns interleaved; the wording matches the Google Patents text). Domain-dependent fixing (Sabre TRIP) is "not applicable to general MIP models". The named example solver is "CPLEX 9.1".
- **Why then:** sub-MIP neighbourhoods (RINS) had just proven themselves, and the solver kept a solution pool from which parents could be drawn. [inferred]
- **Key insight (abstracts, P):** IJOC abstract: "coarse-grained approaches to mutating and combining MIP solutions, both built within a large-neighborhood search framework", "integrated within a MIP branch-and-bound framework", "domain-independent". Patent abstract: mutation fixes "a subset of integer variables in the models to the value they take in the seed solution"; combination: "The integer variables that agree between one plurality of parent solutions are fixed in the offspring solution." The remainder is solved as a sub-MIP.
- **Minimum evidence:** the abstract claims it "often finds significantly better feasible solutions to very difficult MIP models than do available alternatives". The test set and protocol were not read.
- **Abandoned paths:** not read. Left empty.
- **Reception:** 180 Semantic Scholar citations; patent granted 2014. The INFORMS Journal on Computing Test of Time Paper Award followed. The Gurobi press release of 2026-06-16 says he "was recently honored with the INFORMS Test of Time Paper Award" for this paper. That the award was announced in the IJOC editor's note 37(6) (Nov-Dec 2025) for papers from 2006-2010, with an author reflection in 38(1), comes only from a search-result summary; both pages returned 403 and were **not read**. A later application in power systems: TPWRS 2021, "neighborhood search and polishing" for unit commitment. [observed, S; quote P]
- **His own valuation (2026):** "Mixed-integer programming is powerful for both finding high-quality solutions and proving their quality. My work focused on the solutions side—opening up problems normally considered out of bounds for MIP, all while staying within that powerful and flexible framework. I'm gratified it has had lasting value for the field." (press release, 2026-06-16). [stated, P; press-release context]
- **Method it shows:** evolutionary ideas recast so that every operator is a MIP solve, which keeps feasibility and the generality of MIP; the method stays inside the general solver and needs no problem structure.

### S5. The PDHG series (October 2025 to September 2026), anchored on "Using a MIP Solver as a PDHG-Based MIP Heuristic" (arXiv:2607.14483)

- **Origin (stated, P):** "A new option has emerged recently for solving large linear programming problems" (2510.24429, p. 1). That option is PDLP and its GPU implementations. Gurobi 13.0 ships GPU and CPU PDHG that "closely follows the methods described in cuPDLP+" (2510.24429, p. 5). The open question in every paper is accuracy against speed, and what a low-accuracy LP solution is good for.
- **Why then:** GPU memory bandwidth (GH200; RTX PRO 6000). He adds his own hardware reading: "We suspect that the common narrative that PDHG is particularly effective on massively parallel architectures is not strictly accurate. The bottleneck for PDHG is memory bandwidth" (2510.24429, p. 9). This is the memory-hierarchy argument of his 1991-1999 work, applied again. [stated, P; the continuity is inferred]
- **Key insight of the anchor paper:** do not build a monolithic PDHG heuristic. Instead "replace the default LP solver in a modern MIP solver with PDHG", because "finding high-quality solutions requires more than just one good heuristic" (2607.14483v2, p. 1). Confirmation: "This reinforces our point that, if we had built a monolithic PDHG-based heuristic, rather than integrating PDHG within nearly all of the existing Gurobi heuristics, it would likely not have found many of these incumbents." (p. 15). [stated, P]
- **Minimum evidence:** a phase-by-phase measurement on MIPLIB 2017 (1,065 models) showed root heuristics doing most of the work (geometric-mean gap below 2% at the end of the root for models with at least 10 nodes). Hence "Because of the results of this test, we set a goal of using PDHG solutions to perform the MIP solution process through the end of the root cut loop." (p. 7). A degraded-baseline control isolates the effect of accuracy: baseline 0.8%, degraded baseline 3.3%, PDHG 4.9% over 68 models. "Our conclusion from the results in the table is that the degradation that comes from lower accuracy is quite modest." (p. 14). [practice, P]
- **Abandoned paths:** corner push via presolve; small random objectives (2511.13894); recomputing slacks for centering; the reverse IPM-to-PDHG hybrid (2603.03150); the v1 judgment on reoptimization cost and the disabling of LP-heavy heuristics (E15).
- **Reception:** too recent. Semantic Scholar counts 0-3 per paper; the papers cite each other. The anchor builds on Kempke and Koch's low-precision fix-and-propagate work, which it cites.
- **Evaluation stance (stated, P):** "we believe that average performance across a test set is not the best way to evaluate the effectiveness of a new heuristic; a heuristic should instead be evaluated based on its ability to expand the efficient frontier when considering solution quality versus runtime" (p. 2). Supporting points: about 20 of the 87 models improved, plus an airline customer where it "consistently finds near-optimal solutions 10 times faster than any of our default options" (p. 15).
- **Method it shows:** frame a "what would happen if" question; measure where the benefit arises before scoping the work; use the strongest product configuration as the baseline (the concurrent LP solver, "Method parameter to value 4"); ablate against a degraded baseline; state test-set bias and resource limits; publish negative and mixed results.

---

## 4. Failures, abandoned directions, retracted claims (consolidated)

1. 1992: panel methods judged unsuitable for large-scale parallel machines by his own thesis framework. [P]
2. 1999: the out-of-core method fell short on one of 12 matrices (67% against more than 77%), and the abstract says so. [P]
3. 2016/2020 (team): presolve reductions that do not help (Chvátal-Gomory strengthening, still on by default; simple probing on single equations); the Euclidean algorithm on fractional coefficients degrades performance. [P]
4. 2025-10: a public-set speed-up was declared insufficient evidence; product integration of PDHG plus concurrent crossover was deliberately left out. [P]
5. 2025-11: corner push makes total time worse on about 80% of selected models; presolving the corner model was dropped because presolve's absolute tolerances declare most such models infeasible, and "our enthusiasm for this substantial task was dampened" (2511.13894, p. 11); small random objective coefficients gave no improvement in overall time. [P]
6. 2026-03: centering with recomputed slacks dropped; IPM-to-PDHG start dropped ("wishful thinking"); the hybrid solved only 35 of 43 Mittelmann models; cold barrier won overall. [P]
7. 2026-04: PDHG failed to reach the 20-of-100 threshold on Fleet; crossover found no basic solution for GasNet; the PDHG regression fit for GasNet was poor (R² 0.26) and he showed the raw data instead of forcing a model. [P]
8. 2026-07 to 09: the v1 claim that PDHG reoptimization costs about 10× more (relative) was reversed in v2 without explanation; LP-heavy heuristics were re-enabled (E15). [P]
9. Rejected papers, referee reports, rebuttals: none found. No OpenReview-type record exists for his venues.

---

## 5. Candidate method threads across periods (for Phase 2; synthesis, so [inferred] with pointers)

- **T1. Measure where the time or benefit goes, then scope the work:** thesis framework (1992); the three causes of poor performance (1996); push-count estimate (2025-11); phase-by-phase heuristic yield (2026-07); "We have found through extensive profiling that reoptimizing the relaxation is almost always the most expensive step." (2607.14483v2, p. 10).
- **T2. Fit the test set to the question and state its bias:** "more representative of the sizes of matrices people would factor" (1996); the "(very biased)" PDHG-friendly set (2025); a-priori candidate selection (2025-11); LLM-generated families instead of a pathological support-ticket library (2026-04); a root-time window of 100-10,000 s for the 87-model MIPLIB subset (2026-07).
- **T3. The baseline is the best thing a user can already run:** default Gurobi in the comparison (2025-10); "baseline Gurobi" forced to the concurrent LP solver "to ensure that the automatic scheme does not miss a simple opportunity to improve performance" (2026, v1 wording); cold barrier reported as the winner (2026-03).
- **T4. Stay inside the general MIP framework and use the solver as its own subroutine:** RINS (2005), polishing (2006/07), PDHG inside the whole solver (2026), and his 2026 quote "staying within that powerful and flexible framework".
- **T5. Hardware-level reasoning:** memory hierarchy (1991-1999); "The bottleneck for PDHG is memory bandwidth" (2025); "One often-overlooked advantage of using simplex as the LP solver in MIP is the fact that it only uses one core, which opens up opportunities to exploit parallelism." (2607.14483v2, p. 12).
- **T6. Test folklore empirically:** minimum local fill (1998); TSP constants (1996); the PDHG narrative (2025); interior-point warm start, whose reputation "was formed in a different context" (2603.03150, p. 1).
- **T7. Report mixed results as mixed:** "a more cautious maybe" (2025-11); "The question of how often these circumstances arise remains." (2603.03150, p. 13).
- **T8. Accuracy as users see it:** the violation metric chosen because "users typically consider how much the solution violates any one constraint" (2603.03150, p. 7), checked against other metrics ("the relative results between methods are qualitatively similar", p. 7); Gurobi is "quite fastidious about checking the quality of heuristic solutions" (2607.14483v2, p. 13).

---

## 6. Era and resource context of the practices

- **1989-1992:** PhD student; workstations and small shared-memory machines; small groups (2-4 authors). [P/S]
- **1993-1998:** industry engineer at Intel SSD (Beaverton; iPSC/860, Paragon up to 196 nodes), then SGI (Mountain View). Collaborators at national labs (ORNL, NASA Ames, Sandia). [P (OSTI affiliations)]
- **1997-2008:** ILOG CPLEX team, led by him 1998-2005. Commercial code, internal model library, release cycle. Patents assigned to ILOG/IBM. [S]
- **2008-2022:** Gurobi co-founder: a new code from scratch in 2008 by three founders; then COO and CEO. Almost no papers. [S]
- **2025-2026:** Chief Scientist writing alone, with the full Gurobi 13.0 code base, internal instrumentation ("a modified version of the Gurobi Optimizer (version 13)" with added parameters for ablation), proprietary customer test sets, a large AMD EPYC 4364P cluster, and a single GH200 described as "a unique resource for us". GPU access constrained the GPU tests (2603.03150, p. 6). An LLM was used as a tool to build instance generators. [P]

---

## Contradictions (kept, not reconciled)

1. **PDHG reoptimization cost inside the MIP root loop:** v1 (2026-07-16) says "roughly 10 times larger" relative cost and disables LP-heavy heuristics; v2 (2026-09-02) says "quite comparable" and re-enables them. No reason is given. (2607.14483 v1 p. 11-12; v2 p. 12)
2. **What counts as evidence for a new technique:** in 2025-10 a public-set speed-up was dismissed because default Gurobi was faster still. In 2026-07 he argues that average performance is the wrong criterion for a heuristic and presents about 20 favourable cases out of 87. The 2016/2020 presolve study (team) judges each component by aggregate shifted geometric means over about 3,000 models. These may answer different questions (defaults against optional heuristics), but the texts do not reconcile them.
3. **The Mittelmann LP set:** called of limited value for evaluation in 2510.24429 (p. 7), yet used as "the primary test set" in 2603.03150 (p. 6), where he also notes that the GPU was a scarce resource.
4. **Search summary against primary bio:** a WebSearch summary attributed "lead developer for CPLEX 11 ... as Project Architect, from 2005 to 2008" to Rothberg. The Gurobi bio page attributes that role to Zonghao Gu. The bio is the authority, so the summary was wrong. Rothberg's own ILOG role for 2005-2008 remains undocumented in the sources read.
5. **Dates of single works:** RINS is "issued 2004" in Crossref (online) but appeared in Math. Program. 102(1), 2005. Semantic Scholar dates "Parallel ICCG ..." to 1990 and "An Evaluation of Left-Looking ..." to 1991 (report versions), while the journal versions are 1992 and 1993. ISCA 1993 pages are 14-25 at IEEE and 14-26 at ACM.

## Gaps

- **Full texts not read:** RINS (2005), polishing (2007), Bixby and Rothberg (2007), Closing the Gap (2000), the Progress Report (2004), Gigaflops in LP (1996), ASPLOS 1991, TOMS 1991, SC93/SISC 1994, SODA 1996, the 1998-1999 ordering and out-of-core papers, and the thesis (OSTI abstract only). Unpaywall lists every one of these with a DOI as closed, except TOMS 1991 (bronze open access at ACM); the TOMS download attempt was denied and dl.acm.org returned 403 to WebFetch. SODA 1996 and the thesis have no DOI to check.
- **IJOC Test of Time:** the award citation and the authors' reflection (IJOC 38(1); editor's notes DOI 10.1287/ijoc.2025.ed.v37.n6 and 10.1287/ijoc.2026.ed.v38.n1) returned 403 and were not read. The reflection probably contains Rothberg's own origin story for polishing and should be the first thing a later deep-tier pass reads.
- **Product timeline:** whether and when RINS and polishing shipped in CPLEX (versions) was not verified; the IBM documentation page did not render.
- **ILOG role 2005-2008:** not documented. The Gurobi bio says only that he "led the ILOG CPLEX team".
- **Patents:** only US 8,924,341 B2 was found; Google Patents inventor search needs JavaScript.
- **Google Scholar:** no profile could be confirmed (login redirect). OpenAlex: not used (no API key).
- **Leads without verified identifiers (not entries):** "Multi-Row Presolve Reductions in Mixed Integer Programming" (2014; Semantic Scholar record only, venue unverified); "Solving multistage stochastic programs with tree dissection" (Berger, Mulvey, Rothberg, Vanderbei, 1991; Semantic Scholar only); "Running time vs. tour quality for the traveling salesman problem" (Johnson, Bentley, McGeoch, Rothberg, 1994; Semantic Scholar only); "The performance impact of data reuse in parallel dense Cholesky factorization" (Rothberg, Gupta, 1992; Semantic Scholar only); "The Effects of Latency, Occupancy, and Bandwidth in Distributed Shared Memory Multiprocessors" (Holt et al., 1995; Semantic Scholar only); the CP-AI-OR'03 job-shop paper (Danna, Rothberg, Le Pape; Semantic Scholar only; an ILOG technical report 03-004 version appeared only in a search-result summary).
- **The 2023 role change** (press release of 2023-01-02, in the `team.json` hint) was not re-fetched. The current titles are confirmed by the Gurobi bio and the 2026 press release.
- **Talks:** no transcript found or saved (agent 02's area). The September 2022 "Ask the Experts" webinar page has no transcript.
- **Students:** none found. Danna's supervisors come only from a search summary.

## Differences from the prior

1. **Overturned (partly):** prior method 5, "Few papers, mostly computational". Since October 2025 he has posted five sole-author research papers in eleven months (arXiv 2510.24429 to 2607.14483), after a 2008-2015 gap. Sole authorship before that occurred once (2007). (arXiv pages; DBLP)
2. **Deepened:** prior method 4, "models the solver handles badly ... large internal libraries". He confirms the library is "collected from customers and academic users over nearly two decades" and that many models are "pathological in some sense" because they arrive through support. For questions about typical performance he therefore turns away from it: biased-but-declared subsets (2025) and LLM-generated families (2026). (2604.16192, p. 9; 2510.24429, pp. 6-8)
3. **Deepened:** "one component switched off at a time". The team presolve study disables each reduction only in the master MIP and keeps sub-MIPs unchanged; the 2026 paper adds a degraded-baseline control. The difficulty-bracket format is credited to Achterberg and Wunderling, which answers prior uncertainty 3. Rothberg's own papers use shifted geometric means (1-second shift) and 10% win/loss thresholds, but no brackets and no seeds. (ZIB-Report 16-44, p. 3; 2607.14483v2, pp. 13-14)
4. **Deepened:** prior method 1 ("fit the algorithm to the machine"). The thesis abstract and the 1996 three-cause diagnosis are the evidence; the same reasoning reappears in 2025 ("The bottleneck for PDHG is memory bandwidth"). (OSTI 6363278; SISC 1996; 2510.24429, p. 9)
5. **Deepened:** prior method 2 (orderings judged empirically). The sourced numbers: "Contrary to popular belief" minimum local fill is better; AMMF gives about 25% less factorization work; the nested-dissection hybrid gives 39% better orderings at 2.7× the time. (SIMAX 1998; SISC 1998)
6. **Deepened:** prior method 3 and prior fact 3 (RINS, guided dives, polishing). Polishing is patented (sole inventor, filed 2006-03-17, granted 2014); it won the INFORMS Test of Time Paper Award (press release 2026); in 2026 he calls RINS "the most effective by far" of 52 Gurobi heuristics. "Became a CPLEX feature" was **not verified** in this run. (US 8,924,341 B2; Gurobi press release 2026-06-16; 2607.14483v2, p. 9)
7. **Confirmed and dated:** prior uncertainty 2 (career path). Intel Supercomputer Systems Division, Beaverton (1993-94 papers), then Silicon Graphics, Mountain View (1995 and 1998 papers), then the CPLEX team in 1997; current titles Chief Scientist and Chairman of the Board. (OSTI records; INFORMS profile; Gurobi bio)
8. **New:** his most-cited paper is a compiler and cache paper (ASPLOS 1991 with Lam and Wolf). He also has an AI-systems start (IJCAI 1989), architecture papers (ISCA 1993, SPAA 1994, IEEE TC 2003), and a TSP experimental-analysis paper with D. S. Johnson that overturned published constants (SODA 1996). (DBLP; zbMATH)
9. **New:** the v1-to-v2 reversal on PDHG reoptimization cost (E15), a retracted published claim. (arXiv:2607.14483 v1 against v2)
10. **New:** the 2026 evaluation doctrine for heuristics ("expand the efficient frontier", not averages) and the phase-by-phase evidence that root-node heuristics find most of the quality. (2607.14483v2, pp. 2, 7)
11. **New:** author order in the CPLEX and Gurobi papers is alphabetical, so the prior's framing of him as co-author of those reports cannot locate his contribution. Unresolved: prior uncertainty 1 (did he write Gurobi's barrier code?). No source settles it, although his 1996-1999 work on barrier, LP ordering and out-of-core Cholesky, and the 2025-26 crossover and barrier detail, show deep interior-point expertise.
12. **New:** no academic students were found. RINS first author Danna was reportedly supervised by Le Pape and Michelon; Rothberg's 2025-26 drafts were read by Gurobi colleagues (Achterberg, Luce, Torres Sanchez, Maes) and outside researchers (Lu, Kempke, Lahrs, Dutton). (4OR 2004 via search summary; acknowledgements)

## Sources

1. DBLP person 82/5663 "Edward Rothberg" (27 records), via sparql.dblp.org, fetched 2026-12-04, https://dblp.org/pid/82/5663.html. S
2. DBLP person 15/5276 "Edward E. Rothberg" (2 records), fetched 2026-12-04, https://dblp.org/pid/15/5276.html. S
3. Semantic Scholar author 2706158 and paper batch (counts, abstracts), fetched 2026-12-04, https://api.semanticscholar.org/graph/v1/author/2706158. S
4. Crossref API metadata for 30 DOIs listed in section 1.9, fetched 2026-12-04, https://api.crossref.org. S
5. Unpaywall open-access status for 17 DOIs, fetched 2026-12-04, https://api.unpaywall.org. S
6. zbMATH Open, 23 documents (abstracts and reviews by Noltemeier, Tewarson, Milaszewicz, Curteanu), fetched 2026-12-04, https://api.zbmath.org. S (abstracts reproduced there: P)
7. OSTI records 6363278 (thesis, STAN-CS-92-1459), 10159845, 448063, 125543, 46246, 87679, 6110564, 343676 (affiliations and abstracts), https://www.osti.gov. P (abstracts) / S (metadata)
8. Rothberg, "Concurrent Crossover for PDHG", 2025-10-28, arXiv:2510.24429 (full text read). P
9. Rothberg, "Backing PDHG into a Corner", 2025-11-17, arXiv:2511.13894 (full text read). P
10. Rothberg, "Hybridizing PDHG and Interior-Point Methods", 2026-03-03, arXiv:2603.03150 (full text read). P
11. Rothberg, "Empirical Asymptotic Runtime Analysis of Linear Programming Algorithms", 2026-04-17, arXiv:2604.16192 (full text read). P
12. Rothberg, "Using a MIP Solver as a PDHG-Based MIP Heuristic", v1 2026-07-16 and v2 2026-09-02, arXiv:2607.14483 (both versions read and compared). P
13. arXiv author search listing for "Rothberg, Edward", fetched 2026-12-04, https://arxiv.org/search/?query=Rothberg%2C+Edward&searchtype=author. S
14. Achterberg, Bixby, Gu, Rothberg, Weninger, "Presolve Reductions in Mixed Integer Programming", ZIB-Report 16-44, 2016-12-09, https://opus4.kobv.de/opus4-zib/frontdoor/index/index/docId/6037 (full text read). P
15. Same authors and title, INFORMS J. Comput. 32(2):473-506, 2020, DOI 10.1287/ijoc.2018.0857 (abstract). P
16. Rothberg, "Exploiting the memory hierarchy in sequential and parallel sparse Cholesky factorization", Stanford STAN-CS-92-1459, 1992-11, OSTI 6363278 (abstract). P
17. Rothberg, Gupta, "An Efficient Block-Oriented Approach to Parallel Sparse Cholesky Factorization", SISC 1994, DOI 10.1137/0915085 (abstract). P
18. Rothberg, "Performance of Panel and Block Approaches to Sparse Cholesky Factorization on the iPSC/860 and Paragon Multicomputers", SISC 1996, DOI 10.1137/S106482759426715X (abstract). P
19. Rothberg, Schreiber, "Efficient Parallel Sparse Cholesky Factorization", PP95 (zbMATH 0836.65033 abstract). P
20. Hendrickson, Rothberg, "Improving the Run Time and Quality of Nested Dissection Ordering", SISC 1998, DOI 10.1137/S1064827596300656 (abstract). P
21. Rothberg, Eisenstat, "Node Selection Strategies for Bottom-Up Sparse Matrix Ordering", SIMAX 1998, DOI 10.1137/S0895479896302692 (abstract). P
22. Rothberg, Hendrickson, "Sparse Matrix Ordering Methods for Interior Point Linear Programming", IJOC 1998, DOI 10.1287/ijoc.10.1.107 (abstract). P
23. Rothberg, Schreiber, "Efficient Methods for Out-of-Core Sparse Cholesky Factorization", SISC 1999, DOI 10.1137/S1064827597322975 (abstract). P
24. Johnson, McGeoch, Rothberg, "Asymptotic Experimental Analysis for the Held-Karp Traveling Salesman Bound", SODA 1996 (zbMATH 0845.90123 abstract). P
25. Lustig, Rothberg, "Gigaflops in linear programming", ORL 1996, DOI 10.1016/0167-6377(96)83270-6 (metadata and keywords only). S
26. Bixby, Fenelon, Gu, Rothberg, Wunderling, "MIP: Theory and Practice - Closing the Gap", 2000, DOI 10.1007/978-0-387-35514-6_2 (zbMATH review by H. Noltemeier). S
27. Bixby, Fenelon, Gu, Rothberg, Wunderling, "Mixed-Integer Programming: A Progress Report", 2004, DOI 10.1137/1.9780898718805.ch18 (zbMATH 1152.90542 abstract). P
28. Bixby, Rothberg, "Progress in computational mixed integer programming - A look back from the other side of the tipping point", Ann. OR 2007, DOI 10.1007/s10479-006-0091-y (metadata only; not read). S
29. Danna, Rothberg, Le Pape, "Exploring relaxation induced neighborhoods to improve MIP solutions", Math. Program. 2005, DOI 10.1007/s10107-004-0518-7 (metadata only; not read). S
30. Rothberg, "An Evolutionary Algorithm for Polishing Mixed Integer Programming Solutions", IJOC 2007, DOI 10.1287/ijoc.1060.0189 (abstract). P
31. Rothberg (inventor), US 8,924,341 B2, filed 2006-03-17, granted 2014-12-30, https://patents.google.com/patent/US8924341 and USPTO PDF (read). P
32. Chen, Pan, Holzer, Rothberg, Ma, Veeramany, IEEE TPWRS 36(1):292-302, 2021, DOI 10.1109/TPWRS.2020.3005407 (abstract). P
33. Lam, Rothberg, Wolf, "The Cache Performance and Optimizations of Blocked Algorithms", ASPLOS-IV 1991, DOI 10.1145/106972.106981 (metadata only). S
34. Rothberg, Singh, Gupta, ISCA 1993, DOI 10.1145/165123.165126 (metadata and OSTI affiliation). S
35. Rothberg, Gupta, IJCAI 1989 parallel ATMS (zbMATH 0707.68087 review by N. Curteanu). S
36. Rothberg, Gupta, Ng, Peyton, ORNL CONF-9206185-2, 1992, OSTI 10159845 (abstract). P
37. Hendrickson, Rothberg, "Effective Sparse Matrix Ordering: Just Around the BEND", SAND-97-0176C, 1997, OSTI 448063 (abstract). P
38. Gurobi Optimization, "Gurobi's Research Leadership Recognized Across Leading Scientific Organizations", press release, 2026-06-16, https://www.gurobi.com/company/newsroom/gurobi-s-research-leadership-recognized-across-leading-scientific-organizations (Rothberg quote). P (quote) / S (release)
39. Gurobi Optimization, "Ask the Experts: Geek Out On MIP with Gurobi's R&D Leaders" (Rothberg bio), webinar dated 2022-09-01, https://www.gurobi.com/resources/webinar-events/ask-the-experts-geek-out-on-mip-with-gurobis-rd-leaders. S
40. INFORMS, "Gurobi Optimization" industry profile (undated; Rothberg listed as COO, so 2015 or earlier), https://www.informs.org/Impact/O.R.-Analytics-Success-Stories/Industry-Profiles/Gurobi-Optimization. S
41. Michael Trick, "Further workshops at INFORMS Practice", Operations Research Blog, April 2009, https://mat.tepper.cmu.edu/blog/index.php/2009/04/. S
42. Danna, "Integrating local search techniques into mixed integer programming", 4OR 2(4):321-324, 2004, DOI 10.1007/s10288-004-0042-x (metadata; supervisors only via search summary). S
43. IJOC Test of Time Papers page and editor's notes 37(6) and 38(1), https://pubsonline.informs.org/page/ijoc/test-of-time (403; known only through a WebSearch summary; not read). S
44. ZIB OPUS search for "Rothberg" (records 6037 and 7262), fetched 2026-12-04, https://opus4.kobv.de/opus4-zib. S
45. WebSearch result summary on Rothberg's career pages (pointed to theorg.com: Intel 1993-94 and SGI 1994-97; low reliability; used only as agreement with OSTI). S
46. Gurobi blog "Mathematical optimization: past, present and future" (fragment only; date unreliable), https://www.gurobi.com/resources/blog/mathematical-optimization-past-present-and-future. S
47. Prior snapshot `00-prior.md` (a record of belief, not a source; used only for the "Differences" section). n/a
