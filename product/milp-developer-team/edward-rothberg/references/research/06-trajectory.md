# Edward Rothberg: research trajectory (research agent 06)

- Researcher: Edward (Ed) Rothberg. DBLP 82/5663 (27 records, 1989–2020) and 15/5276 "Edward E. Rothberg" (2 records, 1991 and 1996)
- Dimension: 06, research trajectory (timeline, lineage, turns and what triggered them, entry and exit timing, latest activity)
- Research date: 2026-12-04
- Sources consulted: 58 (S1–S58 below; 40 primary, 18 secondary). WebSearch calls: 4 of the 5 allowed. Everything else came by curl, WebFetch, the DBLP SPARQL endpoint (`scripts/dblp_works.py`), the OSTI.GOV, Crossref, Semantic Scholar and arXiv APIs, and caption downloads with yt-dlp
- Prior snapshot: `00-prior.md` was read first. It records belief, it is not a source, and nothing below rests on it
- Local corpus: `references/sources/` held no user-supplied material (only `.gitkeep` files and `RESOURCES.md`), so no finding here is "from user-supplied material"
- Transcript excerpts saved by this agent in `../sources/talks/` (each has a header with URL, upload date, caption type and recogniser errors): `simons-2013-parallelism-lp-mip.excerpt.transcript.txt`, `fireside-2019-opex-academy.excerpt.transcript.txt`, `dsc-podcast-2019-mip.excerpt.transcript.txt`, `giant-lps-2025-webinar.excerpt.transcript.txt`, `subject-to-achterberg-2023.rothberg-passages.excerpt.transcript.txt`

### How the evidence was gathered, and what failed

- **Publication record.** DBLP through its SPARQL endpoint (S1). Crossref metadata for 24 DOIs, with affiliations and abstracts where the publisher deposited them. The OSTI.GOV API (S2) supplied the affiliations printed on the 1992–1998 conference papers, the record of the thesis report, a 1994 ISMP talk abstract and a 2022 patent. Semantic Scholar returned no abstracts. The arXiv API lists no preprint under au:Rothberg_E (S58).
- **Career facts.** Rothberg's own INFORMS profile of Gurobi (S36, about 2013). Gurobi press releases of 2015, 2023 and 2026 (S37–S41). The author biography in the IEEE TC paper of 2003 (S28), read in the PDF that co-author M. Chaudhuri hosts. Trick's blog post of 2008 with Lustig's comment (S48).
- **Others' accounts.** Bixby's Optima 101 interview (S49, PDF pp. 3–4 read). Two Bixby caption transcripts that the lp-team agent had saved (S50, S51), read here. Achterberg's 2023 interview (S52), captions fetched here.
- **His own voice.** Four talks with captions: the 2013 Simons talk (uploaded subtitles, S42), the 2019 fireside chat and podcast (automatic captions, S44, S45), and the 2025 webinar (automatic captions, S47).
- **What failed.**
  - The Mathematics Genealogy Project returns 0 records for the family name Rothberg (searched 2026-12-04, S54).
  - The thesis full text was not read. DTIC showed "Under Maintenance", Stanford's CS-TR server did not answer, and SearchWorks sits behind a bot wall, which was not bypassed.
  - INFORMS PubsOnline (the IJOC Test of Time page and the editor's note of November 2025) returned a Cloudflare challenge (403), which was not bypassed.
  - IBM's CPLEX documentation returned 403.
  - Google Patents answered curl with 503. It was read once, through WebFetch's model summary.
  - The old Gurobi bio page (www-old.gurobi.com) no longer resolves.
  - ZIB OPUS returned an HTML stub instead of the 2016 presolve report.

### Tag legend

- **[stated]**: his own words. These are abstracts that argue a position, his talks, his INFORMS profile, and his quotes in press releases.
- **[practice]**: what he did, from dated records: papers and the affiliations printed on them, code that shipped in a benchmark suite, a patent.
- **[observed]**: what others said about him (Bixby, Achterberg, Lustig, Trick, Gurobi releases, video hosts and descriptions).
- **[inferred]**: my reading. It is not evidence.
- **P / S**: primary or secondary.
- **Caption text**: YouTube captions, automatic unless the source line says "uploaded subtitles". Not speaker-checked. Quoted verbatim, recogniser errors included, with the `[[t M:SS]]` marker of the segment.

---

## 0. The trajectory in one paragraph [inferred, built from §§1–7]

Rothberg's career ran down the chain from the machine to the customer.

- **1989**: parallelizing an AI tool on a 16-processor shared-memory machine.
- **1990–92**: sparse Cholesky factorization tuned to caches and multiprocessors. This was his thesis.
- **1993–94**: the same subject at an MPP vendor (Intel).
- **1995–97**: a workstation vendor (SGI) whose push into the airline market put his parallel factorization inside CPLEX's barrier LP code.
- **1997–2005**: he joined CPLEX in 1997 and led its R&D from 1998 to 2005, the years in which MIP became the product's core. His own research turned to finding good MIP solutions with MIP itself: RINS (2003–05) and solution polishing (2007).
- **about 2006–08**: two years on an ILOG application product.
- **2008 onward**: he co-founded Gurobi and was its COO, then CEO (2015), then Chairman and Chief Scientist (2023). He kept a hand in solver components: the presolve papers, the NoRel heuristic and a power-grid patent.
- **2025**: he went back to where he started, parallel linear algebra for LP, to judge GPUs and first-order methods.

Each turn followed a change of employer or market, not a theoretical result. His own retrospective summary (2019, caption text) is that he moved from being "a sort of a pure linear algebra person" to "using algebra more as a tool rather than as the end goal" (S44 [[t 17:36]]).

---

## 1. Dated timeline

| Date | Event | Tag | Source |
|---|---|---|---|
| 1986 | BS in mathematical and computational sciences, Stanford | [observed] P (author bio) | S28; host's introduction in S45 [[t 0:43]] |
| 1989 | First paper: a parallel ATMS (assumption-based truth maintenance system, an AI tool) on the Encore Multimax, "a 16 node shared-memory multiprocessor", with Anoop Gupta. Stanford TR May 1989; IJCAI 1989 pp. 199–205. Footnote: DARPA contract N00014-87-K0828; "Edward Rothberg is also supported by an Office of Naval Research graduate fellowship" | [practice] P | S3 |
| 1989 | MS in computer science, Stanford | [observed] P | S28 |
| 1990 | Turn to sparse matrix factorization: *Techniques for improving the performance of sparse matrix factorization on multiprocessor workstations*, Supercomputing '90, with Gupta | [practice] P | S5 |
| 1991 | *The Cache Performance and Optimizations of Blocked Algorithms*, ASPLOS IV, with Monica Lam and Michael Wolf. *Efficient sparse matrix factorization on high performance workstations — exploiting the memory hierarchy*, ACM TOMS 17(3), Sept 1991, with Gupta (affiliation Stanford) | [practice] P | S4, S6 |
| Jun–Jul 1992 | IMACS conference paper with Gupta and Esmond Ng and Barry Peyton (Oak Ridge): parallel blocked left-looking sparse Cholesky whose primitives are matrix-matrix operations. Parallel Computing 18(7): the triangular-solve bottleneck of parallel ICCG | [practice] P | S8, S7 |
| Nov 1992 | Thesis report STAN-CS-92-1459, *Exploiting the memory hierarchy in sequential and parallel sparse Cholesky factorization*, 168 pp. | [practice] P | S9 |
| 1992 or 1993 | PhD in computer science, Stanford. "finished in 1992" in his own words; 1993 in the IEEE TC biography (see Contradictions) | [stated] / [observed] | S44 [[t 16:56]]; S28 |
| (later, undated) | The thesis code is the SPLASH-2 CHOLESKY kernel: "The implementation contained in SPLASH-2 is described in:" his thesis | [observed] S | S10 |
| May 1993 | ISCA '93 paper with J. P. Singh and Gupta; Rothberg's affiliation: Intel Supercomputer Systems Division, Beaverton, Oregon | [practice] P | S11, S2 |
| Nov 1993 | Supercomputing '93: a 2-D block (subblock) parallel sparse Cholesky, affiliation Intel SSD. Journal version: SIAM J. Sci. Comput. 15(6), Nov 1994 | [practice] P | S12, S2 |
| Dec 1993 | Int. J. High Speed Computing 5(4): left-looking, right-looking and multifrontal methods on hierarchical-memory machines | [practice] P | S13 |
| 1993–94 (Bixby's account) | "Ed's first job after Stanford was Intel, and he implemented a parallel MIP code for them." No paper corroborates the MIP code | [observed] S | S49 p. 3 |
| Aug 1994 | ISMP 1994 (Ann Arbor) talk abstract with D. S. Johnson, J. Bentley and L. McGeoch: running time against tour quality for TSP heuristics | [practice] P | S16 |
| 1994 | SPAA '94 with Singh and Gupta: modelling communication in parallel algorithms | [practice] P | S14 |
| Nov 1994 | Supercomputing '94 with Robert Schreiber (NASA Ames RIACS), affiliation still Intel SSD: block-mapping heuristics, "nearly 3.2 billion floating point operations per second ... on a 196-node Paragon system" | [practice] P | S15, S2 |
| Feb 1995 | SIAM Parallel Processing '95 with Schreiber. Affiliation now Silicon Graphics, Inc., Mountain View | [practice] P | S17, S2 |
| Jul 1995 | Parallel Computing 21(7), sole author: sparse triangular solves on distributed-memory machines | [practice] P | S18 |
| Jan 1996 | SODA '96 with Johnson and McGeoch (Rothberg at SGI): the Held–Karp bound computed "exactly using the Simplex method and appropriate separation algorithms" for N up to 30,000 or more | [practice] P | S19, S2 |
| Feb 1996 | *Gigaflops in linear programming*, Operations Research Letters 18(4), with Irvin J. Lustig | [practice] P (not read) | S20 |
| May 1996 | SIAM J. Sci. Comput. 17(3), sole author: iPSC/860 against Paragon, 1.7 Gflops on 128 Paragon nodes | [practice] / [stated] P | S21 |
| mid-1990s (Bixby's account) | SGI–CPLEX partnership. "We could link into CPLEX Ed's parallel barrier, which was the first parallel barrier, with all his knowledge of Cholesky." Around 40× faster than OSL on airline fleet models during a merger's due diligence | [observed] S | S49 p. 3; S50 (chapter 1:27:18) |
| Mar 1997 | SIAM PP '97 with Bruce Hendrickson (Sandia): *Effective Sparse Matrix Ordering: Just Around the BEND* | [practice] P | S22 |
| 1997 | "He joined the CPLEX Development Team in 1997" (ILOG had bought CPLEX that year) | [stated] P | S36; S49 p. 4 |
| 1998 | Three ordering papers: SIAM J. Sci. Comput. 20(2) with Hendrickson (OSTI lists him at SGI), SIAM J. Matrix Anal. Appl. 19(3) with Stanley Eisenstat, and INFORMS J. Comput. 10(1) with Hendrickson (his affiliation: ILOG, Inc., Mountain View) | [practice] P | S23–S25 |
| 1998 | "tong hao gu and ed rothford sat down and rewrote the c plex mixed integer programming code in 1998" (Bixby, caption text). In Optima: "CPLEX 6.5 was a 10 times improvement" | [observed] S | S51 line 363; S49 p. 4 |
| 1998–2005 | "led the team as senior director of CPLEX R&D from 1998 through 2005" | [stated] P | S36 |
| Jan 1999 | SIAM J. Sci. Comput. 21(1) with Schreiber: out-of-core sparse Cholesky. His last sparse linear algebra paper | [practice] P | S26 |
| 2000 (IFIP conference volume) | *MIP: Theory and Practice — Closing the Gap* (five CPLEX authors; ILOG CPLEX Division, Incline Village, Nevada) | [practice] P | S27 |
| Jan–Aug 2002 | IEEE TC manuscript received 23 Jan 2002, accepted 27 Aug 2002. Biography: "He manages the development of the CPLEX mathematical programming package for ILOG, Inc." | [observed] P | S28 |
| 24 Apr 2003 → 21 May 2004 | RINS and guided dives with Emilie Danna and Claude Le Pape: received 24 Apr 2003, accepted 16 Mar 2004, online 21 May 2004, issue Jan 2005 | [practice] P | S30 |
| 2004 | *Mixed-Integer Programming: A Progress Report*, The Sharpest Cut (Crossref affiliation: ILOG) | [practice] P (not read) | S29 |
| 2005 | His CPLEX leadership ends; Gu "led the CPLEX R&D team from 2005 through 2008" | [stated] P | S36 |
| 2005 (Achterberg's memory) | "Ed had a talk exactly about rinse" at a MIP workshop | [observed] S, unverified | S52 [[t 57:48]] |
| about 2006–2008 | Off CPLEX, on ILOG's "FPO product" (Lustig, Apr 2008). When Achterberg joined CPLEX, "he was working on a different project with with some chip manufacturing process" (caption) | [observed] S | S48; S52 [[t 40:21]] |
| 10 Jan 2007 | *Progress in computational mixed integer programming — A look back from the other side of the tipping point*, Annals of OR 149, with Bixby (online) | [practice] P (not read) | S31 |
| Nov 2007 | *An Evolutionary Algorithm for Polishing Mixed Integer Programming Solutions*, INFORMS J. Comput. 19(4), sole author, affiliation ILOG, Sunnyvale | [practice] P | S32 |
| early 2008 | Leaves ILOG. Trick, 13 Apr 2008: Bixby, Rothberg and Gu "have left CPLEX in the last few months", corrected the same evening: "Ed Rothberg was not on the CPLEX team when he left ILOG." Bixby: "Gu and Ed literally within 3 or 4 weeks started working together." | [observed] S | S48; S49 p. 4 |
| 2008 | Co-founds Gurobi with Gu and Bixby. COO from founding until 2015 | [stated] P; [observed] S | S36; S38 |
| 2009 | "the Gurobi developers produced the first version of their solver in 2009" | [stated] P | S36 |
| about 2013 | INFORMS profile written as COO: the Gurobi MIP solver "has improved by more than a factor of 20 (when measured over a broad test set)" since the first release | [stated] P | S36 |
| 24 Oct 2013 | Simons Institute talk, *Parallelism in Linear and Mixed Integer Programming* | [stated] P | S42 |
| 16–17 Oct 2014 | RAMP 2014 paper *Multi-Row Presolve Reductions in Mixed Integer Programming* with Achterberg, Bixby, Gu and Weninger (Gurobi, Houston) | [practice] P | S33 |
| 3 Sep 2015 | Becomes CEO; Bixby moves to Chief Strategy Officer | [observed] S | S37 |
| 3 May 2019 | Priority date of US 11,418,030, *Fast simultaneous feasibility testing and applications for electrical power grids* (Holzer, Chen, Pan, Rothberg; assignee Battelle/PNNL) | [practice] P | S35 |
| before Aug 2023 (Achterberg's account) | NoRel heuristic: "nice idea from Ed rothberg who implemented that initially and then we extended it" (caption). The release that introduced NoRel was not verified (see Gaps) | [observed] S | S52 [[t 59:42]]; S53 |
| 14 May, 16 Sep, 7 Nov 2019 (upload dates) | As CEO: a short clip on why data scientists should use MIP, the Opex Analytics fireside chat, the Data Science Central podcast | [stated] P | S43, S44, S45 |
| Apr 2020 | *Presolve Reductions in Mixed Integer Programming*, INFORMS J. Comput. 32(2), five authors, his affiliation Gurobi Optimization, Beaverton, Oregon. His last paper in DBLP | [practice] P | S34, S1 |
| 21 Aug 2020 | Webinar *How to Exploit Parallelism in Linear Programming and Mixed-Integer Programming* (described as by the CEO; not transcribed) | [stated] P (metadata only) | S46 |
| 16 Aug 2022 | US 11,418,030 B2 issues | [practice] P | S35 |
| 2 Jan 2023 | Chairman of the Board and Chief Scientist; Duke Perrucci becomes CEO | [observed] S; quote [stated] | S38 |
| 17 Aug 2023 | Achterberg interview: Rothberg as a source of ideas at CPLEX off-sites, NoRel credited to him | [observed] S | S52 |
| 20 Mar 2025 | Webinar *New Options for Solving Giant LPs*: PDHG on GPUs against barrier, his latest talk found | [stated] / [practice] P | S47 |
| Nov 2025 | IJOC 37(6), "Note from the Editor" (A. E. Smith), pp. iii–iv. A search summary says it announces the Test of Time awards; not read | [observed] S, unverified | S55, S56 |
| 16 Jun 2026 | Gurobi announces that he "was recently honored with the INFORMS Test of Time Paper Award" for the polishing paper, and quotes him | [observed] S; quote [stated] | S39 |
| Sep–Nov 2026 | Gurobi Summits (Las Vegas 22–23 Sep, Prague 13–14 Oct), the State of Optimization report (28 Oct) and Gurobi 14.0 (17 Nov). Rothberg is not named in any of these releases; the 14.0 release quotes CTO Oliver Bastert and CEO Duke Perrucci | [observed] S | S40, S41 |

---

## 2. Lineage

- **Degrees** [observed, P (author bio)]: BS in mathematical and computational sciences (1986), MS in computer science (1989) and PhD in computer science (1993 in the biography; see Contradictions), all from Stanford (S28). A podcast host read out the same three degrees in 2019 (S45 [[t 0:43]], caption).
- **Advisor**: Anoop Gupta [inferred]. Gupta co-authored every Stanford-era paper in DBLP except the ASPLOS 1991 paper with Lam and Wolf (S3, S5–S8), and four more published after the move to Intel (S11–S14). The IJCAI 1989 footnote credits a DEC faculty award to him alongside Rothberg's ONR fellowship (S3). The thesis signature page was not read, and the Mathematics Genealogy Project has no record (S54), so the advisor is not confirmed from a primary record.
- **Collaborators by period** [practice, P, from S1, S2 and the affiliations in S11–S34]:
  - Stanford, 1989–92: Gupta; Jaswinder Pal Singh; Monica Lam and Michael Wolf (compilers, ASPLOS 1991); Esmond Ng and Barry Peyton (Oak Ridge).
  - Intel, 1993–94: Robert Schreiber (NASA Ames RIACS); Singh and Gupta again.
  - SGI, 1995–97: Irvin Lustig (CPLEX); Bruce Hendrickson (Sandia); Stanley Eisenstat; David S. Johnson (AT&T Bell Labs), Lyle McGeoch (Amherst) and Jon Bentley.
  - ILOG, 1997–2007: Bixby, Mary Fenelon, Zonghao Gu and Roland Wunderling; Danna and Le Pape. The 2003 IEEE TC paper with Chaudhuri, Heinrich, Holt, Singh and Hennessy is an architecture study from the Stanford circle; his part in it is not stated in the text read.
  - Gurobi, 2008–: Achterberg, Bixby, Gu and Dieter Weninger (presolve); Jesse Holzer, Yonghong Chen and Feng Pan (PNNL and MISO; patent).
- **Students** [gap]: no doctoral student, academic appointment or supervision record was found. His career after 1992 was entirely in industry (S2, S28, S36–S38).
- **Who sought him out** [observed, S]: Achterberg says a main reason he joined Gurobi was to work again with Gu "and to also work for the first time" with Rothberg, whom he knew from CPLEX off-site meetings as one of the main contributors of new ideas (S52 [[t 45:03]], caption). Bixby's account of how Gurobi started: Gu and Rothberg were planning a company, and Bixby asked to join (S49 p. 4; S50, "Ed and goo decided to leave and actually they had gotten together and had in mind to found what turned out to", file line 403).

---

## 3. Turns and what triggered them (each as a fork)

### T1. Parallel AI → parallel sparse linear algebra (1989 → 1990)

- **Situation.** As a Stanford student in Gupta's DARPA-funded group, his first project parallelized the ATMS. The abstract's method: "We begin with a highly efficient sequential version written in C and then extend this version to allow parallel execution on the Encore Multimax, a 16 node shared-memory multiprocessor." The paper ends on "the factors which limit the available speedup" (S3) [practice, P].
- **Options at the time.** Keep parallelizing AI workloads, or move to a computation whose data reuse can be engineered.
- **What he did.** From Supercomputing '90 to the thesis, every paper is sparse factorization, cache behaviour or multiprocessor architecture (S1, S4–S8).
- **What came of it.** The thesis (Nov 1992, S9) and a kernel that the SPLASH-2 benchmark suite later shipped (S10).
- **His later explanation.** None found for leaving the ATMS. In 2019 he said only that his PhD "was in parallel sparse cholesky factorization" (S44 [[t 16:56]], caption).
- **[inferred]** The habit in the 1989 abstract (start from the most efficient sequential code, then parallelize) returns as his first condition in 1996: "(1) parallel factorization methods must be based on more efficient sequential methods" (S21).

### T2. University → an MPP vendor; shared memory → distributed memory (1992/93 → 1994)

- **Situation.** His first job after the thesis was at Intel's Supercomputer Systems Division in Beaverton (affiliations May 1993 to Nov 1994: S2, S11, S12, S15; Bixby, S49 p. 3).
- **What he did.** He pursued 2-D block decompositions at a time when, by his own abstract, "little progress has been made in producing a practical subblock method" (S12). With Schreiber he fixed the load imbalance with block-remapping heuristics: a 20% gain and about 3.2 Gflops on a 196-node Paragon (S15, S17).
- **His later framing, 1996** [stated, P]. The poor parallel performance was an artefact of three conditions that "have in fact already been addressed": efficient sequential kernels, communication bandwidth, and test matrices that "should be more representative of the sizes of matrices people would factor on large parallel machines" (S21).
- **Not corroborated.** Bixby says Rothberg wrote a parallel MIP code for Intel (S49 p. 3). No paper or other source confirms it.

### T3. Sparse linear algebra → LP and the barrier method (SGI, 1995–97)

- **Situation.** By February 1995 he was at Silicon Graphics, Mountain View (S2, S17). Bixby gives the market context: SGI's marketing was trying to get into the airline industry (S50, file line 199, caption: "working with SGI and their marketing department and they were trying to get into the airline industry"). CPLEX could not displace IBM hardware and OSL at the airlines, because OSL was fast enough for them (S49 p. 3).
- **Options at the time.** Stay a factorization and ordering specialist, or put the factorization to work on a customer-facing optimization problem.
- **What he did: both.**
  - A parallel barrier for CPLEX on SGI machines: Lustig and Rothberg 1996 (S20); Bixby calls it "the first parallel barrier" (S49 p. 3).
  - Orderings for the factorization: the nested dissection / minimum degree hybrid with Hendrickson (S22, S23), minimum local fill with Eisenstat (S24), and orderings for interior-point LP (S25).
  - Out-of-core factorization, motivated by "large problems that arise in interior-point algorithms for linear programming" (S26).
  - Experimental TSP work with Johnson and McGeoch, where the LP relaxation is solved by simplex with separation (S16, S19).
- **What came of it** [observed]. Bixby: "our parallel barrier code running on SGI was around 40 times faster", but the airlines adopted it only when merger due diligence made speed decisive (S49 p. 3; S50 chapter 1:27:18, "Entering the airline industry thanks to an efficient interior-point code written by Ed Rothberg"). Bixby recalls only uncertainly which airlines were merging: "I think it was American" (S49).
- **His later explanation** [stated, P, caption]. After graduating he looked at what domains use linear algebra. LP and MIP "are just incredibly heavy users of linear algebra", and he moved from being "a sort of a pure linear algebra person" to "using algebra more as a tool rather than as the end goal" (S44 [[t 17:20]]–[[t 17:36]]). Of sparse linear algebra he asked "what what what business value does that" have, against optimization, where one sees the whole chain up to the customer application (S44 [[t 18:46]]). In 2025 he pointed back to the 1996 paper as the earlier way to parallelize LP, "about using a barrier solver on a modestly parallel CPU" (S47 [[t 2:53]]).

### T4. LP → MIP inside CPLEX (1997/98 → 2005)

- **Situation.** He joined CPLEX in 1997 (S36). Bixby: the MIP code "was a kind of creeping along"; it "took off really when Ed Rothberg and Zonghao Gu came on board. That was really the CPLEX 6.5 story" (S49 p. 3). The co-authored chapter of 2000 states the field-level situation: "until recently, relatively little of that work has made it into the commercial codes used by practitioners. That situation has now changed." (S27, Springer abstract).
- **What he did** [observed, S]. Bixby: "Ed put on the node presolve and started putting in the probing stuff. Also started putting in the bounds strengthening stuff". Cuts and most of presolve were Gu's (S49 p. 4). Bixby in 2021, in caption text: the two "sat down and rewrote the c plex mixed integer programming code in 1998" (S51 line 363).
- **His role** [stated, P]. He ran CPLEX R&D as senior director from 1998 through 2005 (S36). In 2002 his biography says he "manages the development of the CPLEX mathematical programming package" (S28).
- **His own explanation.** None found in his own words, beyond the co-authored progress reports (S27; S29 and S31 not read).

### T5. Solver components → finding good solutions with MIP itself (2003 → 2007)

- **Situation, as the RINS abstract puts it** [stated, joint, P]. Local search "relies extensively on the notion of a solution neighborhood, and this neighborhood is almost always tailored to the structure of the particular problem being solved", while "A MIP model typically conveys little information about the underlying problem structure." (S30).
- **Options at the time.** Problem-specific metaheuristics outside the solver, or domain-independent neighbourhoods built from what the MIP and its relaxation already contain.
- **What he did.**
  - RINS and guided dives, measured against default CPLEX MIP and against local branching (S30). Received 24 April 2003, while he led CPLEX R&D.
  - Then, as sole author, polishing: "coarse-grained approaches to mutating and combining MIP solutions, both built within a large-neighborhood search framework", integrated into branch-and-bound. The abstract stresses: "In contrast to most evolutionary algorithms, our polishing heuristic is domain-independent, requiring no structural information about the underlying combinatorial problem, above and beyond the information contained in the original MIP formulation." (S32).
- **What came of it.** The INFORMS Test of Time Paper Award for the polishing paper, announced by Gurobi on 16 June 2026 (S39). Gurobi's own heuristics carried the line forward: Achterberg names RINS as "the prime example" of the large-neighbourhood heuristics in Gurobi, and the NoRel heuristic, which works before or without the root relaxation, was Rothberg's first implementation (S52 [[t 57:27]], [[t 59:42]]; S53). Bixby, 2023 caption: on incumbent improvement "Ed rothberg has played such an integrate role in that" (S50, line 459).
- **His later explanation, 2026** [stated, P]: "My work focused on the solutions side—opening up problems normally considered out of bounds for MIP, all while staying within that powerful and flexible framework." (S39).

### T6. Off the solver, onto an application product (about 2006 → 2008)

- **What he did** [observed, S]. Lustig, April 2008: "Ed Rothberg has not been working on CPLEX for 2 years. Both of them had been working on ILOG’s FPO product." (S48). Achterberg independently says that when he started at CPLEX, Rothberg was on "a different project with with some chip manufacturing process" (S52 [[t 40:21]], caption). Bixby's last ILOG role was general manager of ILOG's Semiconductor Business Division (S36).
- **[inferred]** FPO was a semiconductor-fab product. The expansion of the acronym is not confirmed.
- **What came of it.** Unknown. No paper, talk or statement of his about this period was found (Gaps). The polishing paper (Nov 2007) still carries an ILOG affiliation (S32).

### T7. ILOG → Gurobi (2008)

- **Situation** [observed, S]. Bixby's reason for leaving was that MIP "was never a strategic product for ILOG". He adds, "Now I can't speak 100% for Ed and Gu, so I shouldn't." (S49 p. 4). Trick reports the departures as having left the field "in a tremendous state of flux" (S48).
- **Options at the time.** Join another solver vendor or found a company.
- **What he did.** He co-founded Gurobi with Gu and Bixby and served as COO from 2008 to 2015 (S36, S38).
  - His own description [stated, P, S36]: "Being faced with a blank slate in 2008 was both a blessing and a curse for the Gurobi founders." The first version came out in 2009, "built to exploit the characteristics of modern multi-core architectures".
  - The Python decision [stated, P, caption]. With the three founders "writing code as quickly as we could", the choice was a Python interface now or a modelling language of their own put on a road map, and "necessity played a bigger role as well" (S44 [[t 35:37]]–[[t 35:53]]).
- **His stated rationale** [stated, P]. Gurobi was "founded on the principle that a company that is focused on the business of optimization can do a better job of serving the needs of optimization users" (S36).

### T8. Executive, still hands-on (2008 → 2022)

- **Roles.** COO 2008–2015; CEO from 3 Sep 2015 (S37).
- **Technical work in those years** [practice, P]:
  - The 2013 Simons talk, with his own measurement protocol (S42).
  - Co-author of the multi-row presolve paper (2014, S33) and the presolve paper (2020, S34).
  - The NoRel heuristic (S52).
  - A power-grid feasibility-testing patent with PNNL and MISO, priority 2019-05-03 (S35).
  - Talks on parallelism and on MIP with machine learning (S43–S46).
- **2 January 2023** [stated, P]: "I felt the time is right to evolve my role and make this change." The release says he would continue "to shape the company’s strategic product direction, as Gurobi’s Chief Scientist" (S38).

### T9. Back to parallel LP, now on GPUs (2025)

- **Trigger** [stated, P, caption]. "interest for this has actually been sparked recently by a paper from some folks at Google" (S47 [[t 0:03]]), that is, the PDLP paper (arXiv 2106.04756, submitted 9 June 2021, S57).
- **What he did** [practice, P].
  - Profiled where barrier time goes on "our standard LP test set" (S47 [[t 5:49]]).
  - Built a per-model cost model: factorization flops times about 100 barrier iterations, against matrix-vector products times about 10,000 PDHG iterations.
  - Measured PDHG iterations per second against memory bandwidth on CPUs and on a Grace Hopper GPU.
  - Tested NVIDIA's GPU sparse factorization inside barrier, and an iterative solver inside barrier.
  - Analysed what tolerances mean after unscaling (S47).
- **Two method remarks** [stated].
  - On his own evidence: "people formulate models that they can solve", so the test set leaves out the models no method can yet solve (S47 [[t 11:40]]).
  - On others' GPU claims, which compared "the absolute fastest most recent GPU against CPUs that are you know fairly low and three or four years old" (S47 [[t 13:46]]).
- **What came of it.**
  - In March 2025: "we have no GPU binary" (S47 [[t 58:07]]).
  - Gurobi 14.0 (17 Nov 2026) advertises "Expanded PDHG capabilities" with "improved CPU and GPU performance and concurrent crossover" and "a new PDHG-based MIP heuristic" (S40). The release does not mention Rothberg; his share in it is unknown.
- **His framing** [stated, caption]. This is "my only foray into the world of you know trying to push things Beyond modest parallelism" (S47 [[t 59:09]]), and "I think it's still premature for me to render an opinion" (S47 [[t 59:34]]). On GPUs for MIP, he answered that general-purpose MIP solving on GPUs is going to be hard (S47 [[t 1:00:20]]–[[t 1:00:40]], paraphrase).

---

## 4. Entry and exit timing relative to the consensus

The tags matter here: the inferred entries are my reading only.

- **Subblock parallel sparse Cholesky (1993): early** [stated, P]. He entered before a practical method existed ("little progress has been made in producing a practical subblock method", S12).
- **Distributed-memory sparse Cholesky (1996): against the prevailing pessimism** [stated]. Starting from the observation that sparse Cholesky "has historically achieved extremely low performance on distributed-memory multiprocessors", he argued that the obstacles were already gone (S21).
- **Fill-reducing orderings (1996–98): against the consensus, on evidence** [stated, P].
  - "Contrary to popular belief, we find that minimum local fill produces significantly better orderings than minimum degree, albeit at a greatly increased runtime." (S24).
  - The nested-dissection hybrid "average 39% better than minimum degree over a suite of test matrices", at about 2.7 times the runtime of multiple minimum degree (S23).
  - Nested dissection beat "the most commonly used ordering method, minimum degree" on interior-point LPs (S25).
- **Parallel barrier for LP (1995–96): first, by a colleague's account** [observed]. "the first parallel barrier" (S49 p. 3).
- **Cutting planes and presolve in commercial MIP (1998): together with the field, not first** [stated, joint]. The co-authored 2000 abstract lists LINGO, OSL and XPRESS-MP as already including cutting planes beside CPLEX (S27). Bixby's later accounts present CPLEX 6.5 as the breakthrough (S49, S51).
- **MIP-based neighbourhood heuristics (2003–07): early** [inferred]. RINS was measured against local branching, which the abstract calls "a previously described approach" (S30). The award two decades later (S39) records lasting influence. Who adopted it, and when, was not checked here.
- **Exits** [practice].
  - Sparse linear algebra research ends with the 1999 out-of-core paper (S26). Only the 2003 architecture paper follows (S28).
  - Sole-author and research-style papers end in 2007 (S32). After that come only company papers on presolve (2014, 2020; S33, S34). There are no papers since 2020 (S1) and no arXiv preprints (S58).
  - He left CPLEX about 2006, before leaving ILOG (S48, S52).
- **GPUs and first-order LP (2025): late, as a careful evaluator** [inferred]. He came in about four years after the 2021 trigger (S57), from his 1990s base in parallel factorization, and said himself that he had not learned enough to judge (S47).

---

## 5. Era and resource context of each practice

| Period | Machines and tools | Team and seniority | What the practice depended on |
|---|---|---|---|
| 1986–92, Stanford | Encore Multimax, 16 processors (S3). Workstations and shared-memory multiprocessors (S5, S6, S8). The SPLASH-2 README ties the code's data distribution to the Stanford DASH multiprocessor (S10) | Student; ONR graduate fellowship; DARPA contract (S3); Gupta's group | Access to experimental parallel machines; architecture collaborators (Lam, Wolf, Singh) |
| 1993–94, Intel SSD | iPSC/860 and Paragon up to 196 nodes, about 3.2 Gflops (S15, S21) | Industrial researcher at a machine vendor; national-lab collaborator (Schreiber) | Vendor hardware; a stated need for larger benchmark matrices (S21) |
| 1995–97, SGI | Shared-memory machines; Bixby recalls parallel runs "with up to eight processors" (S50 line 203, caption) | Vendor employee, partner to CPLEX; collaborators at Sandia, AT&T and NASA Ames | A vendor's market push (airlines), plus access to CPLEX's customers and their LP models (S49, S50) |
| 1997–2005, ILOG CPLEX | Commercial code base; customer model libraries | Senior director of R&D from 1998 (S36). Trick estimated a CPLEX team of about 15 in 2008 (S48) | Proprietary customer models and full control of a commercial solver, which an academic group lacks [inferred] |
| 2008–15, Gurobi founding years | A new code base designed for multi-core (S36) | One of three founders writing code (S44 [[t 35:37]]); COO | By 2013, a test set of 1,242 models from customers and public benchmarks, filtered to 810 by time limits; MIPLIB 2010 for parallel speed-ups (S42) |
| 2015–22, CEO | Four- to sixteen-core machines: "just over 2x" on four cores, "close to 4x" on sixteen (S44 [[t 49:58]]–[[t 50:15]], caption) | Company leader, still implementing (NoRel, S52) | An internal library large enough to report releases as "53 times faster than our version 1.0" (S44 [[t 24:05]]) |
| 2023–, Chairman and Chief Scientist | NVIDIA Grace Hopper GPU, 72-core Grace CPU, AMD EPYC up to 192 cores, NVIDIA's GPU sparse direct solver (S47) | Board-level role with "product direction" (S38) | Access to top-end hardware ("we've got a a latest and greatest GPU machine", S47 [[t 58:22]]), which an individual researcher lacks [inferred] |

---

## 6. Failures, abandoned directions and admitted limits (dated)

- **1989.** The parallel ATMS ends on "the factors which limit the available speedup" (S3) [practice]. It was his only AI paper, abandoned after one study [practice: S1 has nothing later in AI].
- **Early 1990s, as he described it in 1996.** Distributed-memory sparse Cholesky "has historically achieved extremely low performance" (S21) [stated]. His 1993–96 work is framed as removing that failure.
- **Mid-1990s.** A technical win went unused at first. The roughly 40× faster parallel barrier did not move the airlines, which were satisfied with OSL, until merger due diligence made speed necessary (S49 p. 3; S50) [observed]. The lp-team notes record that Bixby attributes this story to Rothberg's telling (Hausdorff 2022 deck); that deck was not re-read here.
- **2006–08.** He stepped off the solver onto an application product whose outcome is unknown (S48, S52) [observed]. He then left ILOG [observed].
- **2013.** Parallel MIP falls short. On MIPLIB 2010, "on four cores, average improvement is 2.2X; 12 cores, 3.3X" and "So, some speedup from parallel but nothing like what you'd expect given the embarrassing parallel picture I showed on the previous slide." (S42 [[t 35:18]]–[[t 35:28]]). For models with fewer than a thousand nodes, "the parallel speedup is nonexistent" (S42 [[t 36:12]]) [stated, P].
- **2013.** Variability. One model takes 509 seconds by default and 23 seconds with the seed parameter set to 2: "It's just changing the random number seed." (S42 [[t 37:09]]–[[t 37:28]]) [stated, P].
- **2019.** His explanation of the limit on parallel MIP: progress means "to achieve higher performance is solving fewer nodes", so every release cuts the parallelism available; on hundreds or thousands of cores, "we're just not there" (S44 [[t 49:43]], [[t 50:28]]) [stated, caption].
- **2025.** GPUs. There was no released GPU code ("we have no GPU binary", S47 [[t 58:07]]). It was his "only foray" past modest parallelism, and it was "premature" to give an opinion (S47 [[t 59:09]]–[[t 59:34]]). He conceded a test-set bias that he named himself (S47 [[t 11:40]]) [stated, caption].
- **Not found.** Rejected papers, retracted claims, errata. Nothing of this kind turned up (Gaps).

---

## 7. Latest activity and the last 12 months (2025-12-04 → 2026-12-04)

- **Nov 2025.** The IJOC 37(6) editor's note (Crossref: A. E. Smith, pp. iii–iv, S55). A search summary links it, and the IJOC Test of Time page (S56), to the award for the polishing paper; neither page could be read (Cloudflare 403). The award window and the committee's citation are therefore unverified.
- **16 Jun 2026.** Gurobi's release names him "co-founder and Chairman of the Board", says he "was recently honored with the INFORMS Test of Time Paper Award", and quotes him on the paper's aim (S39) [observed; quote stated]. The release does not use the title "Chief Scientist", which the 2023 release and the March 2025 webinar description did use (S38, S47). Whether he still holds it is not established.
- **Sep–Nov 2026.** He is not named in Gurobi's releases on the Las Vegas and Prague Summits, the 2026 State of Mathematical Optimization report, or Gurobi 14.0 (S40, S41). The technical spokesman in the 14.0 release is CTO Oliver Bastert (S40).
- **Papers.** None in the window (DBLP's latest is 2020, S1; no arXiv preprints, S58).
- **Talks.** None found in the window. The latest found is 20 March 2025 (S47), from a yt-dlp search under nine query forms (85 candidates screened; S42–S47 were the Rothberg items).
- **Patents.** Nothing new found. US 11,418,030 issued in 2022 (S35). OSTI lists no later patent with him.
- **[inferred]** The record of the last 12 months is an honour for 2007 work and an absence from Gurobi's technical communication. That is consistent with a board-level role, but no source states his current day-to-day work.

---

## 8. Pointers for the synthesis [inferred]

- His turns were driven by context: a new employer, a vendor's market push, a customer event, a new hardware wave. Each time he carried one craft (efficient sequential linear algebra first, then parallelism, all measured on large realistic instances) into the new setting.
- He opened two research lines by refusing to give up the general framework: domain-independent neighbourhoods inside MIP (RINS, polishing, NoRel), and in 2026 he still frames this as "staying within that powerful and flexible framework" (S39).
- Against received wisdom he argues from measurement ("Contrary to popular belief", S24; "have in fact already been addressed", S21; the 2025 hardware-fairness critique, S47). He also states the limits of his own evidence: the test-set bias and "premature" (S47).
- For the method notes (02, 03), the dated protocols are the 2013 talk (test-set filtering, geometric means, seeds; S42) and the 2025 talk (per-model cost model, roofline-style bandwidth argument, tolerance after unscaling; S47). Both are in his own voice.

---

## 9. The trajectory in the full texts (2026-12-05, team-synthesize stage)

Added by the T3.6 pass after the deep reading of 63 paper and talk cards; §§0–8 above are unchanged. §9.1 and §9.2 are copied word for word from `08-deep-reading-synthesis.md` §8 and §9 (section numbers inside them refer to 08); card citations are `[[page N]]` pages of the indexed files, talks by recording time.

### 9.1 Periods, turns and constants (08 §8, copied)

| Period | Cards (full or partial) | Topics | Representative texts |
|---|---|---|---|
| 1989–93 | 13 (9) | parallel AI; sparse Cholesky on workstations and shared-memory machines; cache blocking; the thesis | D001, D002, D003, D004, D005, D007, D008, D009, D012 |
| 1994–98 | 18 (7) | distributed-memory Cholesky (Intel); DSM architecture; orderings (BEND, AMF, local fill); parallel CPLEX barrier; Held–Karp; stochastic-programming orderings | D022, D025, D028, D029, D030, D032; abstracts D014/D027, D026, D031 |
| 1999–2003 | 5 (3) | out-of-core factorization; the CPLEX 6.5 release; RINS application; the DSM journal version | D035, D037, D038; abstract D033 |
| 2004–08 | 6 (2) | MIP progress reports; RINS; polishing; the conflict refiner (filed 2006–07) | D058, D059; abstracts D039, D040, D042; metadata D041 |
| 2009–13 | 3 (2) | parallel LP and MIP at Gurobi | H001, T001 |
| 2014–18 | 3 (3) | crossover basis selection; presolve | D045, D046, D047 |
| 2019–23 | 9 (7) | interviews and webinars; power-grid unit commitment | T002–T006, D050, D057 |
| 2024–26 | 6 (6) | PDHG inside LP and MIP | D051–D055, T007 |

- **Turns.** (1) 1989: parallel AI ends with "a major new insight is needed" [D001 p. 7]; from 1989 sparse factorization on workstations is the topic [D002]; the reason for the switch is not stated. (2) 1995–98: linear algebra meets LP: orderings measured on CPLEX's own matrices after presolve [D032 preprint pp. 3–4], the parallel CPLEX barrier [D026], and his own account that LP and MIP are heavy users of linear algebra [T002 16:56–17:54]. (3) 1998–2000: LP to MIP inside CPLEX [D035]. (4) 2006–07: MIP heuristics and diagnosis as inventions [D058; D059]. (5) 2025: back to LP engines (PDHG, GPUs), with MIP entering through heuristics [D051–D055; T007].
- **Constant across all periods.** The best existing code on current hardware as the reference [D001 p. 2; D030 preprint pp. 10–11; D051 pp. 6–8]; a ceiling and the residual chased to the machine resource [D008 TR pp. 4, 20; T007 17:07–25:23]; received verdicts re-opened when their conditions change (§5 E); new methods hybridised with the incumbent (§5 C); costs and losses printed (§2.7 taste mark 2).
- **What changed.** The test-set rule written before the runs from 1997 [D029 p. 6], a declared set bias only in 2025 [D051 p. 8]; per-instance choices by structure or model (1990–92), trial windows (2000), work budgets (2014–16), races (2013–25) (§2 M6); the summary statistic from harmonic means to shifted geometric means (§2.7 H10); co-signed work to sole authorship in 2025–26; seeds absent from his own papers, present in the team's protocol (§2.7 Inner Tensions).
- **Topics he does not write on.** Branching rules, cut selection and in-tree conflict analysis appear only in co-signed descriptions or talk explanations (§3.2 item 4).

### 9.2 Collaboration pattern (08 §9, copied; as corrected after the T3.6 review)

| Period | Coauthors (cards) | His position |
|---|---|---|
| 1989–93, Stanford | Anoop Gupta (13 works: D001–D003, D005–D008, D010–D013, D016, D021); Lam and Wolf (D004); Ng and Peyton (D007); Singh (D011) | first author with Gupta; alphabetical with Lam and Wolf; sole author of the thesis, advised by Gupta [D009 p. 6] |
| 1993–99, Intel and SGI | Schreiber (4: three 1994–95 papers on distributed sparse Cholesky and the out-of-core paper D033); Singh (D016, D022, D038), with Hennessy, Holt and Heinrich on D022 and D038; Hendrickson (D029, D030, D032); Pothen, Simon, Wang (D017); Eisenstat (D031); Lustig (D026); Johnson and McGeoch (D025); Berger, Mulvey, Vanderbei (D028); McCalpin (D034) | first author on D032; second on D029/D030; second to fifth in the architecture papers, thanked for help with the methodology of one [D022 p. 17]; sole author on D014/D027 and D024 |
| 2000–07, CPLEX | Bixby, Fenelon, Gu, Wunderling (D035, D039); Danna and Le Pape (D037, D040); Bixby (D041); Wunderling (D059) | alphabetical team papers; second of three behind Danna; sole author of polishing (D042) and sole inventor (D058) |
| 2008–24, Gurobi | Bixby and Gu (D044, D045, D046, D047, D048; T005); Achterberg and Weninger (D046, D047, D048); Maes (D045); Pan, Holzer, Chen (D049, D050, D057), with Veeramany (D049, D057) and Ma (D049) | alphabetical team papers; fourth author or inventor in each power-grid work; talks alone |
| 2025–26 | none; pre-readers thanked: Achterberg, Lu, Luce, Torres Sanchez [D051 p. 10]; Lu, Torres Sanchez [D053 p. 13]; Dutton [D054 p. 19]; Kempke and Lahrs for draft feedback, Maes for the valid-bound reminder [D055 p. 19] | sole author of all five |

The pattern: a long first-author apprenticeship with one advisor, a decade of short collaborations with specialists in each neighbouring field (orderings, architecture, experimental algorithmics, stochastic programming), then two company teams with stable partners (Bixby and Gu since 1997–98; Achterberg since the Gurobi presolve work), and finally sole authorship with named pre-readers from both his company and the academic PDHG school.

### 9.3 Additions and corrections to this note

Nothing above is deleted; where an earlier line and the full texts differ, both stay and the full texts win (detail in `09-evidence-ledger.md`, sections Research trajectory, Academic lineage and Corrections).
- **Advisor** (§2 Lineage, marked *[inferred]*; Gaps, *thesis front matter not read*): the thesis front matter is now read; it names Anoop Gupta as principal advisor, with John Hennessy and Gene Golub on the reading committee [D009 p. 6]; the abstract page dates the report November 1992 [D009 p. 5].
- **PhD year**: the 2003 journal biography gives 1993 [D038 p. 19] against the November 1992 report [D009 p. 5]; not resolved (report date against conferral).
- **Joining CPLEX** (§1 row 1997): Bixby ties it to the 6.5 work of 1998 in the 2020 panel [T005 5:31–6:08] (observed); not resolved.
- **The computer-architecture strand**, missing from the timeline: the 1993 working-set study [D011], the 1994 communication-modelling paper [D016], the 1995 DSM report whose acknowledgements thank him for help with the methodology [D022 p. 17], and its 2003 journal version, where he is listed at ILOG [D038 pp. 1, 19].
- **SGI-era collaborations outside linear algebra**: the Held–Karp bound with Johnson and McGeoch [D025]; orderings for multistage stochastic programs with Berger, Mulvey and Vanderbei, an unfinished draft [D028].
- **ILOG inventions besides polishing**: the conflict refiner for infeasible MIPs with Wunderling, which the patent says is embodied in CPLEX 10.0 [D059 p. 13].
- **Gurobi**: the crossover basis selection shipped in Gurobi 5.5, in a colleague's 2014 slides [D045 p. 31]; the power-grid line covers three documents, the 2019 application [D057], the 2021 journal paper [D049] and the 2022 patent [D050].
- **The only-foray remark** (§3 T9; §5): his 2025 remark [T007 59:09–59:34] stands against his distributed-memory record of 1993–97 (§1); kept as stated, not reconciled.
- **Turns re-read** (§3): the 1989 switch from parallel AI to sparse factorization has no stated reason in the texts [D001 p. 7; D002]; the LP turn shows in orderings measured on CPLEX's own matrices after presolve [D032 preprint pp. 3–4]; the 2025 return to LP engines enters MIP through heuristics [D055].

## Contradictions (kept, not reconciled)

1. **PhD year.**
   - 1992: the thesis report is dated November 1992 (S9); the SPLASH-2 README cites "Ph.D. Thesis, Stanford University, November 1992" (S10); he said "my PhD was finished in 1992" (S44 [[t 16:56]], caption); `team.json` also says 1992.
   - 1993: the IEEE TC biography says "received the PhD degree in computer science from Stanford University in 1993" (S28).
2. **How long he led CPLEX.**
   - "from 1998 through 2005" (S36, his own profile).
   - "Ed led the CPLEX Optimization Team for ten years before moving on to co-found Gurobi" (S44, video description).
   - "prior to that he led the ILOG CPLEX team" (S37), which implies he led it right up to Gurobi.
   - Lustig (April 2008): not on CPLEX for two years (S48). Achterberg, on his own CPLEX years: "he never worked on cplex when I was there" (S52 [[t 45:17]]).
3. **Why Gurobi was founded.**
   - Rothberg (about 2013): a positive founding principle, a company focused on optimization (S36).
   - Bixby: his own push factor, MIP not strategic at ILOG, while declining to speak for Rothberg and Gu (S49 p. 4).
   - Neither source gives Rothberg's personal reason for leaving.
4. **Parallelism: the founding story against the measurements.**
   - The 2013 profile presents multi-core performance as "much better than that of other solvers" and the design as built for multi-core (S36).
   - His own talks of the same year and of 2019 report modest MIP speed-ups (2.2× on 4 cores, 3.3× on 12) and say every release reduces the available parallelism (S42, S44).
   - Not a contradiction of fact (relative against absolute), but the emphasis differs between the company text and the technical talk.
5. **When his optimization work began.** He said in 2019 he had been "doing this" for 27 years, which points to 1992 (S44 [[t 18:16]]–[[t 18:29]], paraphrased). His dated record shows sparse Cholesky work at Intel through 1994 (S15) and optimization papers from 1994–96 (S16, S19, S20).
6. **The airline story.** Bixby, 2015: "I think it was American who was considering a merger with another airline" (S49 p. 3). Bixby, 2023 caption: "I think it was us a and American were" (S50 line 205; "considering a merger" follows on line 207). Bixby is unsure of the airlines; the 40× figure is the same in both.
7. **His current title.** "Chairman of the Board and Chief Scientist" (2023 release, S38; March 2025 webinar description, S47) against "co-founder and Chairman of the Board" (June 2026 release, S39). This may be an omission rather than a change.

## Gaps

- **Thesis front matter** (advisor, readers, acknowledgments): not read. DTIC was down, the Stanford TR server unreachable, SearchWorks behind a bot wall. The advisor is inferred.
- **Students or mentees:** no record. The Mathematics Genealogy Project has none (S54). Whether he co-supervised Emilie Danna's doctoral work at ILOG was not checked.
- **The ATMS turn:** no statement of why he left AI parallelism in 1989–90.
- **Intel:** Bixby's "parallel MIP code" for Intel is uncorroborated (S49 p. 3).
- **Unread contents.** The contents of *Gigaflops in linear programming* (1996, S20), the 2004 Sharpest Cut chapter (S29) and the 2007 Annals look-back (S31) were not read: metadata only.
- **Which CPLEX releases shipped RINS, guided dives and polishing,** and whether polishing became a CPLEX feature: not verified (IBM docs 403). The second point is settled in 05 §1.2 (later papers use polishing as a CPLEX switch).
- **2006–08:** the FPO product (name, scope, fate) and his role in it.
- **Gurobi barrier code:** whether he wrote it. In 2025 he speaks of "our" barrier code, "basically the same barrier code that we've had for know 15 years" (S47 [[t 26:37]]), which does not settle authorship.
- **NoRel:** the release year and his exact share (credited by Achterberg, S52). Whether the tree-search variant in the current documentation (NoRelTreeHeur, S53) involved him.
- **The power-grid patent:** the project context (an ARPA-E programme is plausible, not verified) and his role in it; the Google Patents page was read only as a model summary.
- **The IJOC Test of Time page and the November 2025 editor's note:** the award window, citation text and any reflection by Rothberg are unread (S55, S56).
- **Prizes:** besides the Test of Time award, no prize, fellowship or honorary degree was found in the sources read. One search on INFORMS awards found nothing; the INFORMS Fellows lists were not checked.
- **Talks:** only six were identified (S42–S47). No talk was found after March 2025. Conference programmes (INFORMS annual meetings, the MIP Workshop) were not searched. Achterberg's memory of a 2005 RINS talk at a MIP workshop (S52 [[t 57:48]]) is unverified.
- **Unread leads from other members' notes** (not re-checked in this run, so not used as evidence):
  - Fischetti's 2004 slides crediting Rothberg with better results by switching preprocessing off (milp-team/matteo-fischetti notes).
  - A SCIP release report adopting an adaptive target fixing rate "after Rothberg" (milp-team/ambros-m-gleixner notes).
  - Bixby's Hausdorff 2022 deck, slide 20 (lp-team notes).

## Differences from the prior

1. **deepened.**
   - *Prior:* The path from Stanford to CPLEX was "possibly Intel's supercomputing division, then Silicon Graphics".
   - *Finding:* Confirmed with dates. Intel Supercomputer Systems Division, Beaverton, from May 1993 to Nov 1994 (S2, S11, S12, S15). SGI, Mountain View, from Feb 1995 to at least Jan 1996 (S2, S17, S19). ILOG Mountain View by the IJOC 1998 paper (S25). Bixby: "Ed's first job after Stanford was Intel" (S49 p. 3).
2. **deepened.**
   - *Prior:* Unsure about his title.
   - *Finding:* COO 2008–2015, CEO from 3 Sep 2015, Chairman of the Board and Chief Scientist from 2 Jan 2023 (S37, S38). In June 2026 he is "co-founder and Chairman of the Board" (S39).
3. **overturned, in part.**
   - *Prior:* He co-founded Gurobi "after years on the CPLEX team".
   - *Finding:* He was not on the CPLEX team when he left ILOG. He had spent about two years on ILOG's FPO product, a chip-manufacturing project (S48, S52). Bixby also says Gu and Rothberg started the company plan and Bixby asked to join (S49 p. 4).
4. **overturned, for the present.**
   - *Prior:* He is Gurobi's "most visible technical voice".
   - *Finding:* In 2026 Gurobi's technical releases quote CTO Oliver Bastert (S39, S40), and no talk by Rothberg after March 2025 was found (S47).
5. **new.** His first research was parallel AI: a parallel ATMS, IJCAI 1989 (S3).
6. **new.** He did experimental TSP work with Johnson, McGeoch and Bentley in 1994–96 (S16, S19).
7. **new.** He wrote computer-architecture papers (ASPLOS 1991, ISCA 1993, SPAA 1994, IEEE TC 2003), and his thesis code became the SPLASH-2 CHOLESKY kernel (S4, S10, S11, S14, S28).
8. **deepened.**
   - *Prior:* "Fit the algorithm to the machine."
   - *Finding:* Dated numbers: 3.2 Gflops on a 196-node Paragon (S15) and 1.7 Gflops on 128 nodes (S21). His 1996 argument held that poor parallel performance came from evaluation choices and hardware (S21). The same per-model operation-count reasoning reappears in his 2025 GPU analysis (S47).
9. **deepened.**
   - *Prior:* Orderings were judged empirically.
   - *Finding:* "Contrary to popular belief" (S24); 39% better than minimum degree at about 2.7 times the runtime (S23); better than minimum degree for interior-point LP (S25).
10. **deepened.**
    - *Prior:* RINS and polishing.
    - *Finding:* Dates: received 24 Apr 2003, online 21 May 2004 (S30); polishing Nov 2007 (S32). His 2026 statement of purpose (S39).
11. **new.** The NoRel heuristic was first implemented by Rothberg at Gurobi (S52; S53).
12. **new.** The INFORMS Test of Time Paper Award for the polishing paper, announced 16 June 2026 (S39).
13. **new.** A power-grid patent with PNNL and MISO: priority 2019, issued 2022 (S35).
14. **new.** His 2025 GPU and PDHG evaluation, with the admissions "only foray" and "premature" (S47).
15. **deepened.**
    - *Prior:* Benchmark-driven engineering.
    - *Finding:* His 2013 protocol: 1,242 models filtered to 810 by time limits, geometric means of runtime ratios, seed variability (S42). In 2019, "20 30 ideas" of "a percent or two" per release and 53× since version 1.0 (S44). The 2025 test-set caveat (S47).
16. **deepened.**
    - *Prior:* Were the Gurobi benchmarking conventions his or Achterberg's?
    - *Finding:* Time-bracketed test-set filtering and seed variability already appear in Rothberg's own talk of October 2013 (S42), before Achterberg moved to Gurobi (2014 per the milp-team notes, not re-checked here). Later papers were not compared.
17. **deepened.**
    - *Prior:* He worked on the barrier code, perhaps confused with Lustig.
    - *Finding:* CPLEX's first parallel barrier came through the SGI partnership as his (S49 p. 3; S50 chapter title). Lustig was his co-author on the 1996 paper (S20), so the prior's mix-up has a factual basis. Who wrote Gurobi's barrier code is still open (Gaps).
18. **new.** Bixby's claim that he wrote a parallel MIP code at Intel (S49 p. 3). Uncorroborated.
19. **deepened.**
    - *Prior:* Stanford computer-science PhD.
    - *Finding:* BS in mathematical and computational sciences (1986), MS (1989), PhD (1992 or 1993; see Contradictions) (S28, S45).
20. **open.**
    - *Prior:* "whether he has supervised students".
    - *Finding:* No evidence either way (S54; Gaps).

---

## Sources

- S1 · DBLP person records 82/5663 (27 records) and 15/5276 (2 records), fetched 2026-12-04 through sparql.dblp.org with `scripts/dblp_works.py` · https://dblp.org/pid/82/5663 · https://dblp.org/pid/15/5276 · P (bibliographic record)
- S2 · OSTI.GOV API records for "Rothberg" (OSTI IDs 6363278, 10159845, 6110564, 46246, 87679, 125543, 36171, 416817, 448063, 343676, 1925007), fetched 2026-12-04 · https://www.osti.gov/api/v1/records?author=Rothberg · S (catalogue; affiliations as printed)
- S3 · E. Rothberg, A. Gupta, "Experiences Implementing a Parallel ATMS on a Shared-Memory Multiprocessor", IJCAI 1989, pp. 199–205 · https://www.ijcai.org/proceedings/1989/32 (abstract and first-page text read) · P
- S4 · M. S. Lam, E. E. Rothberg, M. E. Wolf, "The Cache Performance and Optimizations of Blocked Algorithms", ASPLOS IV, 1991, pp. 63–74 · DOI 10.1145/106972.106981 (metadata only) · P
- S5 · E. Rothberg, A. Gupta, "Techniques for improving the performance of sparse matrix factorization on multiprocessor workstations", Supercomputing '90, pp. 232–241 · DOI 10.1109/SUPERC.1990.130025 (metadata only) · P
- S6 · E. Rothberg, A. Gupta, "Efficient sparse matrix factorization on high performance workstations — exploiting the memory hierarchy", ACM TOMS 17(3):313–334, Sept 1991 · DOI 10.1145/114697.116809 (Crossref metadata; affiliation Stanford) · P
- S7 · E. Rothberg, A. Gupta, "Parallel ICCG on a hierarchical memory multiprocessor — Addressing the triangular solve bottleneck", Parallel Computing 18(7):719–741, July 1992 · DOI 10.1016/0167-8191(92)90041-5 (metadata only) · P
- S8 · E. Rothberg, A. Gupta, E. Ng, B. Peyton, "Parallel sparse Cholesky factorization algorithms for shared-memory multiprocessor systems", 7th IMACS Int. Conf. on Computer Methods for PDEs, New Brunswick NJ, June 1992 · OSTI 10159845 (abstract) · P
- S9 · E. Rothberg, "Exploiting the memory hierarchy in sequential and parallel sparse Cholesky factorization", PhD thesis, Stanford, report STAN-CS-92-1459, Nov 1992, 168 pp. · OSTI 6363278 (abstract only; full text not read) · P
- S10 · SPLASH-2 distribution, `codes/kernels/cholesky/README.cholesky` (third-party GitHub mirror) · https://raw.githubusercontent.com/staceyson/splash2/master/codes/kernels/cholesky/README.cholesky · S
- S11 · E. Rothberg, J. P. Singh, A. Gupta, "Working Sets, Cache Sizes, and Node Granularity Issues for Large-Scale Multiprocessors", ISCA 1993, pp. 14–25 · DOI 10.1109/ISCA.1993.698542 (OSTI abstract and affiliation) · P
- S12 · E. Rothberg, A. Gupta, "An efficient block-oriented approach to parallel sparse Cholesky factorization", Supercomputing '93, pp. 503–512, DOI 10.1145/169627.169791; journal version SIAM J. Sci. Comput. 15(6):1413–1439, Nov 1994, DOI 10.1137/0915085 (abstracts; OSTI affiliation) · P
- S13 · E. Rothberg, A. Gupta, "An Evaluation of Left-Looking, Right-Looking and Multifrontal Approaches to Sparse Cholesky Factorization on Hierarchical-Memory Machines", Int. J. High Speed Computing 5(4):537–593, Dec 1993 · DOI 10.1142/S0129053393000232 (metadata only) · P
- S14 · J. P. Singh, E. Rothberg, A. Gupta, "Modeling Communication in Parallel Algorithms: A Fruitful Interaction Between Theory and Systems?", SPAA 1994, pp. 189–199 · DOI 10.1145/181014.181329 (metadata only) · P
- S15 · E. Rothberg, R. Schreiber, "Improved load distribution in parallel sparse Cholesky factorization", Supercomputing '94, pp. 783–792 · DOI 10.1109/SUPERC.1994.344344 (OSTI 87679 abstract and affiliation) · P
- S16 · D. Johnson, J. Bentley, L. McGeoch, E. Rothberg, "Running time vs. tour quality for the traveling salesman problem", talk abstract, 15th ISMP, Ann Arbor, Aug 1994 · OSTI 36171 · P
- S17 · E. Rothberg, R. Schreiber, "Efficient Parallel Sparse Cholesky Factorization", 7th SIAM Conf. on Parallel Processing for Scientific Computing, Feb 1995, pp. 407–412 · OSTI 125543 (abstract and affiliation) · P
- S18 · E. Rothberg, "Alternatives for Solving Sparse Triangular Systems on Distributed-Memory Multiprocessors", Parallel Computing 21(7):1121–1136, July 1995 · DOI 10.1016/0167-8191(95)00003-7 (metadata only) · P
- S19 · D. S. Johnson, L. A. McGeoch, E. E. Rothberg, "Asymptotic Experimental Analysis for the Held-Karp Traveling Salesman Bound", SODA 1996, pp. 341–350 · OSTI 416817 (abstract and affiliations); DBLP 15/5276 · P
- S20 · I. J. Lustig, E. Rothberg, "Gigaflops in linear programming", Operations Research Letters 18(4):157–165, Feb 1996 · DOI 10.1016/0167-6377(96)83270-6 (metadata only; not read) · P
- S21 · E. Rothberg, "Performance of Panel and Block Approaches to Sparse Cholesky Factorization on the iPSC/860 and Paragon Multicomputers", SIAM J. Sci. Comput. 17(3):699–713, May 1996 · DOI 10.1137/S106482759426715X (abstract) · P
- S22 · B. Hendrickson, E. Rothberg, "Effective Sparse Matrix Ordering: Just Around the BEND", 8th SIAM Conf. on Parallel Processing for Scientific Computing, Mar 1997 · OSTI 448063 (SAND-97-0176C; abstract) · P
- S23 · B. Hendrickson, E. Rothberg, "Improving the Run Time and Quality of Nested Dissection Ordering", SIAM J. Sci. Comput. 20(2):468–489, 1998 · DOI 10.1137/S1064827596300656 (abstract; OSTI affiliation SGI) · P
- S24 · E. Rothberg, S. C. Eisenstat, "Node Selection Strategies for Bottom-Up Sparse Matrix Ordering", SIAM J. Matrix Anal. Appl. 19(3):682–695, 1998 · DOI 10.1137/S0895479896302692 (abstract) · P
- S25 · E. Rothberg, B. Hendrickson, "Sparse Matrix Ordering Methods for Interior Point Linear Programming", INFORMS J. Comput. 10(1):107–113, Feb 1998 · DOI 10.1287/ijoc.10.1.107 (abstract; affiliation ILOG, Mountain View) · P
- S26 · E. Rothberg, R. Schreiber, "Efficient Methods for Out-of-Core Sparse Cholesky Factorization", SIAM J. Sci. Comput. 21(1):129–144, 1999 · DOI 10.1137/S1064827597322975 (abstract) · P
- S27 · R. E. Bixby, M. Fenelon, Z. Gu, E. Rothberg, R. Wunderling, "MIP: Theory and Practice — Closing the Gap", System Modelling and Optimization (IFIP), Kluwer 2000, pp. 19–49 · DOI 10.1007/978-0-387-35514-6_2 (Springer abstract; preprint front page at miplib2010.zib.de/miplib2003/paper/bixbyfenelongurothbergwunderling2000.pdf) · P
- S28 · M. Chaudhuri, M. Heinrich, C. Holt, J. P. Singh, E. Rothberg, J. Hennessy, "Latency, Occupancy, and Bandwidth in DSM Multiprocessors: A Performance Evaluation", IEEE Trans. Computers 52(7):862–880, July 2003 · DOI 10.1109/TC.2003.1214336 (PDF at https://www.cse.iitk.ac.in/users/mainakc/pub/occupancy_preprint.pdf: affiliation, manuscript dates, author biography) · P
- S29 · R. E. Bixby, M. Fenelon, Z. Gu, E. Rothberg, R. Wunderling, "Mixed-Integer Programming: A Progress Report", The Sharpest Cut (MPS-SIAM), 2004, pp. 309–325 · DOI 10.1137/1.9780898718805.ch18 (metadata only) · P
- S30 · E. Danna, E. Rothberg, C. Le Pape, "Exploring relaxation induced neighborhoods to improve MIP solutions", Mathematical Programming 102(1):71–90 (online 21 May 2004; issue Jan 2005) · DOI 10.1007/s10107-004-0518-7 (Springer abstract and dates) · P
- S31 · R. E. Bixby, E. Rothberg, "Progress in computational mixed integer programming — A look back from the other side of the tipping point", Annals of Operations Research 149(1):37–41, 2007 · DOI 10.1007/s10479-006-0091-y (metadata only; not read) · P
- S32 · E. Rothberg, "An Evolutionary Algorithm for Polishing Mixed Integer Programming Solutions", INFORMS J. Comput. 19(4):534–541, Nov 2007 · DOI 10.1287/ijoc.1060.0189 (abstract; affiliation ILOG, Sunnyvale) · P
- S33 · T. Achterberg, R. E. Bixby, Z. Gu, E. Rothberg, D. Weninger, "Multi-Row Presolve Reductions in Mixed Integer Programming", Proc. 26th RAMP Symposium, Hosei University, Tokyo, 16–17 Oct 2014, pp. 181–196 · https://orsj.org/ramp/wp-content/uploads/sites/9/2021/03/paper2014_4-4.pdf (p. 181 read) · P
- S34 · T. Achterberg, R. E. Bixby, Z. Gu, E. Rothberg, D. Weninger, "Presolve Reductions in Mixed Integer Programming", INFORMS J. Comput. 32(2):473–506, 2020 · DOI 10.1287/ijoc.2018.0857 (abstract and affiliations) · P
- S35 · J. T. Holzer, Y. Chen, F. Pan, E. Rothberg, "Fast simultaneous feasibility testing and applications for electrical power grids", US Patent 11,418,030 B2, issued 16 Aug 2022, application 16/863,756 (filed 2020-04-30, priority 2019-05-03, per Google Patents via WebFetch), assignee Battelle Memorial Institute (PNNL), DOE contract AC05-76RL01830 · https://www.osti.gov/doepatents/biblio/1925007 · https://patents.google.com/patent/US11418030B2/en · P
- S36 · E. Rothberg, "Gurobi Optimization" (INFORMS O.R. & Analytics Success Stories, industry profile; undated, about 2013 by its own "five years") · https://www.informs.org/Impact/O.R.-Analytics-Success-Stories/Industry-Profiles/Gurobi-Optimization · P
- S37 · Gurobi press release, "Gurobi Announces Management Changes", Houston, 3 Sep 2015 · https://www.gurobi.com/company/newsroom/gurobi-announces-management-changes · S
- S38 · Gurobi press release, "Gurobi Appoints Duke Perrucci as Chief Executive Officer", Beaverton, 2 Jan 2023 · https://www.gurobi.com/company/newsroom/gurobi-appoints-duke-perrucci-as-chief-executive-officer · S (the quote in it is P)
- S39 · Gurobi press release, "Gurobi's Research Leadership Recognized Across Leading Scientific Organizations", Beaverton, 16 Jun 2026 · https://www.gurobi.com/company/newsroom/gurobi-s-research-leadership-recognized-across-leading-scientific-organizations · S (the quote in it is P)
- S40 · Gurobi press release on Gurobi 14.0, Beaverton, 17 Nov 2026 · https://www.gurobi.com/company/newsroom/gurobi-releases-version-14.0-with-major-performance-advances-to-expand-what%E2%80%99s-possible-with-optimization · S
- S41 · Gurobi press releases of 22 Sep 2026 (Las Vegas Summit), 13 Oct 2026 (Prague Summit) and 28 Oct 2026 (State of Mathematical Optimization report), from https://www.gurobi.com/company/newsroom/ · S
- S42 · E. Rothberg, "Parallelism in Linear and Mixed Integer Programming", Simons Institute workshop "Parallel and Distributed Algorithms for Inference and Optimization", 24 Oct 2013 (uploaded 28 Oct 2013, 57:40) · https://www.youtube.com/watch?v=PhEhQhGDCvs · uploaded subtitles; excerpt in `../sources/talks/simons-2013-parallelism-lp-mip.excerpt.transcript.txt` · P
- S43 · "Why Should Data Scientists Use Mixed Integer Programming (MIP)", Gurobi clip with Rothberg as CEO, 14 May 2019, 2:15 · https://www.youtube.com/watch?v=RDOsP-gUWgQ · metadata only · P
- S44 · "Fireside Chat with Dr. Ed Rothberg (Gurobi Optimization CEO) and Mike Watson of Opex Analytics", 16 Sep 2019, 61:46 · https://www.youtube.com/watch?v=GM-h4RfzLUQ · automatic captions; excerpt in `../sources/talks/fireside-2019-opex-academy.excerpt.transcript.txt` · P
- S45 · "Data Science Based Decisions: Mixed-Integer Programming", Data Science Central podcast (host Rafael Knuth), 7 Nov 2019, 15:03 · https://www.youtube.com/watch?v=9GU384msb6g · automatic captions; host's introduction in `../sources/talks/dsc-podcast-2019-mip.excerpt.transcript.txt` · P (the host's introduction is S)
- S46 · "How to Exploit Parallelism in Linear Programming and Mixed-Integer Programming", Gurobi webinar by Rothberg as CEO, 21 Aug 2020, 53:49 · https://www.youtube.com/watch?v=FJz1UxaMWRQ · metadata only · P
- S47 · "New Options for Solving Giant LPs", Gurobi webinar by Rothberg as "Chief Scientist and Chairman of the Board", 20 Mar 2025, 62:07 · https://www.youtube.com/watch?v=B9rKByy2ym4 · automatic captions; excerpt in `../sources/talks/giant-lps-2025-webinar.excerpt.transcript.txt` · P
- S48 · M. Trick, "Bixby, Gu, and Rothberg leave ILOG", blog post with a comment by I. Lustig, 13 Apr 2008 · https://mat.tepper.cmu.edu/blog/index.php/2008/04/13/bixby-gu-and-rothberg-leave-ilog/ · S
- S49 · "You have to figure out who your customer is going to be — An interview with Bob Bixby", Optima 101, Sept 2016 (questions posed Oct 2015, Oberwolfach), pp. 3–4 read · https://mathopt.zib.de/Optima-Issues/optima101.pdf · S (for Rothberg; Bixby's own words)
- S50 · "Subject to: Robert Bixby", YouTube channel "Subject to", 7 Dec 2023, chapter list read through yt-dlp; caption excerpt saved by the lp-team agent at `product/lp-team/robert-e-bixby/references/sources/talks/subject-to-2023-interview.excerpt.transcript.txt` (lines 197–205, 403, 459 read) · https://www.youtube.com/watch?v=47BZgFhEFJ8 · S
- S51 · R. E. Bixby, "Optimization: Past, Present, Future", University of Toronto MIE seminar, 19 Mar 2021; caption transcript at `product/lp-team/robert-e-bixby/references/sources/talks/toronto-2021-optimization-past-present-future.transcript.txt` (line 363) · https://www.youtube.com/watch?v=_R8-nt5NyiE · S
- S52 · "Subject to: Tobias Achterberg", YouTube channel "Subject to", 17 Aug 2023, 84:22 · https://www.youtube.com/watch?v=8bhIW27vCUQ · automatic captions; excerpt in `../sources/talks/subject-to-achterberg-2023.rothberg-passages.excerpt.transcript.txt` · S
- S53 · Gurobi Optimizer Reference Manual, Parameters (NoRelHeurTime, NoRelHeurWork, NoRelTreeHeur), read 2026-12-04 · https://docs.gurobi.com/projects/optimizer/en/current/reference/parameters.html · S (vendor documentation; feature existence only)
- S54 · Mathematics Genealogy Project, search on family name "Rothberg", 0 records, 2026-12-04 · https://www.mathgenealogy.org/search.php · S
- S55 · A. E. Smith, "Note from the Editor", INFORMS J. Comput. 37(6):iii–iv, Nov 2025 · DOI 10.1287/ijoc.2025.ed.v37.n6 (Crossref record only; text not read, Cloudflare 403) · S
- S56 · "IJOC Test of Time Papers", INFORMS PubsOnline · https://pubsonline.informs.org/page/ijoc/test-of-time (not read, 403; a WebSearch summary only) · S
- S57 · D. Applegate et al., "Practical Large-Scale Linear Programming using Primal-Dual Hybrid Gradient", arXiv 2106.04756, submitted 9 Jun 2021 (abstract page read, for dating the trigger of T9) · S (context)
- S58 · arXiv API query au:Rothberg_E, 0 entries, 2026-12-04 · https://export.arxiv.org/api/query?search_query=au:Rothberg_E · S
