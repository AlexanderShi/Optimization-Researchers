# Gerald Gamrath · 04 Students and collaborators

- **Researcher**: Gerald Gamrath (ORCID 0000-0001-6141-5937; DBLP pid 77/8030; homepage https://www.zib.de/userpage/gamrath/).
- **Dimension**: research agent 04 (framework §二): supervision style, group habits, lab and team culture, tacit knowledge, collaborators.
- **Research date**: 2026-12-05.
- **Sources consulted**: 43 entries under Sources (49 documents, because S30 groups six theses that were checked and turned out only to cite him, and S42 two versions of one CV). 20 primary, 23 secondary. 29 entries were opened and read in whole or in part; the other 14 were used as records, search indexes or negative checks. S41–S43 were added on 2026-12-05, when two review findings on this note were checked. WebSearch calls: 5 of 5. Three of them led to useful pages (his ZIB member page, Koch's list of supervised theses, the SCIP 6.0.0 documentation of the lookahead rule); two found nothing relevant. Everything else came from curl on known URLs and from open APIs: DBLP SPARQL, OpenAlex, Crossref, DataCite, ORCID, arXiv, GitHub REST, the DepositOnce (TU Berlin) REST API and the Optimization Online WordPress API.
- **Blocked, not bypassed**: dblp.org person pages and ZIB's report server OPUS (opus4.kobv.de) answered every request with an Anubis proof-of-work bot check; global-sci.com (the J. Comput. Math. landing page) answered with a Cloudflare block. None of these was circumvented. DBLP was read through its public SPARQL endpoint, and the ZIB-Reports needed here through their Optimization Online copies.
- **Prior snapshot**: `00-prior.md` was read first. It records what a model believed before the research and is never cited as a source.
- **Local corpus**: `references/sources/{papers,talks,essays,software,publications}` held only placeholder files, so there is no user-supplied material and nothing below is marked as such. `private/` was not opened. No transcripts were saved: no recording or slide deck of any of his talks was found.
- **Quotations**: 17 verbatim quotations of a phrase or sentence, each checked by a script against the downloaded text (whitespace normalised): 13 from theses that DepositOnce publishes under CC BY 4.0 (Gamrath 2020, Hendel 2022, Witzig 2022, Miltenberger 2023), two from his homepage, one commit message and one talk abstract. Besides these, a few labels and fragments are quoted exactly as they appear: role labels on the GCG and SCIP sites, fields of the ZIB member page, the German title-page line of the diploma thesis, names of test subsets, and the two-word phrases "dark side" and "significant contributions". Everything else is paraphrase, and each paraphrase points to a page, section, file or commit range. Private details in acknowledgements (family members, friends) are deliberately left out.

**Tags.** [stated] = Gamrath's own words (thesis acknowledgements and text, homepage, talk abstract, team documents he first-authored, marked as such). [practice] = what he did (papers, code, commits, records). [observed] = what someone else reported (colleagues' theses, pages run by others). [inferred] = this note's interpretation, which is not evidence. *primary* means the document is itself the evidence; *secondary* means someone else's report. As the task requires, what colleagues say about his supervision, team habits or tacit knowledge is attributed ("according to <who>, <source>") and marked secondary.

---

## 0. Bottom line

1. **No doctoral students and no lab of his own.** Gamrath spent 2007–2019 in ZIB's optimization department and its SCIP team (student assistant 2007–2010, research assistant 2010–2019; Dr. rer. nat., TU Berlin, March 2020) and then moved to industry: I²DAMO GmbH from October 2019, development of COPT (Cardinal Optimizer) with Cardinal Operations from February 2020 (S1, S3). Documented supervision is thin: one TU Berlin master's student he supervised at ZIB (Christoph Schubert, 2017), whose thesis Thorsten Koch lists among his own supervised theses; one Padova master's student whose branching rule he brought into SCIP and published with her (Anna Melchiori, 2014–2015; no source found names him as her supervisor); and student assistants he does not name. Most evidence in this dimension is therefore about how he was trained, how he worked in a developer team of 21 to 35 people, and whom he worked with for a decade.
2. **The strongest mentorship evidence is one dated event (E4).** Schubert built lookahead branching inside SCIP's main repository (212 commits, May 2016 to November 2017). Gamrath developed with him a node-count measure that corrects for strong-branching side effects (joint paper, OR 2017), took over the code (114 commits, October 2017 to February 2020), and in his own thesis re-ran the evaluation and printed a correction: the master's thesis had compared against a full strong branching run with an inferior scoring method and so overestimated the gain. The rule shipped in SCIP as a non-default option, and he wrote that he doubted it could enter state-of-the-art hybrid branching.
3. **How he himself was trained [stated]: a peer apprenticeship.** Professors set the direction and supervised (Lübbecke with Pfetsch, Grötschel, then Koch); four senior SCIP developers introduced him to the code; Achterberg gave implementation hints; colleagues read his thesis drafts (S2, S3).
4. **Team culture as colleagues record it [observed]:** mutual proofreading of theses (he proofread at least five colleagues' doctoral theses, 2015–2022), taking over SCIP maintenance from a colleague under pressure (Gleixner 2015), one office shared with the same colleague for almost all of his doctoral years (Miltenberger 2023), shared tooling (Hendel's IPET) and a shared performance-testing protocol, and a per-author code-credit section in the release report he led.
5. **Collaboration pattern [practice]:** collaborations outlast moves to commercial vendors (one 2019 paper joins co-authors from FICO and Gurobi), an originating developer hands a project over gradually (GCG to RWTH Aachen, 2011–2014), and an industry project (SAP, from 2010) is run as one team on a benchmark set the partner supplies.
6. **Gaps:** no student has written about his supervision, and nothing public describes how the COPT team works or whom he mentors there.

---

## 1. Context: positions, resources, era

| When | What | Source | Tag |
|---|---|---|---|
| 2004–2010 | Studies of Wirtschaftsmathematik (applied mathematics) at TU Berlin, minors economics and computer science | S1; S5 (education 2004–2010) | [stated] primary |
| 2006–2007 | Student assistant, Combinatorial Optimization & Graph Algorithms group, TU Berlin | S1 | [stated] primary |
| 2007–2010 | Student assistant, ZIB, Department Mathematical Optimization | S1 | [stated] primary |
| 2008-11-25 | The GCG repository's history begins with a commit under his name (a cvs2svn initialisation) | S11 | [practice] primary |
| 16 Mar 2010 | Diplomarbeit "Generic Branch-Cut-and-Price", TU Berlin; the title page says "bei PD Dr. M. Lübbecke" | S2 | [practice] primary |
| 2010–2019 | Research assistant at ZIB; main project "Advanced Solver Technology for Supply Chain Management", a cooperation with SAP; SAP's optimization group funded the position | S1; S3 p. i | [stated] primary |
| 2011–2020 | Member of the Berlin Mathematical School | S1 | [stated] primary |
| 2014 | Organizational assistance for the 11th DIMACS Implementation Challenge; presented its competition results | S31; S1 | [observed] secondary; [stated] primary |
| Oct 2019 | Joins I²DAMO GmbH, a Berlin company that lists ZIB, TU Berlin and Research Campus MODAL among its research partners (S32); heads the SCIP 7.0 release | S1; S3 p. i | [stated] primary |
| Feb 2020 onward | Develops COPT "in a cooperation with Cardinal Operations" | S1 | [stated] primary |
| 20 Mar 2020 | Doctoral defence, TU Berlin; referees Koch and Salvagnin, chair Schwalger; DepositOnce lists Koch as advisor | S3 title page; S4 | [practice] primary |
| 4 Jun 2024 | MIP Workshop talk; affiliation given as "COPT Cardinal Operations" | S18 | [practice] primary |
| 2026 | ZIB member page: position "Guest", Applied Optimization department, member of the project "Optimization of Gas Transport" | S19 | [observed] secondary |

Resource and era notes:
- **Team size.** Author counts of the SCIP Optimization Suite release reports: 3.2 (2016) 21; 4.0 (2017) 21; 5.0 (2017) 22; 6.0 (2018) 25; 7.0 (2020) 28; 8.0 (2021, journal version 2023, DOI 10.1145/3585516, arXiv:2112.08872) 35 (S21, S8). He is first author of 3.2 and 7.0.
- **Funding.** SAP (his position), the Berlin Mathematical School, and Research Campus MODAL (BMBF grant 05M14ZAM, named in S15, S16, S17) (S3 p. i).
- **Infrastructure he credits.** The department's IT infrastructure and the ZIB library, which obtained the literature he needed typically within a few hours (S3 p. ii) [stated].
- **Compute.** ZIB clusters, one job per node (for example 2.5 GHz Xeon E5-2670v2 nodes with 64 GB for the 2017 branching study, S3 p. 57); release testing with five seeds per instance (S14 p. 4).
- **Code visibility.** SCIP and GCG are open academic code, so commit histories document his practice until 2020. COPT is closed commercial code. Its arXiv user guide lists five other authors (S34), and no COPT-era paper of his appears in DBLP or OpenAlex (S6, S7). After 2020 only a talk abstract documents his work.

---

## 2. Formation: how he was trained

**E1 (2006–2010). From student assistant to diploma: GCG.**
- *Situation*: a TU Berlin student, student assistant first in TU Berlin's COGA group (2006–2007), then at ZIB (2007–2010) (S1).
- *What his supervisors did, in his account* [stated · primary, S2 p. iii]: Marco Lübbecke and Marc Pfetsch steered his studies toward the thesis topic. Lübbecke supervised the thesis, was always available to answer questions, and commented on drafts. Martin Grötschel is credited with awakening his interest in combinatorial optimization and with providing the working atmosphere at ZIB. Five colleagues (Timo Berthold, Stefan Heinz, Jens Schulz, Michael Winkler, Kati Wolter) read earlier versions, and Tobias Achterberg, who started SCIP, gave him many hints on implementation questions.
- *What he did* [practice · primary, S11]: GCG's repository history begins on 2008-11-25 under his name, about 16 months before the diploma. The oldest commits to the core relaxator file (6–9 July 2009) add the relaxator with separation after the first LP solve, vehicle-routing test instances and an odd-cycle separator.
- *What came of it*: the SEA 2010 paper with Lübbecke, "Experiments with a Generic Dantzig-Wolfe Decomposition for Integer Programs" (LNCS 6049, 239–252, DOI 10.1007/978-3-642-13193-6_21), which the GCG website still asks users to cite (S22). The GCG team page lists Lübbecke as project head, "Project initiator, strategic coodination" [sic], and Gamrath among the main developers with "Original concept and development" (S22) [observed · secondary]. The SCIP 3.2 report, which Gamrath first-authored, thanks Lübbecke for his vision of a generic branch-and-price solver and for his encouragement and advice on GCG (S13 p. 26) [stated · primary, team document].
- *Era and resources*: SCIP was a young academic code with a handful of developers; the degree was a pre-Bologna Diplom.
- [inferred] The idea came from the supervisors, the concept and the code from the student, and the code then entered the institute's shared suite. He later followed the same pattern with his own student (E4).

**E2 (2010–2020). The doctoral years: supervision handed over, onboarding by peers.** [stated · primary unless marked; S3 pp. i–ii]
- He was a doctoral student for more than nine years. Grötschel supervised the first years, and Koch took over after Grötschel retired. DepositOnce lists only Koch as advisor (S4); see C4.
- What Koch's trust gave him, in his words: experiences such as SCIP's tenth-birthday celebration, taking part in a DIMACS challenge (E13), and "running a spin-off company" (p. i). The company is not named.
- Peers did the onboarding into the code: Berthold, Kati Jarck, Heinz and Winkler "introduced me to the code and accompanied me on my first years as a SCIP developer" (p. i).
- Visitors brought collaborations. Domenico Salvagnin, a regular visitor, was involved in his first doctoral project (MIPLIB 2010), became a long-term collaborator, and sat on his committee (p. i; E8).
- His view of team leadership, written after he had managed SCIP 7.0 himself: only then did he fully appreciate Ambros Gleixner's work in "coordinating not only the software development but also the research of all members of your group" (p. ii).
- Writing was a group activity. Nine named colleagues proofread parts of the thesis, and four of them (Berthold, Winkler, Heinz, Benjamin Müller) discussed the structure of his introduction and conclusions with him repeatedly (p. ii).
- He shared one office with one colleague, "Matthias", from his first day as a doctoral student almost to the end (p. ii). Matthias Miltenberger confirms this from his side: he thanks "Gerald, my longstanding office mate" and writes "You have been accompanying me at ZIB since day one" (S25 p. iii) [observed · secondary].
- *Era and resources*: an industry-funded position (SAP); the Berlin Mathematical School; Research Campus MODAL; a department where colleagues who had gone to commercial solver companies (his phrase is the "dark side") still kept offices at ZIB (p. i).
- [inferred] The training model was an apprenticeship inside a large shared code base: professors set direction, senior developers taught the code, peers read drafts, visitors brought projects.

---

## 3. Students he supervised or worked with

**E3 (2014–2015, revisited 2020). Anna Melchiori: from a Padova master's thesis into SCIP.**
- *Situation*: Melchiori's master's thesis, "Experiments with branching on general disjunctions" (University of Padova, Dept. of Mathematics, 2014; cited in S3's bibliography), presented a preliminary version of a rule that branches on the disjunctions defined by multi-aggregated variables (S3 p. 169). Who supervised the thesis was not found (Gaps). Salvagnin (Padova) co-authored the resulting paper.
- *What he did* [practice · primary]: on 2015-05-01 he committed "added branching rule branching on fractional multi-aggregated variables" to SCIP (S10). She has no commits in the public history of the file, but the file header lists her as first author and him second (S9). The paper "Branching on Multi-aggregated Variables" (CPAIOR 2015, LNCS 9075, 141–156, DOI 10.1007/978-3-319-18008-3_10) has five authors, Gamrath first and Melchiori second. The rule went out with SCIP 3.2 in July 2015, whose report calls it the first branching rule in SCIP for general MIPs that branches on general disjunctions (S13 p. 10). The SCIP website still lists her among contributors, for the "Multi-aggregated variable branching rule" (S21) [observed · secondary].
- *Options at the fork* [inferred]: make the rule a default, ship it as an option, or drop it. It shipped as an option: its priority in the current source is 0, against 10000 for the default reliability pseudo-cost rule (S9).
- *What came of it, in his later words* [stated · primary, S3]: chapter 6 of his thesis presents updated and extended results (p. 169). On general MIP test sets "the additional overhead did not pay off on average"; the rule did let SCIP solve a few instances it otherwise could not, and it improved a class of resource-allocation and scheduling instances significantly (p. 185). She co-authored no later paper with him (S6, S7).
- *Era*: the SCIP 3.x generation. Those SCIP versions had no random-seed parameter, so variability was triggered by permuting rows and columns (S3 p. 47).
- [inferred] His role was integrator: a prototype written outside ZIB entered the production code through his commit, with the student credited first in the code and second on the paper.

**E4 (2016–2020). Christoph Schubert: lookahead branching and the corrected baseline.**
- *Situation*: Schubert, a TU Berlin master's student working at ZIB, wrote "Multi-Level Lookahead Branching" (TU Berlin, October 2017). Thorsten Koch lists it among the master's theses he supervised (S20); Gamrath describes the joint paper as "joint work with a master student I supervised at ZIB" (S3 p. 5). See C2.
- *What the student did* [practice · primary, S10]: he built the rule inside SCIP's main repository from the start, with 212 commits between 2016-05-13 and 2017-11-16. His first commit copied the branching-rule template; his second carried over common steps from the multi-aggregated branching rule of E3.
- *What they did together* [practice · primary]: the "fair node number", a node count that takes into account side effects of a branching rule (such as domain reductions and cutoffs found during strong branching) that artificially shrink the tree, developed with Schubert (S3 p. 45) and published as "Measuring the Impact of Branching Rules for Mixed-Integer Programming" (Operations Research Proceedings 2017, 165–170, 2018, DOI 10.1007/978-3-319-89920-6_23). The experiment pinned the code by git hash (SCIP 4.0 64aa1cd, SoPlex 3.0 b0cccbd), used the 153 instances of the MMMC set that every rule solved within 8 hours, installed the optimal value as an upper bound, and disabled primal heuristics and conflict analysis for strong-branching children (S3 pp. 57–58). Schubert is a co-author of the SCIP 6.0 release report (2018) (S21).
- *What Gamrath did after the thesis* [practice · primary]: he took over the code (114 commits from 2017-10-11 to 2020-02-14, four of them merge commits, overlapping the student's last weeks; S10, which gives the counting rule). Chapter 4 of his thesis adds a detailed evaluation of scoring methods, two of them new, and further ways to cut the overhead. It also corrects the student's numbers: the master's thesis "used a inferior scoring method for the reference full strong branching run, thus overestimating the positive effect of lookahead branching" (S3 p. 77) [stated · primary; "a inferior" is in the original].
- *Options at the fork* [inferred]: reuse the student's numbers, replace them silently, or re-run against the stronger baseline and say so in print. He did the last.
- *What came of it* [stated · primary, S3 pp. 118–119]: abbreviated lookahead branching reduced tree size by 20.8 % at a slowdown of 18.8 %, and a version that ranks candidates by pseudocosts made better decisions than full strong branching with less effort. On whether lookahead branching could be built into state-of-the-art hybrid rules he wrote "We are skeptical about that" (p. 119). The rule is documented in SCIP 6.0.0 with Schubert and Gamrath as authors (S12), and the code-contributions section of the SCIP 6.0 report credits the two of them with adding it (S41 PDF p. 40); the SCIP 7.0 report credits Gamrath with the lookahead improvements (S14 p. 40); it is still non-default (priority 0; S9). By 2020 Schubert worked at SAP SE (S3 p. 5), the industry partner of Gamrath's project.
- *Era and resources*: SCIP 4.0 to 7.0 (2016–2020); ZIB cluster runs with time limits up to 8 hours; a doctoral student supervising a master's student day to day while a professor holds the formal supervision.
- [inferred] What the record shows of his supervision: the student works in the production code from day one, starting from the template and a neighbouring plugin; supervisor and student design the evaluation measure together; the supervisor later hardens the code, re-baselines the comparison and publishes the correction under his own name; the student's credit stays visible (first in the code header, co-author of the paper and of a release report). No account by Schubert of the supervision was found (Gaps).

**E5. Student assistants.** He thanks "my student assistants who contributed to my research and supported me during their time at ZIB" (S3 p. ii) [stated · primary]. Names, number and tasks were not found anywhere (Gaps).

**E6. Not supervision on the record: reoptimization with Jakob Witzig.** Witzig's master's thesis "Reoptimization Techniques for MIP Solvers" (TU Berlin, 2014) is cited by the SEA 2015 paper of the same title (LNCS 9125, 181–192, DOI 10.1007/978-3-319-20086-6_14), which Gamrath co-authored with Benjamin Hiller and Witzig (S16). SCIP's reopt.c lists Witzig as its only author (S9). ZIB's MODAL-SynLab publication list gives the 2014 thesis, there titled "Reoptimization Techniques in MIP Solvers", with Martin Grötschel and Benjamin Hiller as advisors (S43) [observed · secondary]. In his 2022 doctoral thesis Witzig names Gamrath among four colleagues he thanks "for all the support during my time at ZIB and during finishing this thesis" (S24 p. I) [observed · secondary]. Gamrath is not among the listed advisors; his documented role is co-author of the SEA paper.

---

## 4. Collaborators, and how the collaborations ran

**E7. The co-author network** [practice · primary, S6]. DBLP holds 13 records under 77/8030, from 2010 to 2023. Co-authors by number of shared records: Koch 5, Berthold 5, Gleixner 4, Salvagnin 4, Lübbecke 3, Shinano 3; then Mittelmann, Achterberg, Ralphs, Heinz, Witzig, Weninger, Maher and Rehfeldt with 2 each. OpenAlex lists 27 works, reports and theses included (S7). Neither index has anything after 2023 or anything from his COPT work.

**E8 (2010–2020). Domenico Salvagnin: visitor, co-author, referee** [practice · primary]. Salvagnin worked with him on MIPLIB 2010 (MPC 3(2):103–163, 2011, DOI 10.1007/s12532-011-0025-9), on multi-aggregated branching (E3) and on dual degeneracy: ZIB-Report 19-17, "Exploiting Dual Degeneracy in Branching" (Berthold, Gamrath, Salvagnin, 2019; S3 bibliography, S19), and "An exploratory computational analysis of dual degeneracy in mixed-integer programming" (EURO J. Comput. Optim. 8, 2020, DOI 10.1007/s13675-020-00130-z). He then refereed the thesis (S3, S4). The degeneracy chapter builds openly on earlier work by Berthold and Salvagnin (CPAIOR 2013) and on Berthold's doctoral thesis, where the idea of a cloud of solutions first appeared (S3 p. 121) [stated]. One negative design decision is recorded there: full activity-based bound tightening before cloud sampling cost more than it gained, so they kept the simple approach (S3 p. 155) [stated]. In 2020 the thesis announced that an article covering the chapter's other contributions was in preparation (S3 p. 5); none appears in DBLP or OpenAlex as of 2026-12-05 (S6, S7) [practice; outcome unknown].

**E9 (2013–2019). Structure-driven heuristics with colleagues who moved to vendors.** With Berthold, Heinz and Winkler he wrote "Structure-Based Primal Heuristics for Mixed Integer Programming" (Mathematics for Industry, 2015, DOI 10.1007/978-4-431-55420-2_3), gave a talk at CORS 2016 and a poster at MIP 2016 (S1), and published "Structure-driven fix-and-propagate heuristics for mixed integer programming" (MPC 11(4), 2019, DOI 10.1007/s12532-019-00159-1). By the time of his thesis the co-authors were at Fair Isaac Germany (Berthold; Heinz, who later moved to Gurobi Germany) and Gurobi Germany (Winkler) (S3 p. 5). One paper thus joined the academic solver and two competing commercial ones. [practice · primary] The SCIP code shows the same sharing: heur_clique.c (Heinz, Winkler, Gamrath), heur_vbounds.c (Berthold, Heinz, Schulz, Gamrath), heur_locks.c (Winkler, Gamrath) (S9).

**E10 (2009–2014). Handing GCG over to Aachen** [practice · primary, S11]. In the history of the core file relax_gcg.c (its path before 2023), Gamrath's 102 commits run from 2009-07-06 to 2014-02-21, Martin Bergner's 175 from 2011-05-19 to 2014-05-22, and Christian Puchert's 58 from 2011-05-30 to 2019-11-27; Jonas Witt, Stephen Maher, Michael Bastubbe and Erik Mühmer follow. He presented GCG with Bergner, Lübbecke and Puchert at the INFORMS Annual Meetings of 2011 and 2012 (S1) [stated]. Today's core files still list him first (pricer_gcg.cpp, relax_gcg.c, branch_orig.c, branch_ryanfoster.c), followed by successive Aachen developers (S11). [inferred] A handoff with about three years of overlap: the originating developer kept committing while the new team took over, then stepped back.

**E11 (2010–2019). The SAP cooperation, run as one team.**
- His homepage calls it his main ZIB project: real supply-chain problems, better model formulations, and general and problem-specific methods inside SCIP and SoPlex (S1) [stated]. SAP funded his position (S3 p. i) [stated].
- The joint report (S15; first author Gamrath; eight authors from ZIB, SAP SE and FAU Erlangen-Nürnberg) says that SAP started the academic-industrial cooperation in 2010 with the SCIP developers at ZIB and FAU, and that SAP supplied a benchmark set of small, medium and large instances from real supply network planning scenarios. The authors also write that the cooperation shows solver bottlenecks that tests on public benchmark sets can leave hidden (S15 p. 2), and that SAP's customers typically expected a solution within a few minutes (S15 p. 6) [stated · primary, team document]. Journal version: J. Comput. Math. 37(6):866–888 (DOI 10.4208/jcm.1905-m2019-0055).
- According to Gregor Hendel's thesis, the project had joint workshops with the SAP partners: "I always enjoyed our mutual workshops" (S23, Acknowledgements) [observed · secondary].
- According to Miltenberger's thesis, the SAP instances taught the team that SCIP's infinity value had to be raised from 1e20 to 1e30, and that tolerances could let small violations in the presolved problem grow into an infeasible solution of the original model (S25 p. 121) [observed · secondary].
- Talk: "Solving Challenging Supply Chain Management Problems with the SCIP Optimization Suite" (Gamrath, Miltenberger, Weninger, Koch, Martin; Optimisation in Industry, Melbourne, 2013) (S1) [stated].
- *Era*: a contract that ran from 2010, with Research Campus MODAL funding later (grant 05M14ZAM; S15).

**E12 (2010–2017). MIPLIB 2010 and 2017: committee work.** He writes that he is one of the creators of MIPLIB 2010 and MIPLIB 2017 and that he maintained MIPLIB 2010 from its release until MIPLIB 2017 appeared (S1) [stated]. The MIPLIB 2010 paper (DOI 10.1007/s12532-011-0025-9) has 16 authors. According to Hendel's thesis the MIPLIB 2017 committee had 21 members (S23 p. 58, fn. 5) [observed]; the paper (MPC 13:443–490, 2021, DOI 10.1007/s12532-020-00194-3) has 16 authors with Gamrath third (S8, S40).

**E13 (2014). The 11th DIMACS Implementation Challenge (Steiner trees).** The challenge site credits him, with Daniel Juhl, Stephen Maher and Daniel Rehfeldt, with organizational assistance; the organizers were Johnson, Koch, Werneck and Zachariasen; the tests ran at ZIB under Koch's supervision; the competition rules went through four versions (30 October to 19 November 2014), worked out with all participants on the mailing list (S31) [observed · secondary]. ZIB also fielded an entry, scipjack (Gamrath, Koch, Maher, Rehfeldt, Shinano; S31), and Gamrath presented the competition results at the final workshop (S1) [stated]. According to Rehfeldt, Rehfeldt was the main developer of the early SCIP-Jack, which grew out of integrating Koch's Jack-III into SCIP, with "significant contributions" from Gamrath, Koch, Maher and Winkler (S26 p. 168) [observed · secondary]. Joint paper: "SCIP-Jack—a solver for STP and variants with parallelization extensions" (Mathematical Programming Computation, DOI 10.1007/s12532-016-0114-x).

**E14 (2019–2020). Managing the SCIP 7.0 release.** He writes that I²DAMO hired him to manage the SCIP 7.0 release, which also let him wrap up some of his SCIP projects and spend a few more months on the thesis (S3 p. i), and on his homepage: "There, I was heading the SCIP development for release 7.0." (S1) [stated]. The 7.0 report (28 authors, March 2020) keeps the testing protocol of the 5.0 report (S14 p. 4; H5) and ends with a section on the code contributions of the authors, written to make clear who did what and whom to contact (S14 pp. 39–40) [practice · primary, team document]. That section credits him with degeneracy-aware hybrid branching and lookahead branching (S14 p. 40). He is also first author of the 3.2 report (S13, S21); whether he coordinated that release is not documented [inferred only].

**E15 (2020 onward). COPT.** He develops COPT "in a cooperation with Cardinal Operations" (S1) [stated]. A Berlin company, COPT GmbH, presents COPT as developed by Cardinal Operations and shares its street address with I²DAMO, which lists the COPT site among its industry partners (S33, S32) [observed · secondary]. The COPT user guide (arXiv:2208.14314) lists Dongdong Ge, Qi Huangfu, Zizhuo Wang, Jian Wu and Yinyu Ye as authors, not Gamrath (S34). His MIP 2024 abstract speaks for a team ("we present new presolving techniques implemented in the Cardinal Optimizer"); it says the talk would cover the examples that prompted the team to analyse these structures, and that computational results would be shown for each reduction (S18) [stated · primary]. No slides or video were found. [inferred] The work as described is driven by instances (an example prompts a new reduction) and measured reduction by reduction. Who the team is, and how the work is divided between Berlin and Cardinal Operations, is not documented (Gaps).

**E16. Teaching.** His homepage lists the optimization part of a Fall School on Numerical Mathematics and Optimization (Institute of Mathematics, VAST, Hanoi, 2013, with Miltenberger) and a lecture "Designing and Engineering the SCIP Optimization Suite" (with Grötschel, Summer School on Algorithm Engineering, Bad Herrenalb, 2014) (S1) [stated]. Their content was not read; the summer school's page now returns 404. He does not appear in the CO@Work 2015 or 2020 programmes (S38). No university course of his was found.

---

## 5. Group habits and lab culture

**H1. Reading each other's theses** [practice; observed · secondary for the colleagues' statements].

| Thesis | Year | Gamrath's role | Source |
|---|---|---|---|
| Gleixner, doctoral thesis | 2015 | proofreader | S27 p. iii |
| Jarck, doctoral thesis | 2020 | proofreader | S28 p. v |
| Müller, doctoral thesis | 2020 | proofreader | S29 p. vi |
| Rehfeldt, doctoral thesis | 2021 | proofreader | S26 p. v |
| Hendel, doctoral thesis | 2022 | proofreader | S23, Acknowledgements |
| Gamrath, diploma thesis | 2010 | five colleagues read earlier versions | S2 p. iii |
| Gamrath, doctoral thesis | 2020 | nine colleagues proofread parts; four discussed the structure of introduction and conclusions | S3 p. ii |

**H2. Covering each other's maintenance load.** According to Gleixner (2015), Gamrath and Miltenberger took a lot of SCIP and SoPlex maintenance work off him when he needed it (S27 p. iii) [observed · secondary].

**H3. Social fabric** [observed · secondary unless marked]. According to Witzig, coffee breaks and after-work events in the SCIP team and the department (S24 p. I); according to Jarck, the team spirit of the IP group and the optimization department, and colleagues' invitations to lunch and coffee, which she says she misses (S28 p. v); one office shared with the same colleague from his first doctoral day almost to the end (S3 p. ii [stated]; S25 p. iii); SCIP's tenth-birthday celebration (S3 p. i [stated]).

**H4. Shared tools and reproducibility** [practice · primary]. Both Gleixner (2015, S27 p. iii) and Gamrath (2020, S3 p. 50) evaluated their experiments with Gregor Hendel's Interactive Performance Evaluation Tools (IPET), which Gamrath supplemented with Python and R scripts written for the particular experiment. He gives the SCIP version of every chapter because "the exact version is specified to allow a reproduction of the results" (S3 p. 50), and pins git hashes (S3 p. 57).

**H5. A shared performance-testing protocol** [practice · primary, team document S14 pp. 4–5]. The 7.0 report, which continues the protocol of the 5.0 report, describes: a MIP base test set of 514 instances chosen with the MIPLIB 2017 selection method; "solvable" subsets for routine testing (instances that earlier versions solved with any of five seeds), which the report argues should, if anything, underestimate a positive effect; five seeds per instance, seed zero included, each instance–seed pair counted separately (2,570 MIP observations); exclusion of instances on which versions return numerically inconsistent results; shifted geometric means with shifts of 1 second and 100 nodes; the subsets "affected", [t, T] brackets, "both-solved" and "diff-timeout"; a 7,200-second limit. His own thesis experiments used other conventions, for example a shift of 10 in the 2017 branching study (S3 p. 58) and row and column permutations instead of seeds for older SCIP versions (S3 p. 47). The protocol changed with the era and the code version.

**H6. Credit norms** [practice · primary]. Students appear first in file author lines (branch_lookahead.c, branch_multaggr.c; S9); students co-author release reports (Schubert in 6.0; S21); the 7.0 report has a per-author code-contribution section (S14 pp. 39–40).

**H7. Ties after leaving.** In his account, colleagues who moved to commercial solver companies kept offices at ZIB (S3 p. i) [stated]. In 2026 his ZIB member page lists him as a guest (S19), and Miltenberger (2023) is glad to keep working at ZIB as a guest (S25 p. iii) [observed · secondary].

**Group meetings, code review, onboarding documents**: none described in any source read (Gaps).

---

## 6. Tacit knowledge (labelled; nothing here is a stated method)

- **T1. Students prototype inside the production code.** Both documented students' rules were built in, or brought into, SCIP's main code base, starting from the plugin template and a neighbouring plugin, and were later hardened and maintained by Gamrath (E3, E4). [inferred from practice]
- **T2. Re-baseline a student's comparison before it is published again.** The baseline was strengthened and the correction printed (E4). [stated + practice]
- **T3. Ship a component as an option when the average does not pay, and name the case where it does**: scheduling instances for multi-aggregated branching; very small trees, tight memory or massive parallelism for abbreviated lookahead branching (S3 p. 118) (E3, E4). [stated + practice]
- **T4. A partner's models expose what public test sets hide, numerics included.** The team document says so (S15 p. 2); Miltenberger records the infinity and tolerance lesson (S25 p. 121) (E11). [stated, team document; observed · secondary]
- **T5. A thesis is written with the group.** Drafts circulate among colleagues, and senior colleagues discuss the framing chapters (H1). [stated; observed]
- **T6. Leading a solver team means coordinating the members' research, not only the code.** This is his reading of the role, written after he had held it (E2). [stated]

---

## 7. Failures, abandoned directions, corrected claims (from this dimension)

- **F1.** The 2017 master's thesis overstated the gain of lookahead branching; the corrected results appeared in 2020 (E4).
- **F2.** Branching on multi-aggregated variables did not pay off on average on general MIP and stayed non-default (E3).
- **F3.** He doubted that lookahead branching could be used inside state-of-the-art hybrid rules; it stayed non-default (E4).
- **F4.** Full activity-based bound tightening before cloud sampling was tried and dropped (E8).
- **F5.** The follow-up degeneracy article announced in 2020 has no publication record as of 2026-12-05 (E8).
- No rejected paper and no retraction was found (Gaps).

---

## 8. Where this note feeds the seven layers (framework §一)

| Layer | What this note contributes |
|---|---|
| 7 Research organization | E2, E4, E10, E11, E14; H1–H7; T1, T5, T6 |
| 5 Result judgement | E4 (correction), E3 and E4 (default decisions), F1–F5, T2, T3 |
| 4 Experiment and execution | H4, H5; the E4 setup (git hashes, optimal value as upper bound) |
| 2 Problem choice | E11 (partner instances), E15 (examples prompt reductions); thin |
| 1, 3, 6 | nothing specific from this dimension |

---

## Contradictions

- **C1. What the 2010 thesis was, and who supervised it.** The title page says "Diplomarbeit bei PD Dr. M. Lübbecke" (S2), and the homepage says Diploma, supervised by Lübbecke and Grötschel (S1). The ZIB member page lists a Master's thesis with Lübbecke and Grötschel as advisors (S19), and the SEA 2015 paper (S16, ref. 13) and Müller's thesis bibliography (S29) also call it a master's thesis. Left unreconciled.
- **C2. Who supervised Schubert.** Koch lists the thesis among the master's theses he supervised (S20); Gamrath writes that he supervised Schubert at ZIB (S3 p. 5). Both can hold (formal versus day-to-day supervision), but no source says so.
- **C3. Standing of the student's results.** The header of branch_lookahead.h, still in SCIP master on 2026-12-05, sends readers to Schubert (2017) for a comparison of lookahead branching with SCIP's other branching rules (S9, S12). Gamrath (2020) states that the performance results in that thesis overestimated the effect (S3 p. 77). The code documentation was not updated.
- **C4. Doctoral supervision on record.** DepositOnce lists Koch as the only advisor (S4); the acknowledgements say Grötschel supervised the first years (S3 p. i).
- **C5. Current affiliation.** ORCID shows ZIB employment from 2010 with no end date and no I²DAMO or COPT entry (S5). His homepage says I²DAMO from October 2019 and COPT from February 2020 (S1); the ZIB member page calls him a guest (S19); MIP 2024 lists "COPT Cardinal Operations" (S18).
- **C6. Year of the J. Comput. Math. article.** His thesis bibliography and the ZIB member page give vol. 37, 2019 (S3, S19); Crossref and OpenAlex give 2021 as the issue year (S8, S7).
- **C7. Index error in OpenAlex.** OpenAlex's record for "The SCIP Optimization Suite 3.2" (2016) carries the 28-author list of the 7.0 report (S7). scipopt.org and his thesis bibliography give 21 authors for 3.2 (S21, S3).
- **C8 (minor). Year of the SCIP-Jack paper.** DBLP gives 2017 (S6); Crossref and OpenAlex give 2016 (S8, S7), presumably the online date.

## Gaps

- No first-hand account by any student he supervised. Schubert's thesis is on ZIB OPUS behind the bot check (not bypassed); Melchiori's 2014 Padova thesis was not found in Padova's thesis repository.
- Who supervised Melchiori's master's thesis (Padova, 2014). Salvagnin's CV counts the master's theses he has supervised since 2012 but names none of the students (S42).
- Names, number and tasks of his student assistants.
- No lab guide, onboarding document or coding guideline written by him, and no description of SCIP developer meetings or code review in the sources read.
- Nothing on how the COPT team is organized, who his COPT colleagues are, or whether he mentors anyone there. No COPT-era paper; no slides or video of the MIP 2024 talk; the OR 2021 talk named in team.json was not found (one search, no hit).
- Content of his teaching (Hanoi 2013, Bad Herrenalb 2014) not read; the summer school's page returns 404.
- Which "spin-off company" he helped run during his ZIB years (S3 p. i).
- Whether he coordinated the SCIP 3.2 release.
- Not read because of bot checks or blocks (not bypassed): ZIB OPUS records (thesis advisors, annual reports), DBLP's HTML pages (the SPARQL endpoint was used instead), the J. Comput. Math. landing page.
- No interviews, podcasts, blog posts or profiles of him were found; for a mid-career developer, memorial and Festschrift material does not exist.

## Differences from the prior

- **Deepened (prior §3.1, the doctorate).** Confirmed and dated: "Enhanced predictions and structure exploitation in branch-and-bound", TU Berlin, defence on 20 March 2020, referees Koch and Salvagnin, chair Schwalger (S3, S4). New: Grötschel supervised the first years and Koch took over after Grötschel retired; he was a doctoral student for more than nine years (S3 p. i).
- **Deepened (prior §2.2, GCG).** GCG's repository history begins on 2008-11-25 under his name, while he was a student assistant. The diploma (16 March 2010) was "bei PD Dr. M. Lübbecke", with Lübbecke and Pfetsch steering the topic; his homepage names Grötschel as second supervisor. He kept committing to GCG until February 2014 while Aachen developers took over from 2011 (S1, S2, S11, S22).
- **Deepened (prior §3.2, the move to industry and release coordination).** I²DAMO from October 2019, where he headed SCIP 7.0 (stated twice); COPT with Cardinal Operations from February 2020; a ZIB guest in 2026 (S1, S3, S19). Coordination of SCIP 3.2 is still unverified: he is first author of its report, nothing more (S13).
- **Deepened (prior §3.2, his share of the SAP work).** The SAP cooperation was his main ZIB project, SAP funded his position, and he is first author of the joint ZIB, SAP and FAU report (S1, S3 p. i, S15).
- **Overturned (prior §1.5, "later transfer to industrial-scale supply-chain models").** The SAP work was not a later transfer. It began in 2010, the year he started as research assistant, and ran through his whole ZIB period: talk 2013, report 2016, journal 2019 (S1, S3 p. i, S15 p. 2).
- **Deepened, doubt resolved (prior §3.3, the dual-degeneracy study).** He is in it: second author of ZIB-Report 19-17 and first author of the 2020 EURO J. Comput. Optim. article, both with Berthold and Salvagnin (S3, S8).
- **Deepened (prior §3.3, Witzig and reoptimization).** He co-authored the SEA 2015 reoptimization paper with Hiller and Witzig, but SCIP's reopt.c is Witzig's alone, and ZIB lists Grötschel and Hiller, not Gamrath, as the advisors of Witzig's 2014 master's thesis (S9, S16, S43).
- **New.** One documented master's student (Schubert), the corrected baseline and the jointly built fair node number; the integration of Melchiori's rule; student assistants he does not name (E3–E5).
- **New.** His own account of how he was trained (onboarding by four senior developers, Achterberg's hints, drafts read by colleagues) and of what leading a solver team involves (E1, E2).
- **New.** Team habits that colleagues recorded: proofreading, maintenance cover, office sharing, IPET, the credit section in the release report (H1–H7).
- **New.** Organizational assistance for DIMACS 11 and the results presentation; maintenance of MIPLIB 2010 until 2017; teaching in Hanoi (2013) and Bad Herrenalb (2014) (E12, E13, E16).
- **New.** The COPT-era record: the MIP 2024 talk, COPT GmbH in Berlin, and no COPT-era publications (E15).
- **Deepened (prior §4, the common picture).** Since 2020 he has been a commercial solver developer (COPT) and is a ZIB guest, no longer only a ZIB developer (S1, S19).

## Sources

One line per source: title · author · date · identifier or URL · primary or secondary. "Read" means the text was opened in this run (2026-12-05).

1. S1. Gerald Gamrath, personal homepage at ZIB (projects, short CV, selected talks) · Gamrath · last updated 28.11.2020 · https://www.zib.de/userpage/gamrath/ · primary, read
2. S2. Generic Branch-Cut-and-Price (Diplomarbeit, TU Berlin) · Gamrath · 16 March 2010 · https://www.zib.de/userpage/gamrath/publications/gamrath2010_genericBCP.pdf · primary, read (front matter, acknowledgements)
3. S3. Enhanced predictions and structure exploitation in branch-and-bound (Dr. rer. nat. thesis, TU Berlin; CC BY 4.0) · Gamrath · 2020 · DOI 10.14279/depositonce-10710 (verified at DataCite) · primary, read (acknowledgements, introduction, chapter openings and conclusions, experimental setup)
4. S4. DepositOnce item record of S3 (advisor, referees, licence) · TU Berlin · 2020 · https://depositonce.tu-berlin.de/handle/11303/11820 · primary (record)
5. S5. ORCID public record 0000-0001-6141-5937 (one employment, one education, 13 works) · self-maintained · fetched 2026-12-05 · https://pub.orcid.org/v3.0/0000-0001-6141-5937/activities · primary (record)
6. S6. DBLP person 77/8030 through the SPARQL endpoint (13 records 2010–2023; co-author counts) · dblp · fetched 2026-12-05 · https://sparql.dblp.org · primary (bibliographic)
7. S7. OpenAlex author A5062061516 (27 works) · OpenAlex · fetched 2026-12-05 · https://api.openalex.org/authors/A5062061516 · secondary (index)
8. S8. Crossref metadata for the DOIs cited in this note (all resolved; titles, authors and years checked) · Crossref · fetched 2026-12-05 · https://api.crossref.org · primary (bibliographic)
9. S9. SCIP source file headers, master branch: branch_lookahead.c/.h, branch_multaggr.c, branch_relpscost.c, branch_fullstrong.c, heur_clique.c, heur_vbounds.c, heur_locks.c, presol_domcol.c, reopt.c · SCIP developers · fetched 2026-12-05 · https://github.com/scipopt/scip · primary (artifact), read
10. S10. Commit histories of src/scip/branch_lookahead.c (383 commits) and src/scip/branch_multaggr.c (60 commits) · GitHub REST API · fetched 2026-12-05 · https://github.com/scipopt/scip · primary (artifact). Counting rule for the E4 figures (rerun 2026-12-05, same totals): GET /repos/scipopt/scip/commits with sha=master and path=src/scip/branch_lookahead.c, that is, every commit the API lists for that path on master, merge commits included (22 of the 383), grouped by git author name and dated by author date: "Christoph Schubert" 212 under three e-mail addresses (one merge), "Gerald Gamrath" 114 (four merges, 110 non-merge).
11. S11. GCG repository: first commit (2008-11-25), history of src/relax_gcg.c (591 commits), headers of pricer_gcg.cpp, relax_gcg.c, branch_orig.c, branch_ryanfoster.c · GCG developers · fetched 2026-12-05 · https://github.com/scipopt/gcg · primary (artifact)
12. S12. SCIP 6.0.0 documentation, branch_lookahead.c · SCIP developers · 2018 · https://scipopt.org/doc-6.0.0/html/branch__lookahead_8c.php · primary (artifact documentation), read
13. S13. The SCIP Optimization Suite 3.2 (ZIB-Report 15-60) · Gamrath et al. (21 authors) · February 2016 · https://optimization-online.org/2016/03/5360/ · primary, read in part (§ on branching, acknowledgements)
14. S14. The SCIP Optimization Suite 7.0 (ZIB-Report 20-10) · Gamrath et al. (28 authors) · March 2020 · https://optimization-online.org/2020/03/7705/ · primary, read in part (§2.1, acknowledgements, code contributions)
15. S15. Tackling Industrial-Scale Supply Chain Problems by Mixed-Integer Programming (ZIB-Report 16-45) · Gamrath, Gleixner, Koch, Miltenberger, Kniasew, Schlögel, Martin, Weninger · November 2016; J. Comput. Math. 37(6):866–888, DOI 10.4208/jcm.1905-m2019-0055 · https://optimization-online.org/2016/11/5741/ · primary, read in part (title page, §1, acknowledgements)
16. S16. Reoptimization Techniques for MIP Solvers (preprint of the SEA 2015 paper) · Gamrath, Hiller, Witzig · 2015 · DOI 10.1007/978-3-319-20086-6_14; https://optimization-online.org/2015/05/4898/ · primary, read in part (acknowledgements, references)
17. S17. Structure-driven fix-and-propagate heuristics for mixed integer programming (preprint) · Gamrath, Berthold, Heinz, Winkler · 2019 · DOI 10.1007/s12532-019-00159-1; https://optimization-online.org/2019/03/7129/ · primary, read in part (acknowledgements)
18. S18. Mixed Integer Programming Workshop 2024 programme: "New Presolving Techniques in the Cardinal Optimizer" (abstract), 4 June 2024, University of Kentucky · Gamrath (abstract), MIP 2024 organizers (programme) · 2024 · https://www.mixedinteger.org/2024/ · primary for the abstract, read
19. S19. ZIB member page "Gamrath, Gerald, Dr." (position, department, project, publication list) · ZIB · read 2026-12-05 · https://www.zib.de/members/gamrath · secondary
20. S20. Master theses supervised by Thorsten Koch · Koch · last updated 15 February 2026 · https://www.zib.de/userpage/koch/theses/master-theses/ · secondary, read
21. S21. SCIP Optimization Suite website (current and former developers, further contributors, release-report author lists) · ZIB · read 2026-12-05 · https://www.scipopt.org/index.php · secondary
22. S22. GCG website (team members, citation request) · RWTH Aachen and ZIB · read 2026-12-05 · https://gcg.or.rwth-aachen.de/ · secondary
23. S23. Adaptive solver behavior in mixed-integer programming (doctoral thesis; CC BY 4.0) · Gregor Hendel · 2022 · https://depositonce.tu-berlin.de/handle/11303/17179 · secondary, read (acknowledgements, ch. 3 footnote)
24. S24. Infeasibility analysis for MIP (doctoral thesis; CC BY 4.0) · Jakob Witzig · 2022 · https://depositonce.tu-berlin.de/handle/11303/16612 · secondary, read (acknowledgement)
25. S25. Linear programming in MILP solving (doctoral thesis; CC BY 4.0) · Matthias Miltenberger · 2023 · https://depositonce.tu-berlin.de/handle/11303/23495 · secondary, read (acknowledgments, §6.7)
26. S26. Faster algorithms for Steiner tree and related problems (doctoral thesis) · Daniel Rehfeldt · 2021 · https://depositonce.tu-berlin.de/handle/11303/13694 · secondary, read (acknowledgements, p. 168)
27. S27. Exact and fast algorithms for mixed-integer nonlinear programming (doctoral thesis) · Ambros M. Gleixner · 2015 · https://depositonce.tu-berlin.de/handle/11303/5244 · secondary, read (acknowledgements)
28. S28. Exact mixed-integer programming (doctoral thesis) · Kati Jarck · 2020 · https://depositonce.tu-berlin.de/handle/11303/11067 · secondary, read (acknowledgments)
29. S29. Tighter relaxations in mixed-integer nonlinear programming (doctoral thesis; CC BY-SA 4.0) · Benjamin Müller · 2020 · https://depositonce.tu-berlin.de/handle/11303/10997 · secondary, read (acknowledgements, bibliography)
30. S30. Six further TU Berlin doctoral theses that only cite his work (no personal remark found): Turner 2024 (11303/20944), Eifler 2025 (11303/25121), Mexi 2026 (11303/27750), Kempke 2026 (11303/28027), Hoppmann-Baum 2022 (11303/17058), Pedersen 2026 (11303/28091) · https://depositonce.tu-berlin.de · secondary (checked only)
31. S31. 11th DIMACS Implementation Challenge website: organization and competition pages · challenge organizers · 2014–2015 · http://dimacs11.zib.de/ · secondary, read
32. S32. I²DAMO GmbH website (home, research and development, software) · I²DAMO · read 2026-12-05 · https://www.i2damo.de/ · secondary
33. S33. COPT GmbH website and legal notice · COPT GmbH · read 2026-12-05 · https://www.copt.de/ · secondary
34. S34. Cardinal Optimizer (COPT) User Guide · Ge, Huangfu, Wang, Wu, Ye · 2022 (v4) · arXiv:2208.14314 · secondary (author list only)
35. S35. DepositOnce full-text search for "Gamrath" (24 hits) · TU Berlin REST API · 2026-12-05 · https://api-depositonce.tu-berlin.de/server/api · secondary (discovery)
36. S36. arXiv API author search au:Gamrath (nine hits, two of them his) · arXiv · 2026-12-05 · https://export.arxiv.org/api/query?search_query=au:Gamrath · secondary (discovery)
37. S37. Optimization Online search API (used to locate S13–S17) · Optimization Online · 2026-12-05 · https://optimization-online.org/wp-json/wp/v2/posts · secondary (discovery)
38. S38. CO@Work 2015 and 2020 pages · ZIB · read 2026-12-05 · https://co-at-work.zib.de/berlin2015, https://co-at-work.zib.de/berlin2020 · secondary (checked; no mention of him)
39. S39. MIPLIB 2010 · Koch, Achterberg, Andersen, Bastert, Berthold, Bixby, Danna, Gamrath, Gleixner, Heinz, Lodi, Mittelmann, Ralphs, Salvagnin, Steffy, Wolter · Math. Prog. Comp. 3(2):103–163, 2011 · DOI 10.1007/s12532-011-0025-9 · primary, record only
40. S40. MIPLIB 2017: data-driven compilation of the 6th mixed-integer programming library · Gleixner, Hendel, Gamrath et al. (16 authors) · Math. Prog. Comp. 13:443–490, 2021 · DOI 10.1007/s12532-020-00194-3 · primary, record only
41. S41. The SCIP Optimization Suite 6.0 (ZIB-Report 18-26) · Gleixner et al. (25 authors, Schubert and Gamrath among them) · June 2018 · https://pure.tue.nl/ws/portalfiles/portal/137451871/scipopt_60.pdf (TU/e repository copy with a cover page; PDF p. 40 is report p. 37) · primary, read in part (code contributions of the authors), accessed 2026-12-05
42. S42. Curriculum Vitae, July 2026 (the March 2025 version on his University of Padova page likewise names no students) · Domenico Salvagnin · 2026 · https://www.dei.unipd.it/~salvagni/pdf/mycv.pdf; https://wwwassets.unipd.it/sites/default/files/alkemy_didattica/documents/CV_ABC1209603B44E53EDA74AB2F1B190DF_IT_4.pdf · secondary (checked only: supervised bachelor's and master's theses are counted, not named), accessed 2026-12-05
43. S43. MODAL-SynLab project page (project description and publication list, including Witzig's 2014 master's thesis with its advisors) · ZIB · read 2026-12-05 · https://www.zib.de/research/projects/modal-synlab · secondary (record), read

Not reachable (not counted above): dblp.org HTML and XML person pages and ZIB OPUS (Anubis bot check); global-sci.com (Cloudflare block); the 2014 summer school page at ae.iti.kit.edu (404); the ZIB page of the SAP project (404); the University of Padova thesis repository (no hit for Melchiori 2014); an older CV of Salvagnin at https://www.unipd.it/data/pubbl/pubbl-en/ABC1209603B44E53EDA74AB2F1B190DF.pdf (404 on 2026-12-05; no Wayback Machine snapshot).
