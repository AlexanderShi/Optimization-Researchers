# Gerald Gamrath: research trajectory (research agent 06)

- Researcher: Gerald Gamrath. ORCID 0000-0001-6141-5937; DBLP 77/8030 (13 records, 2010–2023); OpenAlex A5062061516 (27 works). The arXiv name search also returns astrophysics papers by a different author "Gamrath" (atomic data); they are not his and are not used (S54).
- Dimension: 06, research trajectory (timeline, lineage, turns and what triggered them, entry and exit timing, era and resources, failures, latest activity)
- Research date: 2026-12-05
- Sources consulted: 55 (S1–S55 below; 30 primary, 25 secondary). WebSearch calls: 5 of the 5 allowed. Everything else came by curl and WebFetch on known URLs, the DBLP SPARQL endpoint (`scripts/dblp_works.py`), the ORCID, OpenAlex, Crossref, DataCite, arXiv and DepositOnce (DSpace) APIs, and yt-dlp searches.
- Prior snapshot: `00-prior.md` was read first. It records belief, it is not a source, and nothing below rests on it.
- Local corpus: `references/sources/` held no user-supplied material (only `.gitkeep` files and `RESOURCES.md`; `private/` was not opened), so no finding here is "from user-supplied material".
- Transcripts: none saved in `../sources/talks/`. No recording of any talk by him was found (see Gaps).

### How the evidence was gathered, and what failed

- **Career facts.** His ZIB homepage (S1, last updated 2020-11-28), the ZIB member page with the full publication list (S2), ORCID (S3), the doctoral thesis's title page, acknowledgements, introduction, Chapter 2 opening and conclusions (S8, CC BY 4.0) with the repository record (S9), and the diploma thesis's acknowledgements, introduction and outlook (S10).
- **Publication record.** DBLP (S4), OpenAlex with raw affiliation strings (S5), Crossref for every DOI cited here, including dates and licences (S6), DataCite for the thesis DOI (S7), Optimization Online (S53) and the arXiv API (S54).
- **Full texts read in part.** ZIB-Reports 12-46 and 13-48 through the GWDG mirror of the ZIB-Report series (S13, S15); the Optimization Online copies of the SAP paper (S22), the reoptimization paper (S17), the SCIP 3.2 and 7.0 reports (S25, S26) and the MIPLIB 2017 preprint (S24); the dual-degeneracy preprint on Salvagnin's page (S23); the SCIP 8.0, 9.0 and 10.0 reports on arXiv (S27, S29, S30).
- **COPT era.** Conference programmes (S31, S33–S37), the company pages of I²DAMO and COPT GmbH (S39, S40) and the author list of the COPT user guide (S41).
- **Others' accounts.** The GCG team page (S42) and the acknowledgements or history sections of six ZIB doctoral theses on DepositOnce (S43–S48).
- **What failed.**
  - ZIB OPUS (opus4.kobv.de), which holds most ZIB-Reports and the publication records, answers with an Anubis proof-of-work bot wall. It was not bypassed. Copies on the GWDG mirror, Optimization Online, his homepage and co-authors' pages were used instead. ZIB-Reports 14-35, 15-10, 17-34, 17-56 and 19-17 were **not read**.
  - The Mathematics Genealogy Project has no record for the family name Gamrath (searched 2026-12-05). Thorsten Koch's MGP entry lists five students, not him (S49).
  - The ISMP 2024 programme site did not resolve. An INFORMS 2023 programme page found by search returned HTTP 410. Google Patents returned no rendered content to WebFetch.
  - YouTube: ten yt-dlp searches (his name, COPT, Cardinal Optimizer presolving, MIP Workshop 2024, SCIP 7.0 branching) and the 189-video listing of the "Mixed Integer Programming" channel found no recording of a talk by him (S55).
  - No interview, podcast, blog post or oral history by him was found.

### Tag legend

- **[stated]**: his own words: thesis acknowledgements, introductions and conclusions, his homepage, talk abstracts submitted under his name.
- **[practice]**: what he did, from dated records: papers, reports, code-contribution statements, programme and committee listings, repository records.
- **[observed]**: what others wrote about him: colleagues' theses, release-report acknowledgements, the GCG team page.
- **[inferred]**: my reading. It is not evidence.
- **P / S**: primary or secondary source.
- **Quotations.** Text inside quotation marks is verbatim and comes only from sources under a Creative Commons licence: his doctoral thesis (S8, CC BY 4.0), the 2020 dual-degeneracy paper (S23, CC BY 4.0) and the theses of Miltenberger and Witzig (S45, S46, CC BY 4.0). Everything taken from other sources (homepage, talk abstracts, ZIB-Reports, colleagues' theses under copyright) is paraphrased and marked "(paraphrase)". Talk and paper titles are given in italics.

---

## 0. The trajectory in one paragraph [inferred, built from §§1–7]

Gamrath's career runs through one code base and then out of it. He came to optimization as a student assistant (TU Berlin 2006–07, ZIB 2007–10) and wrote, as his diploma thesis of March 2010, the first version of GCG, a generic branch-cut-and-price solver built on SCIP. He did not stay with decomposition. From July 2010 he held a SAP-funded research position at ZIB, began his doctorate with the creation of MIPLIB 2010, and for the next nine years was one of SCIP's main developers, working on the MIP core: branching (strong branching with domain propagation, branching on multi-aggregated variables, lookahead, dual degeneracy), presolving and structure-based start heuristics. Side projects followed ZIB's commitments: the DIMACS Steiner tree challenge, reoptimization, MIPLIB 2017. His questions came from two places: SAP's supply-chain models, judged by the best solution found within the customer's time limit, and mismatches he saw inside the solver (predicted versus realized child bounds; node counts that mix decision quality with side-effects). In October 2019 he moved to I²DAMO, a Berlin company and partner of ZIB's Research Campus MODAL, to head the SCIP 7.0 release. In February 2020, one month before his doctoral defence, he began developing the commercial solver COPT in a cooperation with Cardinal Operations. Since then he has published no new research paper. His public trace is talks (a 2021 introduction to COPT; new presolving reductions in COPT in 2023 and 2024) and committee work for the MIP Workshop (2025 poster awards, 2026 Land-Doig competition). The two research plans his thesis announced in 2020, a further article on degeneracy in branching and machine learning to imitate lookahead branching, have no public trace.

## 1. Dated timeline

| When | What | Tag | Src |
|---|---|---|---|
| 2004-10 → 2010 | Studied applied mathematics (Wirtschaftsmathematik) at TU Berlin, minors in economics and computer science; degree Dipl.-Math. oec. | practice, P | S1, S3, S8 title page |
| 2006–2007 | Student assistant, Combinatorial Optimization & Graph Algorithms group, TU Berlin | practice, P | S1 |
| 2007–2010 | Student assistant, Department of Mathematical Optimization, ZIB | practice, P | S1 |
| 2010-03-16 | Diploma thesis *Generic Branch-Cut-and-Price* (title page: written under PD Dr. M. Lübbecke; homepage and ZIB list add Grötschel): the first GCG, an extension of SCIP, tested on four problem classes against SCIP's branch-and-cut | practice, P | S10, S1, S2 |
| 2010 | SEA 2010 (Ischia), LNCS 6049: *Experiments with a Generic Dantzig-Wolfe Decomposition for Integer Programs*, with Lübbecke | practice, P | S11 |
| 2010 | SAP started an academic-industrial cooperation with the SCIP developers at ZIB and FAU Erlangen-Nürnberg; SCIP 1.2.0 predates the work, SCIP 2.0 came shortly after it began (paraphrase) | practice (team), P | S22 §§1.1, 9 |
| 2010-07-01 | Research assistant, ZIB Department of Mathematical Optimization (ORCID start date). SAP funded the position: he thanks SAP "for funding my position at ZIB" | practice / stated, P | S3, S1, S8 p. i |
| 2010–2011 | First doctoral project: "the creation of MIPLIB 2010" (S8 p. i); paper in MPC 3(2), June 2011. He maintained MIPLIB 2010 from its release until MIPLIB 2017 (homepage, paraphrase) | stated / practice, P | S8, S12, S1 |
| 2011–2020 | Member of the Berlin Mathematical School | practice, P | S1 |
| 2011 | INFORMS Annual Meeting (Charlotte): talks on MIPLIB 2010 and on GCG (with Bergner, Lübbecke, Puchert) | practice, P | S1 |
| 2012 | EURO (Vilnius), ISMP (Berlin), INFORMS (Phoenix), SCIP Workshop (Darmstadt): talks on the SCIP Optimization Suite 3.0, on branching in SCIP and on GCG 1.0 | practice, P | S1 |
| 2012-12 | ZIB-Report 12-46: strong branching with domain propagation; appeared at CPAIOR 2013 (Yorktown Heights, 18–22 May 2013) | practice, P | S13 |
| 2013-08 | ZIB-Report 13-48: three presolvers developed on SAP supply-chain instances (with Koch, Martin, Miltenberger, Weninger) | practice, P | S15 |
| 2013 | Talks at EURO/INFORMS (Rome) and at Optimisation in Industry (Melbourne, on SAP supply-chain problems); optimization part of a fall school in Hanoi (with Miltenberger) | practice, P | S1 |
| 2014-08 | Journal version: *Improving strong branching by domain propagation*, EURO J. Comput. Optim. 2(3) | practice, P | S14 |
| 2014 | Combinatorial Optimization Workshop (Aussois), IFORS (Barcelona); summer school on algorithm engineering (*Designing and Engineering the SCIP Optimization Suite*, with Grötschel) | practice, P | S1 |
| 2014 | 11th DIMACS Implementation Challenge (Steiner trees), website hosted by ZIB: listed for organizational assistance and as a member of the SCIP-Jack team that competed; presented the competition results at the final workshop (ICERM, Providence, December 2014); ZIB-Report 14-35 on SCIP-Jack | practice, P | S38, S1, S2 |
| 2015 | CPAIOR 2015 (Barcelona): branching on multi-aggregated variables (with Melchiori, Berthold, Gleixner, Salvagnin). SEA 2015 (Paris, 29 June–1 July): reoptimization (with Hiller, Witzig). Book chapter on structure-based primal heuristics. MPC presolving paper (online 2015-06-05). ISMP (Pittsburgh) talk; EWO seminar (Carnegie Mellon) on the SCIP Optimization Suite | practice, P | S16, S17, S18, S15, S1 |
| 2015-07 → 2016-02-29 | SCIP 3.2 released in July 2015; its report (ZIB-Report 15-60) lists him first, ahead of 20 co-authors who follow in alphabetical order | practice, P | S26 |
| 2016-11 | ZIB-Report 16-45 on the SAP cooperation (journal: J. Comput. Math. 37(6), online 2021-07-01 per Crossref) | practice, P | S22, S6 |
| 2016 | CORS (Banff) talk and MIP Workshop poster (Coral Gables) on structure-based heuristics | practice, P | S1 |
| 2016-12-02 | SCIP-Jack paper online, MPC 9(2) 2017 | practice, P | S19 |
| 2017 | OR 2017 (Berlin): the fair node number, "joint work with a master student I supervised at ZIB, Christoph Schubert (now at SAP SE)" (S8 p. 5); proceedings 2018. ZIB-Report 17-56 (fix-and-propagate heuristics) | practice / stated, P | S20, S8, S2 |
| 2017–2018 | Co-author of the SCIP 4.0, 5.0 and 6.0 reports | practice, P | S2 |
| 2019-04-06 | *Structure-driven fix-and-propagate heuristics for mixed integer programming*, MPC 11(4), online | practice, P | S21 |
| 2019 | ZIB-Report 19-17 *Exploiting Dual Degeneracy in Branching* (Berthold, Gamrath, Salvagnin) | practice, P | S2 |
| 2019-07 | MIPLIB 2017 preprint; he sat on the 21-member MIPLIB 2017 committee and submitted 76 instances | practice, P | S24 |
| 2019-10 | Joined I²DAMO GmbH and headed SCIP development for release 7.0 (homepage, paraphrase); "I2DAMO hired me to manage the SCIP 7.0 release" (S8 p. i) | stated, P | S1, S8 |
| 2019 | INFORMS Annual Meeting (Seattle): talk *Branching Improvements in SCIP 7.0* | practice, P | S1 |
| 2020-02 | Began developing the COPT Cardinal Optimizer in a cooperation with Cardinal Operations (homepage, paraphrase) | stated, P | S1 |
| 2020-03-20 | Doctoral defence at TU Berlin; advisor Koch; referees Koch and Domenico Salvagnin; chair Tilo Schwalger | practice, P | S8, S9 |
| 2020-03-30 | SCIP 7.0 report (ZIB-Report 20-10), first author; affiliation ZIB and I²DAMO. Its code-contribution statement credits him with degeneracy-aware hybrid branching and lookahead branching (paraphrase) | practice / observed, P | S25 |
| 2020-10 | *An exploratory computational analysis of dual degeneracy in mixed-integer programming*, EURO J. Comput. Optim. 8(3-4); affiliation I²DAMO | practice, P | S23, S5 |
| 2020-11-10 | Thesis made available on DepositOnce under CC BY 4.0 | practice, P | S9 |
| 2020-11-28 | Last update of his ZIB homepage | practice, P | S1 |
| 2021-01-07 | MIPLIB 2017 paper online (MPC 13(3), CC BY 4.0); he is third author | practice, P | S24 |
| 2021-09-01 | OR 2021 (online conference, Bern): talk *Introduction to the Cardinal Optimizer* in session WB-05 *Software for OR – Solvers I* | stated, P | S31, S32 |
| 2021-12-16 | SCIP 8.0 report (arXiv), co-author, affiliation ZIB Department AIS2T and I²DAMO; its contributions section attributes no item to him | practice / observed, P | S27 |
| 2023-06-15 | ACM TOMS version of the SCIP 8.0 report | practice, P | S28 |
| 2023-08-23 | ICIAM 2023 (Tokyo): online talk *New MIP presolving techniques in the Cardinal Optimizer*, affiliation COPT GmbH, in a minisymposium organized by Koch and Shinano | stated, P | S33 |
| 2024-02-27 | SCIP 9.0 report: not an author; named among those thanked for various contributions (paraphrase) | observed, S | S29 |
| 2024-06-04 | MIP Workshop 2024 (University of Kentucky): talk *New Presolving Techniques in the Cardinal Optimizer*; the speaker list gives his affiliation as COPT Cardinal Operations | stated, P | S34 |
| 2025-06-03/06 | MIP Workshop 2025 (University of Minnesota): poster award committee, listed as COPT | practice, P | S35 |
| 2025-11-23 | SCIP 10.0 report: not an author | observed, S | S30 |
| 2026 (deadline 20 March; results presented 19 May) | MIP Workshop 2026 (UConn Stamford): organizing committee of the Land-Doig MIP competition on GPU-accelerated primal heuristics; listed as COPT on the results slides | practice, P | S36 |
| 2026-07, 2026-09 | Two new presolve preprints cite his 2015 presolving and 2019 fix-and-propagate papers | observed, S | S51, S52 |
| 2026-12-05 | ZIB member page shows position Guest; ORCID still lists ZIB employment with no end date | practice, P | S2, S3 |

## 2. Lineage

**Upstream.**
- Diploma (2010). The title page says the thesis was written under PD Dr. M. Lübbecke (S10). His homepage names Lübbecke and Martin Grötschel as supervisors (S1); ZIB's list names both as advisors (S2). In the acknowledgements he credits Lübbecke and Marc Pfetsch with steering his studies toward the topic of the thesis, and Grötschel with awakening his interest in combinatorial optimization (S10 p. iii, paraphrase). [stated, P]
- Doctorate (2010–2020). He thanks Grötschel for "supervising me during my first years as a PhD student" and Koch for taking over the supervision after Grötschel retired (S8 p. i). The repository names Koch as advisor; referees Koch and Domenico Salvagnin (Padua); chair Tilo Schwalger; TU Berlin group *Software und Algorithmen für die diskrete Optimierung*; funding acknowledged: BMBF 05M14ZAM, Research Campus MODAL (S8 title page, S9). [stated / practice, P]
- Koch's own record in MGP: PhD TU Berlin 2004, advisors Grötschel and Alexander Martin; five students listed (Berthold, Eifler, Gleixner, Heinz, Humpola). MGP has no entry for Gamrath (S49). [S]
- Apprenticeship in the code. He thanks Achterberg for starting SCIP and Berthold, Kati Jarck, Heinz and Winkler, "who introduced me to the code and accompanied me on my first years as a SCIP developer" (S8 p. i). [stated, P]

**Peers and long-term collaborators** (co-authorship, S2, S4) [practice, P]:
- Domenico Salvagnin (Padua): MIPLIB 2010 onward; branching on multi-aggregated variables (2015); dual degeneracy (2019–2020); his doctoral referee. He calls Salvagnin's involvement in MIPLIB 2010 the start of a long cooperation (S8 p. i, paraphrase).
- Timo Berthold: heuristics (2015, 2019), branching (2015), degeneracy (2019–2020), by then at Fair Isaac.
- Stefan Heinz and Michael Winkler: the fix-and-propagate heuristics (2015, 2019); both later at Gurobi (S8 p. 5).
- Koch, Gleixner, Miltenberger (his office mate from his first day as a PhD student; S8 p. ii, S45), Weninger and Martin (FAU; presolve and SAP), Hiller and Witzig (reoptimization), Rehfeldt, Maher, Shinano (SCIP-Jack).

**Downstream.**
- Christoph Schubert: master's student he supervised at ZIB; co-developed the fair node number (OR 2017); afterwards at SAP SE (S8 p. 5). [stated, P]
- Anna Melchiori (Padua, later World Food Programme; S8 p. 5): co-author of the 2015 multi-aggregation paper; whether he supervised her is not documented.
- His student assistants, unnamed, are thanked "who contributed to my research and supported me during their time at ZIB" (S8 p. i). [stated, P]
- Jakob Witzig, co-author of the 2015 reoptimization paper, thanks him (with Hendel, Miltenberger and Serrano) "for all the support during my time at ZIB and during finishing this thesis" (S46). [observed, S]
- No doctoral student of his is documented. He never held a faculty post. [inferred from S1–S3, S49]

## 3. Turns and what triggered them (each as a fork)

### T1. Into generic decomposition (diploma, finished March 2010)
- **Situation.** In his diploma introduction he describes branch-and-price applications as almost always ad hoc and problem specific, with generic codes (DIP, BaPCod) in development that still required the user to define the problem structure; SCIP already offered branch-and-price as a framework (S10 ch. 1, paraphrase). [stated, P]
- **Options open** [inferred]: a problem-specific branch-and-price study, or a generic layer on an existing solver.
- **What he did.** He built GCG as an extension of SCIP: given a user-defined block structure, it performs a Dantzig-Wolfe reformulation and solves the original and the extended problem simultaneously. He tested it on bin packing, vertex colouring, capacitated p-median and a resource allocation problem, against SCIP's branch-and-cut (S10 chs. 1, 7, 8). [practice, P]
- **What came of it.** In his tests GCG outperformed SCIP on all four classes, using no problem-specific knowledge beyond the structure (S10 ch. 8, paraphrase). Smaller findings: pseudocosts halved the solving time on the capacitated p-median class but did not pay off on the resource allocation instances; cutting planes in the original formulation found nothing on these classes (S10 ch. 8, paraphrase). The SEA 2010 paper with Lübbecke (S11) is still the reference GCG asks users to cite (S42). GCG became part of the SCIP Optimization Suite (S1) and was developed further in Lübbecke's group at RWTH Aachen; the GCG team page lists Lübbecke as project initiator and Gamrath for the original concept and development (S42). [practice / observed]
- **What he left open.** He named as the most challenging question whether a significant share of problems profits from generic branch-cut-and-price when the structure is not known in advance, which requires deciding whether and how to reformulate (S10 p. 128, paraphrase). [stated, P] His last GCG items are talks at INFORMS 2011 and 2012 with Bergner, Lübbecke and Puchert (S1). [practice, P]
- **How he explained it.** Only the acknowledgement that Lübbecke and Pfetsch steered him to the topic (S10 p. iii, paraphrase). No later account was found.

### T2. From decomposition to the MIP core and a benchmark library (2010)
- **Situation.** Diploma submitted in March 2010; research position at ZIB from 1 July 2010 (S3), funded by SAP (S8 p. i). SAP began its cooperation with the SCIP developers in 2010 (S22 §1.1, paraphrase). [stated / practice, P]
- **Options open** [inferred]: a doctorate continuing GCG, or work on SCIP's core, which the SAP project needed.
- **What he did.** His first doctoral project was "the creation of MIPLIB 2010" (S8 p. i), published in June 2011 (S12); he then maintained MIPLIB 2010 until MIPLIB 2017 (S1, paraphrase) and worked on SCIP's MIP core. [stated / practice, P]
- **How he explained it.** Not stated. [inferred] The funding source and ZIB's commitments, not a stated research preference, set the direction. ZIB today files nearly all of his 2010–2021 papers, the 2010 GCG paper included, under its SAP project (S50). [observed, S]

### T3. A customer as the test bed (SAP, 2010–2016)
- **Situation.** SAP's supply network planning optimizer (SNP Optimization) relies on MIP; customers expect good solutions within tight, instance-specific time limits; SAP supplied a benchmark set of real SNP instances of small, medium and large size (S22 §§1, 9, paraphrase). The team wrote that the cooperation exposed solver bottlenecks that public benchmark sets hide (S22 §1.1, paraphrase). [stated (team), P]
- **What they did** (team practice; he is first author, see §8 on author order). They measured progress by the best primal bound found within each instance's time limit and by the mean primal gap over time, not by time to optimality. They tuned SCIP for this class: the probing presolver was disabled because on these large instances it found few reductions at a high cost, and heuristics were made more aggressive. They built presolvers (stuffing singleton columns, dominating columns, connected components) and structure-based heuristics on these instances and then checked them on general MIPLIB sets, aiming at low overhead where the structure is absent (S15 §7; S22 §9, paraphrase). The presolving paper gives as its motivation Bixby and Rothberg's finding that switching off root presolving costs about a factor of ten (S15 p. 2, paraphrase). [practice, P]
- **What came of it.** Solution quality on SAP's set improved with every SCIP release from 1.2.0 to 3.1.0; in the end all but one instance got a solution within its limit, the exception being an LP with more than 5 million variables and constraints. First versions of the structure-based heuristics entered SCIP 2.1.0; the three presolvers entered SCIP 3.0.0, where the detection of independent components had the largest effect (S22 §9, paraphrase). [practice (team claim), P]
- **How they explained it.** They wrote that they exploited supply-chain structures without tying themselves to specific models, and that some features work better inside the general solver than outside it (S22 §10, paraphrase). [stated (team), P]

### T4. Better predictions in branching (2012–2020)
- **Situation.** In 2012 modern branching rules combined pseudocosts with strong branching, used where pseudocosts were missing or unreliable (S13 p. 1, paraphrase). [stated, P] In the thesis he still called the prediction question open: "How should the effect of a branching decision be predicted?" (S8 p. 2). [stated, P]
- **Trigger.** In ZIB-Report 12-46 he wrote that the dual bound strong branching computes for a child often differs from the bound the node gets later, mainly because of domain propagation and global domain changes (S13 p. 2, paraphrase). [stated, P]
- **What he did.** He ran the node's domain propagation inside strong branching before solving each auxiliary LP (CPAIOR 2013, S13; journal 2014, S14). He then studied lookahead branching (thesis ch. 4) and, with his master's student Schubert, built a measure, the fair node number, because tree size mixes the quality of branching decisions with side-effects of the rule (S8 ch. 2; S20). [practice, P]
- **What came of it.** Inside SCIP's default hybrid branching, strong branching with domain propagation cut the average time on hard instances by 10% (S8 p. 3) or 11% (S8 p. 222; see Contradictions). It is one of three of his methods enabled by default in SCIP 7.0 (S8 p. 223). Lookahead branching went into SCIP 7.0 as code he wrote (S25) but not as a default (S8 p. 223). [practice, P]

### T5. Exploiting structure found in instances (SAP-era heuristics to 2020)
- **Multi-aggregated variables (2014–2015, with the Padua group).** Branching on general disjunctions given by variables that presolve had multi-aggregated away. On standard benchmark sets "multi-aggregations were too rare and not impactful enough to observe considerable improvements" (S8 p. 223); on hard scheduling instances it was 26% faster than full strong branching (S8 p. 223). Not a default. [stated / practice, P]
- **Structure-driven fix-and-propagate heuristics (from SCIP 2.1.0 to the 2019 paper).** Fixing orders driven by the clique table, the variable bound graph and the variable locks (S18, 2015; S21, 2019). They found solutions for almost 60% of the test instances and cut time on hard instances by more than 8% (S8 p. 223); default in SCIP 7.0 (S8 p. 223). Their first versions came out of the SAP work in SCIP 2.1.0 (S22 §9, paraphrase). [practice, P]
- **Dual degeneracy (2019–2020, with Berthold and Salvagnin).** An exploratory study that introduced a new degeneracy measure, the variable-constraint ratio of the optimal face (S23), and branching rules that use alternative LP optima; degeneracy-aware hybrid branching became a SCIP 7.0 default (S8 p. 223) and was implemented by him (S25). The paper's abstract states the field's position then: "only a few methods have been published that either avoid or exploit dual degeneracy" (S23). [stated / practice, P]

### T6. Projects that followed ZIB's commitments (2014–2021)
- **DIMACS 11 and SCIP-Jack (2014–2017).** ZIB hosted the challenge website; the organizers were Johnson, Koch, Werneck and Zachariasen, with organizational assistance from Gamrath, Juhl, Maher and Rehfeldt. The SCIP-Jack team (Gamrath, Koch, Maher, Rehfeldt, Shinano) competed in the official phase; the rules said the competition experiments would be run at ZIB under Koch's supervision, and the first-phase results were compiled by the ZIB team (S38, paraphrase). [practice, P] He presented the competition results at the final workshop (S1). Rehfeldt's thesis records that Rehfeldt was the main developer of the early SCIP-Jack, with significant contributions from Gamrath, Koch, Maher and Winkler, and that more than 95% of the 2021 code was newly written by Rehfeldt (S43 §6.1.1, p. 168, paraphrase). [observed, S]
- **Reoptimization (2015, with Hiller and Witzig).** The paper's trigger: algorithms that solve sequences of similar MIPs as subproblems, as decomposition methods do, solve each from scratch (S17 §1, paraphrase). They warm-started SCIP from the final search frontier of the previous run; the feature shipped in SCIP 3.2 (S26). [stated / practice, P] [inferred] The trigger links back to his GCG work, where pricing problems differ only in the objective.
- **MIPLIB 2017 (preprint 2019, paper 2021).** Committee member, contributor of 76 instances, third author of the paper (S24). When the committee work began is not stated in the sources read. [practice, P]

### T7. Release management (2012–2020)
- He presented the SCIP Optimization Suite 3.0 at EURO, ISMP and INFORMS in 2012 (S1). He is first author of the SCIP 3.2 report although the other 20 authors follow in alphabetical order (S26); [inferred] he edited or coordinated that report, which his homepage does not claim. Gleixner thanked him and Miltenberger for taking much SCIP and SoPlex maintenance work off his hands (S44 acknowledgements, paraphrase). [practice / observed]
- He headed SCIP development for release 7.0 (S1, paraphrase) and is first author of its report (S25). Of Gleixner's role he wrote that he appreciated the work of coordinating software and research "only now that I got the chance to try doing this myself" (S8 p. ii). [stated, P]
- The SCIP 7.0 report claims that 7.0 is about 14% faster than 6.0 on the whole MIP test set, 24% on instances solved by either version and 31% on the [100, 7200] s bracket (S25 §2.2, paraphrase). [practice (team claim), P]

### T8. Leaving ZIB: a MODAL partner company, then a commercial solver (October 2019, February 2020)
- **Situation.** His thesis was unfinished: "it’s been more than nine years now since I started as a PhD student" (S8 p. i). By the company's own account, its legal predecessor was founded in 2014 to carry prototypes of ZIB's Research Campus MODAL into production, specialising in gas transport networks; with the end of MODAL's first funding phase in 2019 it was converted into I²DAMO, which stayed a MODAL partner for 2020–2025 (S39, paraphrase). [observed, S]
- **What he did.** He joined I²DAMO in October 2019: "I2DAMO hired me to manage the SCIP 7.0 release, which allowed me to wrap-up some of my projects in SCIP and to spend a few more months on writing this thesis" (S8 p. i). From February 2020 he developed COPT in a cooperation with Cardinal Operations (S1, paraphrase). [stated, P] COPT GmbH in Berlin shares its office address and managing director with I²DAMO, and I²DAMO lists copt.de among its industry partners (S39, S40). [practice, P] [inferred] The cooperation probably runs through this Berlin company; no source says so.
- **How he explained it.** Only the I²DAMO step, in the sentence above. No statement of why he chose COPT, or of his role there, was found. In the same acknowledgements, written around the time he started at COPT, he described colleagues who now develop commercial optimization software as having "moved to the “dark side”" (S8 p. i). He also recalls "running a spin-off company" with Koch among his ZIB experiences (S8 p. i); the company is not named. [stated, P]

### T9. The COPT era: from papers to talks (2020–2026)
- **Publications.** No new research paper since 2020 in DBLP, OpenAlex, the arXiv API or Optimization Online (S4, S5, S53, S54). Later items are publications of earlier work (MIPLIB 2017 in 2021; the SAP paper's journal version, online 2021) and the SCIP 8.0 report (2021, ACM TOMS 2023), whose contributions section names no item of his (S27). [practice, P]
- **Talks** [stated, P]:
  - OR 2021, 1 September 2021: a general introduction to COPT as a fairly new solver, covering problem classes, algorithms and interfaces, with the focus on the MIP capabilities of the latest release (S31, paraphrase).
  - ICIAM 2023, 23 August 2023, online, affiliation COPT GmbH: common structures in real-world instances whose mathematical analysis produced new presolving reductions in COPT, with computational results (S33, paraphrase).
  - MIP Workshop 2024, 4 June 2024: new presolving techniques in COPT, from reductions based on precedence graphs and symmetry relations to improvements of probing; the instances that prompted each analysis; computational results per reduction (S34, paraphrase).
- [inferred] The pattern of 2013 has returned: structure found in instances from practice, analysed into a reduction for a general-purpose solver, then tested for its impact. The difference is that the code is closed and only the talk abstracts are public.

## 4. Entry and exit timing relative to the consensus

- **Generic branch-and-price (diploma 2010; GCG talks to 2012).** He entered while generic codes were still being built (his 2010 introduction names DIP and BaPCod as in development; S10 ch. 1, paraphrase), so alongside the field rather than after a consensus. He left after the 2012 GCG 1.0 talks (S1); automatic structure detection was developed by others in Lübbecke's group (S42 lists the 2011 IPCO paper on partial convexification by Bergner et al.). [practice / inferred]
- **Benchmark libraries (MIPLIB 2010 in 2010–2011; MIPLIB 2017, preprint 2019, paper 2021).** A core member of two libraries that define the field's test sets: MIPLIB 2010 as a new doctoral student, MIPLIB 2017 as committee member and contributor (S8, S24). [practice, P]
- **Branching prediction (2012–2020).** He entered a mature topic (strong, hybrid and reliability branching were established; his thesis cites Achterberg and Wunderling 2013 on the branching rule's large share of solver performance, S8 p. 2) and refined it from inside a solver. [practice / inferred]
- **Presolve (2013–2015; 2023–2024).** He entered after Bixby and Rothberg had shown presolve's weight (S15 motivation) and before the wave of presolve papers and libraries of 2016–2020 (e.g. PaPILO in SCIP 7.0, S25) [inferred]. He returned to presolve at COPT (S33, S34). His 2015 paper is still cited in 2026 presolve work (S51). [observed, S]
- **Dual degeneracy (2019–2020).** Early: the paper says few methods existed (S23), and his thesis predicted "the treatment of degeneracy in MIPs will gain more and more attention in the next years" (S8 p. 223). Uptake: SCIP 9.0's Lagromory separator cites his degeneracy analysis and runs only above a degeneracy threshold (S29 §3.4.1, paraphrase). [stated / observed]
- **Machine learning for branching.** He surveyed ML-based branching and node selection (S8 §§1.3.4, 1.4.6) and planned to imitate lookahead branching with ML: "We are in contact with different machine learning scientists regarding possible cooperations in that direction" (S8 p. 224). No paper of his followed. [stated / inferred: an exit before entry, coinciding with the move to COPT]
- **GPU-accelerated MIP (2026).** Present as a judge, not an author: organizing committee of the 2026 competition on GPU-accelerated primal heuristics (S36). [practice, P]
- **SCIP authorship.** Co-author of every SCIP Optimization Suite report from 3.2 (2016) to 8.0 (2021); thanked but not an author in 9.0 (2024); absent from 10.0 (2025) (S2, S27, S29, S30). [practice / observed]

## 5. Era and resource context of each practice

- **Student years (2006–2010).** SCIP 1.x era at ZIB; the diploma code is a SCIP extension; test classes taken from the branch-and-price literature (S10). Single developer on a new code, inside a strong institute group (thanks to Achterberg for implementation hints, S10 p. iii, paraphrase). [practice, P]
- **Doctoral researcher and main SCIP developer (2010–2019).** He describes SCIP as the solver "of which the author has been a main developer for the last nine years" (S8 p. 222). Resources: a SAP-funded position with access to SAP's real instances and customer time limits (S8, S22); the Berlin Mathematical School and the BMBF Research Campus MODAL (S1, S9); a SCIP team whose release reports carry 20–35 authors (S25–S27); ZIB's compute cluster. Test sets: MIPLIB 3, 2003 and 2010 benchmark sets (MMM, 168 instances) plus COR@L (MMMC, 496 instances), run with several random seeds against performance variability, because "the research presented in this thesis has mostly been performed before the release of MIPLIB 2017" (S8 p. 46). [stated / practice, P] Era note [inferred]: a doctorate stretched over more than nine years alongside release and maintenance duties is an option that a staff position at a solver-developing institute allows, not a model for a three-year doctorate.
- **Release head at I²DAMO (2019–2020).** A small Berlin company and MODAL partner paid for release management (S8 p. i, S39). SCIP 7.0's test protocol: a 514-instance base MIP set selected with the MIPLIB 2017 method, five random seeds per instance, shifted geometric means with shifts of 1 s and 100 nodes, a 7200 s limit, Intel Xeon Gold 5122 nodes (S25 §2.1, paraphrase). [practice (team), P]
- **Commercial developer at COPT (2020–).** Closed-source solver of Cardinal Operations; a Berlin company, COPT GmbH (S40). Other former SCIP-community researchers appear in COPT's orbit: Felipe Serrano was listed with the affiliation Cardinal Optimizer, Germany at MIP South America 2025 (S37), and Nils-Christian Kempke's 2026 thesis thanks Cardinal Operations as his employer (S48). [observed, S] Public output is limited to talks and committee roles. [practice]

## 6. Failures, abandoned directions and admitted limits (dated)

1. **2010, GCG.** Cutting-plane separation on the original formulation found no cuts on the four test classes; pseudocosts did not pay off on the resource allocation instances; automatic detection of structure and the decision to reformulate were left open (S10 ch. 8, paraphrase). [stated, P]
2. **2011–2013, SAP.** The probing presolver was switched off for SAP's instances because it found few reductions at high cost; one SAP instance, an LP with more than 5 million variables and constraints, still got no solution within the customer's limit (S22 §9, paraphrase). [practice (team), P]
3. **2015 (and thesis 2020), multi-aggregated variables.** No considerable gain on standard benchmark sets; the rule pays only on scheduling instances and did not become a default (S8 p. 223). [stated, P]
4. **2020, lookahead branching.** With default settings abbreviated lookahead branching reduced the tree size by 21% but was 19% slower than full strong branching; only the pseudocost-based variant was faster (by more than 13%) (S8 pp. 222–223, paraphrase). Not a SCIP default (S8 p. 223). [stated, P]
5. **2020, announced follow-up on degeneracy.** The thesis says "an article covering the other contributions of the chapter is in preparation" (S8 p. 5). No such article was found by 2026-12-05 in DBLP, OpenAlex, the arXiv API or Optimization Online; ZIB-Report 19-17 remains the only text (S2, S4, S5, S53, S54). [stated / practice; absence from these indexes is not proof that it was abandoned]
6. **2020, ML imitation of lookahead branching.** Announced cooperation (S8 p. 224); no publication found. The thesis closes by leaving "those research projects for future work" (S8 p. 224). [stated, P]
7. **2014–2021, SCIP-Jack.** The early version he contributed to was almost entirely rewritten by Rehfeldt (S43, paraphrase). [observed, S]
8. **2010–2020, the doctorate's length.** More than nine years (S8 p. i), finished only after he left ZIB's payroll for I²DAMO (S8 p. i, S1). [stated, P]
9. **2021–2026, publication stop.** No new paper or preprint since moving to COPT (§T9). [practice / inferred: not a failure as such, but the record of his COPT work is talk abstracts only]

## 7. Latest activity and the last 12 months (2025-12-05 → 2026-12-05)

- **MIP Workshop 2026 (UConn Stamford, 18–21 May 2026).** Member of the seven-person organizing committee of the 2026 Land-Doig MIP competition (chair: Christian Tjandraatmadja), affiliation COPT on the results slides. The theme was GPU-accelerated primal heuristics without full discrete solvers as subroutines; submissions were due 20 March 2026; 11 submissions; evaluation by primal integral and primal gap (shifted geometric means), a hidden instance set, reruns of second-round entries and a Borda count over committee rankings; results presented on 19 May 2026 (S36, paraphrase). [practice, P; his personal share of the jury work is not stated]
- **No paper, preprint or talk by him** was found in the window (S4, S5, S53, S54, S55; MIP 2026 lists him only as committee member, S36; MIP South America, 9–12 December 2025, does not list him, S37).
- **Citations of his older work in 2026.** A July 2026 preprint on variable implications in presolve cites his 2015 presolving and 2019 fix-and-propagate papers; a September 2026 study of presolve heuristics in HiGHS describes his structure-driven fix-and-propagate heuristics (S51, S52, paraphrase). [observed, S]
- **Status records on 2026-12-05.** ZIB member page: position Guest, Applied Optimization department, listed as a member of the project Optimization of Gas Transport (S2); the project page lists him among its members but no publication of his (S50). ORCID: ZIB employment since 2010 without an end date (S3). [practice, P]
- **Just before the window.** MIP Workshop 2025 poster award committee (June 2025, S35); SCIP 10.0 report without him (November 2025, S30).

## 8. Pointers for the synthesis [inferred]

- **Where his problems came from.** Two sources recur: instances from practice (SAP's models in 2010–2016, COPT's in 2023–2024) analysed into general-purpose reductions and heuristics, and mismatches inside the solver (predicted versus realized bounds; tree size confounded by side-effects) turned into a method or a measure.
- **How he judged a method.** "We evaluated each method in two steps" (S8 p. 222): first success in the method's own task (fair node number, primal integral, solutions found), then the effect on SCIP's solving time with default settings. Default status in a release was the bar he reported against ("The methods presented in three of the chapters are used by default", S8 p. 2).
- **Organization.** One code base at a time: SCIP (2010–2019), then COPT (2020–). His publication record tracks the open-code period.
- **Caution on attribution.** Several ZIB papers list authors alphabetically (SCIP-Jack 2014/2017, presolving 2015, reoptimization 2015, ZIB-Report 19-17), so first authorship there does not show who led. Rehfeldt's account of SCIP-Jack (S43) shows the risk.
- **Candidate events for sealed tests** (dated, with a fork): the 2012 decision to run propagation inside strong branching; the SAP-era decision to switch off probing for customer instances; the 2015/2020 negative result for multi-aggregation branching on standard sets; the 2019 move from ZIB to I²DAMO to finish SCIP 7.0 and the thesis.

---

## Contradictions (kept, not reconciled)

1. **Current employer.** ORCID shows ZIB employment from 2010-07-01 with no end date (S3); his homepage says research assistant at ZIB 2010–2019, then I²DAMO from October 2019 and COPT development from February 2020 (S1); the ZIB member page lists him as a guest (S2); OpenAlex's last known institution is ZIB (S5); programmes of 2023–2026 give COPT GmbH or COPT (S33–S36).
2. **Diploma thesis.** Called a diploma thesis on its title page and homepage (S10, S1) but a master's thesis in ZIB's list (S2). Supervisors: the title page names only Lübbecke; the homepage and ZIB's list add Grötschel (S10, S1, S2). ORCID dates the end of studies to May 2010 (S3); the thesis is dated 16 March 2010 (S10).
3. **Who conceived GCG.** The diploma says GCG was developed by its author and thanks Lübbecke and Pfetsch for steering him to the topic (S10); the GCG team page credits Gamrath with the original concept and Lübbecke as project initiator (S42).
4. **SCIP-Jack.** Gamrath is first author of ZIB-Report 14-35 and of the 2017 MPC paper, in alphabetical author order (S2, S19); Rehfeldt's thesis says Rehfeldt was the main developer of the early SCIP-Jack and lists Gamrath among significant contributors (S43).
5. **Year of the SAP paper.** ZIB's list gives J. Comput. Math. 37, 2019 (S2); Crossref gives volume 37, issue 6 with online date 2021-07-01 (S6); OpenAlex lists 2021 (S5).
6. **Figures inside the thesis.** Strong branching with domain propagation in default hybrid branching, hard instances: 10% faster (S8 p. 3) versus 11% (S8 p. 222). Degeneracy in full strong branching: almost 40% fewer strong-branching calls and 19% less time on hard instances (S8 p. 4) versus up to 34% fewer strong-branching LP solves with sandbox settings and more than 12% less time on standard benchmark sets with default settings (S8 p. 223). Different subsets and settings may explain the gap; the thesis does not say.
7. **Generic stance versus class-specific settings.** The SAP paper says the team exploited supply-chain structure without tying itself to specific models (S22 §10, paraphrase), while the same paper reports SCIP parameters customised for this class, probing switched off and heuristics made more aggressive (S22 §9, paraphrase).
8. **Tone versus move.** In early 2020 he wrote of colleagues who develop commercial software as having moved to the "dark side" (S8 p. i), while he had begun developing COPT in February 2020 (S1). A tension in tone, not a factual contradiction.
9. **SCIP 8.0.** He is a co-author of the SCIP 8.0 report (S27, S28), but its contributions section attributes no item to him (S27); SCIP 9.0 thanks him for contributions without authorship (S29).

## Gaps

- **Why he moved to COPT, and his role there** (title, team, scope): not found. No interview or personal statement.
- **COPT-era technical content.** No paper, preprint or slide deck; the MIP 2024 page links no slides for his talk; ICIAM 2023 and OR 2021 have abstracts only. COPT is closed code, so what he changed inside it cannot be checked.
- **Recordings.** No video or audio of any of his talks was found (S55).
- **The spin-off company** he ran with Koch (S8 p. i) is not named; that it was I²DAMO's 2014 predecessor is a guess.
- **Release roles.** Whether he coordinated SCIP 3.0 (talks only) or 3.2 (first authorship only) is unconfirmed.
- **Students.** Only Schubert's master's thesis is documented; MGP has no entry for him (S49).
- **Unread ZIB-Reports.** 14-35, 15-10, 17-34, 17-56 and 19-17, and the OPUS records, are behind the Anubis wall; the SEA 2010, MIPLIB 2010, EJCO 2014, CPAIOR 2015, 2015 book chapter, MPC 2017, OR 2017 and MPC 2019 papers were checked by metadata only (not read).
- **Conference programmes not checked or not reachable:** INFORMS 2020–2026 (a 2023 page returned HTTP 410), ISMP 2024 (site did not resolve), EURO and IFORS meetings. Talks there may be missing from §1.
- **MIPcc26 jury.** The winning team included Koch, Berthold and Gleixner; the rules exclude organizers related to participants from the final jury (S36, paraphrase). Whether that applied to him is not stated.
- **Patents.** Google Patents could not be rendered; none found.
- **GCG hand-over.** When development moved fully to Aachen is not dated in any source read.
- **The degeneracy follow-up and the ML cooperation.** Absent from four indexes (DBLP, OpenAlex, arXiv, Optimization Online); a paper under another title or venue cannot be excluded.

## Differences from the prior

1. **Overturned.** The common picture of an academic ZIB SCIP developer is out of date: since February 2020 he has developed the commercial solver COPT (S1), and since 2021 his public output consists of talks and committee work, with no new papers (S31, S33–S36; S4, S5, S53, S54).
2. **Overturned.** Practice 5's "later transfer to industrial-scale supply-chain models": the SAP cooperation started in 2010 together with his ZIB position and paid for it; it framed his whole ZIB period rather than following it (S22 §1.1, S8 p. i, S1, S50).
3. **Overturned (attribution).** SCIP-Jack as his output: Rehfeldt was the main developer of the early SCIP-Jack, Gamrath a significant contributor; his first-author position follows alphabetical order (S43, S19, S38).
4. **Deepened.** Doctorate: defended 20 March 2020 at TU Berlin; Grötschel supervised the first years, Koch took over; referees Koch and Salvagnin; exact title *Enhanced predictions and structure exploitation in branch-and-bound*; more than nine years in all (S8, S9).
5. **Deepened.** GCG: diploma dated 16 March 2010 under Lübbecke; topic steered by Lübbecke and Pfetsch; four test classes on which GCG beat SCIP; the open question he left; the GCG page's split of credit (S10, S42).
6. **Deepened.** The I²DAMO question: joined in October 2019, hired to manage SCIP 7.0 (S1, S8); first author of the 7.0 report (S25) and of the 3.2 report out of alphabetical order, coordination of 3.2 inferred only (S26).
7. **Deepened.** Practice 4 (evaluation): the two-step evaluation, the fair node number built with a master's student, the MMM and MMMC test sets with several seeds, SAP's customer-oriented primal measures (S8, S20, S22, S25).
8. **Deepened.** Practice 2 (reuse what search computed): the stated trigger of strong branching with propagation, the mismatch between predicted and realized child bounds (S13); the stated trigger of reoptimization, sequences of similar MIPs in decomposition (S17).
9. **Deepened, with a counter-case.** Practice 3 (generic over problem-specific): generic code, but class-specific parameter settings for SAP (S22 §9); branching on multi-aggregated variables paid only on scheduling instances (S8 p. 223).
10. **Deepened.** Unsure item 3: he is first author of the 2020 degeneracy analysis and co-author of ZIB-Report 19-17 (S23, S2); reoptimization was joint with Witzig and Hiller (S17); tree-size estimation in SCIP 7.0 was by Anderson, Le Bodic, Hendel and Pfetsch, not by him (S25).
11. **New.** MIPLIB 2010 was his first doctoral project and he maintained it until 2017; MIPLIB 2017 committee member and contributor of 76 instances (S8, S1, S24).
12. **New.** DIMACS 11: organizational assistance to the challenge while his team competed (S38).
13. **New.** Dated failures and dropped plans: multi-aggregation branching on standard sets, the lookahead slowdown, the announced degeneracy article and ML cooperation without trace (S8 pp. 5, 222–224; S4, S5, S53, S54).
14. **New.** His exit from SCIP authorship: 8.0 without an attributed contribution (2021), thanks only in 9.0 (2024), absent from 10.0 (2025) (S27, S29, S30).
15. **New.** COPT-era talks (2021, 2023, 2024) on an introduction to COPT and on new presolving reductions, and MIP Workshop committee roles (2025, 2026) (S31, S33–S36).
16. **New.** Alphabetical author order in several ZIB papers makes first authorship an unreliable signal of who led (S15, S17, S19, S2) [inferred from the author lists].
17. **Deepened.** The prior's "results appear first as ZIB-Reports": true for 2012–2019, when each journal paper has a ZIB-Report preprint (S2); since 2020 there are no reports or preprints at all (S53, S54).

## Sources

- S1. Gamrath, G. Personal homepage at ZIB (projects, short CV, theses, selected talks), last updated 2020-11-28. https://www.zib.de/userpage/gamrath/ (read 2026-12-05). Primary.
- S2. Zuse Institute Berlin. Member page "Gamrath, Gerald, Dr." with full publication list, position and projects. https://www.zib.de/members/gamrath (read 2026-12-05). Primary.
- S3. ORCID public record 0000-0001-6141-5937 (employment, education, works), pub.orcid.org API v3.0 (read 2026-12-05). Primary.
- S4. DBLP person 77/8030, 13 records 2010–2023, via the DBLP SPARQL endpoint with `scripts/dblp_works.py` (2026-12-05). Secondary.
- S5. OpenAlex author A5062061516, works and raw affiliation strings, https://api.openalex.org (2026-12-05). Secondary.
- S6. Crossref REST API metadata (titles, volumes, dates, affiliations, licences) for the DOIs below (2026-12-05). Secondary.
- S7. DataCite record for DOI 10.14279/depositonce-10710 (2026-12-05). Secondary.
- S8. Gamrath, G. *Enhanced predictions and structure exploitation in branch-and-bound*. Doctoral thesis, TU Berlin, defended 2020-03-20. DOI 10.14279/depositonce-10710, CC BY 4.0. Read: title page, pp. i–ii, 1–5, 45–47, 221–224. Primary.
- S9. DepositOnce item record for S8 (advisor, referees, dates, funding, group). https://depositonce.tu-berlin.de/handle/11303/11820. Primary.
- S10. Gamrath, G. *Generic Branch-Cut-and-Price*. Diplomarbeit, TU Berlin, 16 March 2010. PDF linked from S1 (https://www.zib.de/userpage/gamrath/publications/gamrath2010_genericBCP.pdf). Read: acknowledgments (p. iii), ch. 1, ch. 8. Primary.
- S11. Gamrath, G.; Lübbecke, M. E. *Experiments with a Generic Dantzig-Wolfe Decomposition for Integer Programs*. SEA 2010, LNCS 6049, 239–252. DOI 10.1007/978-3-642-13193-6_21. Metadata only (not read). Primary.
- S12. Koch, T.; Achterberg, T.; Andersen, E.; Bastert, O.; Berthold, T.; Bixby, R. E.; Danna, E.; Gamrath, G.; Gleixner, A. M.; Heinz, S.; Lodi, A.; Mittelmann, H.; Ralphs, T.; Salvagnin, D.; Steffy, D. E.; Wolter, K. *MIPLIB 2010*. Math. Program. Comput. 3(2), 103–163, 2011. DOI 10.1007/s12532-011-0025-9. Metadata only. Primary.
- S13. Gamrath, G. *Improving Strong Branching by Propagation*. CPAIOR 2013, LNCS 7874, 347–354. DOI 10.1007/978-3-642-38171-3_25. Preprint ZIB-Report 12-46 (December 2012), GWDG mirror https://webdoc.sub.gwdg.de/ebook/serien/ah/ZIB/ZR-12-46.pdf, pp. 1–2 read. Primary.
- S14. Gamrath, G. *Improving strong branching by domain propagation*. EURO J. Comput. Optim. 2(3), 99–122, 2014. DOI 10.1007/s13675-014-0021-8. Metadata only. Primary.
- S15. Gamrath, G.; Koch, T.; Martin, A.; Miltenberger, M.; Weninger, D. *Progress in presolving for mixed integer programming*. Math. Program. Comput. 7(4), 367–398, 2015. DOI 10.1007/s12532-015-0083-5. Preprint ZIB-Report 13-48 (August 2013), GWDG mirror https://webdoc.sub.gwdg.de/ebook/serien/ah/ZIB/ZR-13-48.pdf, pp. 1–2 and §7 read. Primary.
- S16. Gamrath, G.; Melchiori, A.; Berthold, T.; Gleixner, A. M.; Salvagnin, D. *Branching on Multi-aggregated Variables*. CPAIOR 2015, LNCS 9075, 141–156. DOI 10.1007/978-3-319-18008-3_10. Metadata only (content via S8). Primary.
- S17. Gamrath, G.; Hiller, B.; Witzig, J. *Reoptimization Techniques for MIP Solvers*. SEA 2015, LNCS 9125, 181–192. DOI 10.1007/978-3-319-20086-6_14. Preprint ZIB-Report 15-24, https://optimization-online.org/2015/05/4898/, abstract and §1 read. Primary.
- S18. Gamrath, G.; Berthold, T.; Heinz, S.; Winkler, M. *Structure-Based Primal Heuristics for Mixed Integer Programming*. In *Optimization in the Real World*, Mathematics for Industry, Springer Japan, 37–53, 2015/2016. DOI 10.1007/978-4-431-55420-2_3. Metadata only. Primary.
- S19. Gamrath, G.; Koch, T.; Maher, S. J.; Rehfeldt, D.; Shinano, Y. *SCIP-Jack—a solver for STP and variants with parallelization extensions*. Math. Program. Comput. 9(2), 231–296, 2017. DOI 10.1007/s12532-016-0114-x. Metadata only. Primary.
- S20. Gamrath, G.; Schubert, C. *Measuring the Impact of Branching Rules for Mixed-Integer Programming*. Operations Research Proceedings 2017, 165–170, 2018. DOI 10.1007/978-3-319-89920-6_23. Metadata only (content via S8 ch. 2). Primary.
- S21. Gamrath, G.; Berthold, T.; Heinz, S.; Winkler, M. *Structure-driven fix-and-propagate heuristics for mixed integer programming*. Math. Program. Comput. 11(4), 675–702, 2019. DOI 10.1007/s12532-019-00159-1. Metadata only (content via S8). Primary.
- S22. Gamrath, G.; Gleixner, A.; Koch, T.; Miltenberger, M.; Kniasew, D.; Schlögel, D.; Martin, A.; Weninger, D. *Tackling Industrial-Scale Supply Chain Problems by Mixed-Integer Programming*. J. Comput. Math. 37(6), 866–888. DOI 10.4208/jcm.1905-m2019-0055. Preprint ZIB-Report 16-45 (November 2016), https://optimization-online.org/2016/11/5741/, §§1, 9, 10 read. Primary.
- S23. Gamrath, G.; Berthold, T.; Salvagnin, D. *An exploratory computational analysis of dual degeneracy in mixed-integer programming*. EURO J. Comput. Optim. 8(3-4), 241–261, 2020. DOI 10.1007/s13675-020-00130-z, CC BY 4.0. Preprint http://www.dei.unipd.it/~salvagni/pdf/dual-degeneracy.pdf, abstract and §1 read. Primary.
- S24. Gleixner, A.; Hendel, G.; Gamrath, G.; et al. *MIPLIB 2017: data-driven compilation of the 6th mixed-integer programming library*. Math. Program. Comput. 13(3), 443–490, 2021. DOI 10.1007/s12532-020-00194-3, CC BY 4.0. Preprint https://optimization-online.org/2019/07/7285/ (committee footnote, submitter table, affiliations read). Primary.
- S25. Gamrath, G.; Anderson, D.; Bestuzheva, K.; et al. *The SCIP Optimization Suite 7.0*. ZIB-Report 20-10, 2020-03-30. https://optimization-online.org/2020/03/7705/ (abstract, §2, §4.4, code contributions, affiliations read). Primary.
- S26. Gamrath, G.; Fischer, T.; Gally, T.; et al. *The SCIP Optimization Suite 3.2*. ZIB-Report 15-60, 2016-02-29. https://optimization-online.org/2016/03/5360/ (front matter read). Primary.
- S27. Bestuzheva, K.; Besançon, M.; Chen, W.-K.; et al. (35 authors incl. Gamrath). *The SCIP Optimization Suite 8.0*. arXiv:2112.08872, 2021-12-16 (affiliations, contributions and acknowledgements read). Primary.
- S28. Bestuzheva, K.; et al. *Enabling Research through the SCIP Optimization Suite 8.0*. ACM Trans. Math. Softw. 49(2), 2023. DOI 10.1145/3585516. Crossref affiliation only. Primary.
- S29. Bolusani, S.; Besançon, M.; Bestuzheva, K.; et al. *The SCIP Optimization Suite 9.0*. arXiv:2402.17702, 2024-02-27 (acknowledgements and §3.4.1 read). Secondary.
- S30. Hojny, C.; Besançon, M.; Bestuzheva, K.; et al. *The SCIP Optimization Suite 10.0*. arXiv:2511.18580, 2025-11-23 (author list). Secondary.
- S31. OR 2021 technical programme (EURO conference system), session WB-05 *Software for OR – Solvers I*, talk 3. https://www.euro-online.org/conf/admin/tmp/program-or2021.pdf. Primary.
- S32. *Operations Research Proceedings 2021* (University of Bern, 31 August–3 September 2021). DOI 10.1007/978-3-031-08623-6 (Crossref record, for the conference dates). Secondary.
- S33. ICIAM 2023 Tokyo, registered data for minisymposium 01036, talk [02296]. https://iciam2023.org/registered_data?id=01036. Primary.
- S34. Mixed Integer Programming Workshop 2024, programme page. https://www.mixedinteger.org/2024/. Primary.
- S35. Mixed Integer Programming Workshop 2025, posters page. https://www.mixedinteger.org/2025/posters.html. Primary.
- S36. Mixed Integer Programming Workshop 2026 page, https://www.mixedinteger.org/2026/; MIPcc26 competition page, https://www.mixedinteger.org/2026/competition/; results slides of 2026-05-19, https://www.mixedinteger.org/2026/competition/competition_slides.pdf. Primary.
- S37. MIP Workshop South America 2025 (Viña del Mar, 9–12 December 2025). https://www.mixedinteger.org/MIPSouthAmerica/2025/. Secondary.
- S38. 11th DIMACS Implementation Challenge: home, organization and competition pages. https://dimacs11.zib.de/. Primary.
- S39. I²DAMO GmbH website: home, about/services, research and software pages. https://www.i2damo.de/ (read 2026-12-05). Secondary.
- S40. COPT GmbH website: home and Impressum. https://www.copt.de/ (read 2026-12-05). Secondary.
- S41. Ge, D.; Huangfu, Q.; Wang, Z.; Wu, J.; Ye, Y. *Cardinal Optimizer (COPT) User Guide*. arXiv:2208.14314 (author list). Secondary.
- S42. GCG website, team members and citation request. https://gcg.or.rwth-aachen.de/ (read 2026-12-05). Secondary.
- S43. Rehfeldt, D. *Faster algorithms for Steiner tree and related problems: from theory to practice*. Doctoral thesis, TU Berlin, 2021. DOI 10.14279/depositonce-12470. §6.1.1, p. 168. Secondary.
- S44. Gleixner, A. M. *Exact and fast algorithms for mixed-integer nonlinear programming*. Doctoral thesis, TU Berlin, 2015. DOI 10.14279/depositonce-4938. Acknowledgements. Secondary.
- S45. Miltenberger, M. *Linear programming in MILP solving*. Doctoral thesis, TU Berlin, 2023. DOI 10.14279/depositonce-22309, CC BY 4.0. Acknowledgements. Secondary.
- S46. Witzig, J. *Infeasibility analysis for MIP*. Doctoral thesis, TU Berlin, 2022. DOI 10.14279/depositonce-15389, CC BY 4.0. Acknowledgement. Secondary.
- S47. Hendel, G. *Adaptive solver behavior in mixed-integer programming*. Doctoral thesis, TU Berlin, 2022. DOI 10.14279/depositonce-15958, CC BY 4.0. Acknowledgements (SAP cooperation; proofreading). Secondary.
- S48. Kempke, N.-C. *Structure- and hardware-aware algorithms for large-scale linear and mixed-integer linear optimization*. Doctoral thesis, TU Berlin, accepted 2026-09-17. DOI 10.14279/depositonce-26867. Acknowledgements. Secondary.
- S49. Mathematics Genealogy Project: search for family name "Gamrath" (0 records, 2026-12-05); entry of Thorsten Koch, https://www.mathgenealogy.org/id.php?id=117700. Secondary.
- S50. ZIB project pages *Development of new Linear and Integer Programming Techniques to solve Supply Chain Management Problems* (https://www.zib.de/research/projects/development-new-linear-and-integer-programming-techniques-solve-supply-chain) and *Optimization of Gas Transport* (https://www.zib.de/research/projects/optimization-gas-transport), read 2026-12-05. Secondary.
- S51. Chen, W.-K.; Li, C.-L.; Wang, Z.-W.; Dai, Y.-H.; Li, Z.-S.; Lu, M. *Exploiting Variable Implications in Presolve for Mixed Integer Programming*. arXiv:2607.04313, 2026-07-05. Secondary.
- S52. Spoorendonk, S. *Presolve heuristics in HiGHS: implementation and computational study*. arXiv:2609.22938, 2026-09-19. Secondary.
- S53. Optimization Online search for "Gamrath" (10 entries, 2015–2021). https://optimization-online.org/?s=Gamrath (2026-12-05). Secondary.
- S54. arXiv API queries `au:Gamrath` and `ti:"SCIP Optimization Suite"` (2026-12-05). Secondary.
- S55. YouTube searches with yt-dlp (ten queries) and the video listing of the "Mixed Integer Programming" channel (189 videos), 2026-12-05: no talk by him found. Secondary.
