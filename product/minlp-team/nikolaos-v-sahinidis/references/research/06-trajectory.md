# 06 · Research trajectory: timeline, lineage, turns and their triggers

> **Researcher**: Nikolaos V. ("Nick") Sahinidis. Google Scholar PTXe50QAAAAJ · DBLP pid 123/7012 · ORCID 0000-0003-2087-9131 · Mathematics Genealogy Project (MGP) id 22106 · homepage https://sahinidis.coe.gatech.edu/
> **Dimension**: research agent 06 of 06, research trajectory (nuwa research-craft Phase 1)
> **Research date**: 2026-10-10
> **Sources consulted**: 42 listed under "Sources": 20 primary and 22 secondary. Identifiers checked with a tool in this run: 123 DOIs through the Crossref REST API (four of them OSTI report DOIs and one SSRN DOI, all registered at Crossref), of which 79 are cited below, and 14 arXiv ids through the arXiv API, of which 6 are cited below. A script confirmed that every DOI and arXiv id in this file is among the checked ones. WebSearch calls used: 2 of 2.
> **Local corpus**: `references/sources/papers`, `talks`, `essays`, `software` and `publications` held only `.gitkeep` files. There was no user-supplied material, so nothing below is marked "from user-supplied material". `private/` was not opened. I found no talk transcript or video, so nothing was saved under `sources/talks/`.
> **Method**: his **CV** (76 pages, footer "Nick Sahinidis, 7 October 2026"), read in full. It includes 574 dated talks (17 keynotes and plenaries, 204 invited, 264 contributed, 89 seminars), 58 externally funded grants listed under "As Principal Investigator", 36 graduated PhD students and 86 MS students, which serve as a time series of topics. Also: every page of his group website (undated, live on 2026-10-10); the ORCID public API (168 works, employments, educations); the arXiv API; MGP; **The Optimization Firm's** (his company's) BARON, ALAMO and BAM release notes, which date the software back to 1991; Georgia Tech and CMU news items, live or through Wayback snapshots; prize pages; the Springer editorial board of *Mathematical Programming Computation*. Full or partial texts read: the 2019 MINLP editorial, the 2013 DFO review (§1), the 2025 Model-and-Search paper (front matter, §1, §7, declarations), the arXiv version of "The ALAMO approach to machine learning" (abstract, §1), the 2007 MIT colloquium abstract, the 2001 GAMS/BARON poster, and Springer and Crossref abstracts. **DBLP could not be read**: dblp.org, dblp.uni-trier.de and dblp.dagstuhl.de each returned an anti-bot challenge page, so DBLP was not used. ORCID, Crossref and arXiv replaced it.
> **Tags**: [stated] = he said or wrote it ([stated-joint] = a co-authored text; [stated-quoted] = his words as quoted by an institutional news writer) · [practice] = what the record shows he did (papers, code, release notes, grants, CV entries, dates) · [observed] = what others wrote (prize citations, news, colleagues) · [inferred] = my reading, which no source states. Each item also carries **P** (primary) or **S** (secondary).
> **Quoting**: quotations are verbatim, including the sources' curly apostrophes and dashes. A page number is given where the source has pages. Undated web pages are marked "undated, live 2026-10-10".
> **Relation to 01–05**: the other five research files were being written in parallel, and I did not rely on them. I checked every identifier and quote below myself. This file adds the dated timeline, the lineage, the triggers behind each turn, entry and exit timing, failures and dormant lines, and the last 12 months.

---

## 0. Identity and source hygiene

- **Name forms**: "Nikolaos V. Sahinidis" on papers and in MGP; "Nick Sahinidis" at Georgia Tech, at The Optimization Firm and on Scholar. The arXiv author query `au:Sahinidis` returns only his papers (14 entries). The first is 1701.03978 (January 2017), so **his arXiv record starts in 2017**. Earlier work circulated through journals, the BARON FTP and web distribution, and talks. [practice, P]
- **Namesakes inside the group** that can be confused in coauthor lists: **Yan Zhang** (PhD 2013, CO2 storage risk), **Yi Zhang** (visiting PhD student from Zhejiang University 2017–2018 per the CV, later listed as "Yi Zhang (The Optimization Firm, Shanghai, China)" on the group page, and first author of the 2020 domain-reduction paper and the 2025 BARON paper) and **Tong Zhang** (PhD 2019, text mining). [practice, P]
- **CV provenance**: the PDF metadata names a different person ("Susan Cozzens") as document author. This is a Word-template property. The footer of every page reads "Nick Sahinidis, 7 October 2026". I treat the CV as his own record. It contains visible typos that warn against treating CV-only facts as settled: "St. Louis, Montana" five times; a GPU-BLAST talk dated "September 1993", which must be later because GPU-BLAST appeared in 2011; IOS 2026 dated both "March 20-22" and "March 20-26, 2026". [practice, P; the typo readings are inferred]
- **ORCID** lists the OSTI report "PRIMO – The Oil & Gas Well Plugging Optimizer" (DOI 10.2172/3031242, 2026). Its Crossref author list (Strahl, Kakkad, Li, Tumbalam Gooty, Lee, Puranik, Zamarripa-Perez, Drouven, plus agencies) does **not** include him. I leave it out of his trajectory. [practice, P]
- **MGP undercounts** his students: 9 students and 55 descendants on MGP, against 36 graduated PhDs in the CV. Lineage below uses the CV. [observed, S; practice, P]

---

## 1. Dated timeline

| When | Event | Evidence | Tag |
|---|---|---|---|
| Summer 1985 | Internship at the Esso Chemical Complex, Thessaloniki | CV §II | [stated, P] |
| 1986 | Diploma in Chemical Engineering, Aristotle University of Thessaloniki | CV §I; ISyE profile | [stated, P] |
| Sep 1986 – May 1990 | Graduate fellow, Chemical Engineering, Carnegie Mellon (CMU), advisor Ignacio E. Grossmann. PhD 1990. Thesis title differs between CV and MGP (see Contradictions) | CV §I–II; MGP 22106 | [stated, P]; [observed, S] |
| 1987 | First talks: a control-strategy comparison at the IFAC World Congress, with C. Kiparissides (probably from his Thessaloniki diploma work [inferred]), and the long-range planning model at AIChE | CV D3 #1–2 | [practice, P] |
| 1989–1992 | Planning and scheduling with Grossmann: long-range planning model, *Comput. Chem. Eng.* 13(9):1049–1063, 1989 (DOI 10.1016/0098-1354(89)87046-2). "Convergence properties of generalized Benders decomposition", *CACE* 15(7):481–491, 1991 (DOI 10.1016/0098-1354(91)85027-R; content not read). Multiperiod MILP reformulation, *Oper. Res.* 40(1-supplement-1):S127–S144, 1992 (DOI 10.1287/opre.40.1.s127). Multiperiod investment model, *IECR* 30(6):1165–1171, 1991 (DOI 10.1021/ie00054a015), followed by an **erratum** in *IECR* 31(4):1236, 1992 (DOI 10.1021/ie00004a041; content not read) | Crossref | [practice, P] |
| Jun 1990 – Aug 1991 | Lecturer and postdoc, CMU Chemical Engineering and Engineering Design Research Center. Seminars at AMOCO (Mar 1990) and EXXON (May 1990), then at UIUC Mechanical & Industrial Engineering (Jan 1991), Minnesota (Feb 1991), IIT (Mar 1991) and UCLA (May 1991) | CV §II; CV D4 #1–6 | [practice, P] |
| Aug 1991 | **Assistant Professor of Mechanical and Industrial Engineering, UIUC**. He taught Introduction to OR, Integer Programming, Linear and Nonlinear Programming (1991–1997) | CV §II, §V.C | [stated, P] |
| 1991–1993 | **BARON 1.0**: "The first version of BARON was approximately 1,800 lines of code written in the GAMS modeling language." First applied to engineering design, just-in-time manufacturing, circuit layout and chemical process planning | TOF BARON release notes | [practice, P] |
| 1992–1993 | First internal grant: "An aid to molecular structure prediction" (UIUC Research Board, $20,005, 1992–1993). Talks: "Global optimization of molecular mechanics formulations" (ACS, Aug 1992), "Global minima of molecular mechanics formulations" (Keck Symposium, Nov 1992), "Avoiding local minima in molecular mechanics simulations" and "Branch-and-bound experiments in global optimization" (AIChE, Nov 1992), "Deterministic global optimization and molecular mechanics" (ACS, Aug 1993). **No journal paper on molecular mechanics follows in the CV** | CV §IV.E, D3 #10–15 | [practice, P] |
| 1994–1995 | **BARON 2.0**: "The FORTRAN 77 version, approximately 10,000 lines of code." "First made publicly available through anonymous FTP on 2 March 1995." First PhD graduate: Ming-Long Liu (IE, 1995). Hong Seo Ryoo's MS thesis "Range reduction as a means of performance improvement in global optimization" (1995) | TOF release notes; CV §V.B | [practice, P] |
| 1995 | NSF CAREER (OR/PS program, $310,000, 1995–2000), "Optimization tools for planning and scheduling in the process industry". Also NSF DMII ($79,990, 1995–1997, "global optimization methodology to support engineering design and manufacturing") and ACS-PRF ($50,000). Ryoo & Sahinidis, *CACE* 19(5):551–566 (DOI 10.1016/0098-1354(94)00097-2) | CV §IV.E; Crossref | [practice, P] |
| 1996 | Ryoo & Sahinidis, "A branch-and-reduce approach to global optimization", *J. Global Optim.* 8(2):107–138 (DOI 10.1007/BF00138689). Sahinidis, "BARON: A general purpose global optimization software package", *JOGO* 8(2):201–205 (DOI 10.1007/BF00138693). Its abstract ends: "BARON is available by anonymous ftp from aristotle. me. uiuc. edu." | Crossref; Springer abstract page | [practice, P]; [stated, P] |
| 1997 | Liu & Sahinidis, "Bridging the gap between heuristics and optimization: Capacity expansion case", *AIChE J.* 43(9):2289–2299 (DOI 10.1002/aic.690430914). Promoted to Associate Professor of MIE (Aug 1997). **Moved to Chemical Engineering (Dec 1997)** | Crossref; CV §II | [practice, P] |
| 1998 | Shectman & Sahinidis, finite algorithm for separable concave programs, *JOGO* 12(1):1–36 (DOI 10.1023/A:1008241411395). NSF/Lucent Industrial Ecology Fellowship for refrigerant design | Crossref; CV §III, §IV.E | [practice, P] |
| 1999–2000 | Visiting Associate Professor, NYU Stern (Operations Management), Aug 1999 – May 2000. MS thesis (Voudouris, 1999): "A branch and bound approach to globally optimal training of feedforward neural networks" | CV §II, §V.B | [practice, P] |
| 2000–2001 | Shabbir Ahmed PhD (2000; INFORMS Dantzig Dissertation Award). Mohit Tawarmalani PhD (2001). Tawarmalani & Sahinidis, SDP relaxations of fractional programs, *JOGO* 20(2):133–154, 2001 (DOI 10.1023/A:1011233805045). NSF grants on stochastic integer programming (2001–2005), on globally optimal neural computing (with T. Trafalis, 2001–2004) and on secondary refrigerants (with EPA, 2001–2005) | CV; Crossref | [practice, P] |
| 2001 | **The Optimization Firm (TOF)** founded "to commercialize BARON". The firm "licensed the BARON software from the University of Illinois". A GAMS/BARON poster (PDF dated 12 Oct 2001) states: "BARON is jointly being developed by Nick Sahinidis (University of Illinois) and Mohit Tawarmalani (Purdue University)" | TOF About us; CV §IV.F; GAMS poster | [practice, P] |
| 2002 | Book with Tawarmalani, *Convexification and Global Optimization in Continuous and Mixed-Integer Nonlinear Programming* (Kluwer, NOIA vol. 65; DOI 10.1007/978-1-4757-3532-1). "Convex extensions and envelopes of lower semi-continuous functions", *Math. Program.* 93(2):247–263 (DOI 10.1007/s10107-002-0308-z). Full Professor (Aug 2002). **CAST plenary "Challenges in informatics: Optimization in computational biology, chemistry, and medicine"** (Nov 2002). He joined ISCB and the Society for Mathematical Biology (2002) | Crossref; CV §II, D1 #1, §VI.A2 | [practice, P] |
| 2003 | Vaia & Sahinidis, integer programming for the crystallographic phase problem, *Acta Cryst. A* 59(5):452–458 (DOI 10.1107/S0108767303012972). Refrigerant design, *AIChE J.* 49(7) (DOI 10.1002/aic.690490714). Ahmed & Sahinidis, *Oper. Res.* 51(3):461–471 (DOI 10.1287/opre.51.3.461.14960) | Crossref | [practice, P] |
| 2004 | Tawarmalani & Sahinidis, "Global optimization of mixed-integer nonlinear programs: A theoretical and computational study", *Math. Program.* 99(3):563–591 (DOI 10.1007/s10107-003-0467-6). "Optimization under uncertainty: state-of-the-art and opportunities", *CACE* 28(6-7):971–983 (DOI 10.1016/j.compchemeng.2003.09.017). Finite branch-and-bound for two-stage SIP, *Math. Program.* 100(2) (DOI 10.1007/s10107-003-0475-6). **INFORMS Computing Society Prize** (with Tawarmalani). Plenary at SPX (Oct 2004). **NIH NIGMS grant, $2,083,068, 2004–2010, "Novel algorithms for crystallographic computing"** (subcontract to Hauptman-Woodward) | Crossref; CV; INFORMS ICS prize page | [practice, P]; [observed, S] |
| 2005 | "A polyhedral branch-and-cut approach to global optimization", *Math. Program.* 103(2):225–249 (DOI 10.1007/s10107-005-0581-8). Bioinformatics MS-program paper, *IEE Proc. Syst. Biol.* 152(4) (DOI 10.1049/ip-syb:20050033) | Crossref | [practice, P] |
| 2006 | **Beale–Orchard-Hays Prize** (MOS, with Tawarmalani) for the 2005 paper. Bayer Lecturer at CMU. **"Marie Curie Excellence Chair, European Commission, declined, 2006."** Xie & Sahinidis, *Bioinformatics* 22(2) (DOI 10.1093/bioinformatics/bti763). RECOMB 2006 paper (DOI 10.1007/11732990_43) | MOS citation (Wayback); CV §III; Crossref | [observed, S]; [stated, P] |
| Aug 2007 | **Moved to CMU Chemical Engineering**, with affiliations in Computational Biology. 1 Oct 2007: MIT Applied Mathematics Colloquium "Global optimization with branch-and-reduce". Aug 2007: ICCOPT semi-plenary "Optimization in the new Biology" and the first derivative-free optimization (DFO) talk (Rios, ICCOPT) | CV §II, D1 #4, D3 #88; MIT abstract | [practice, P] |
| 2008 | John E. Swearingen Professor (from Jan 2008). **DOE NETL Faculty Research Fellow (Jan 2008–2020)**. DOE NETL grants on CO2-sequestration risk and drilling fluids (2008–2010). Co-PI on the NSF Cyber-MINLP infrastructure grant (2008–2012, PI Grossmann) | CV §II, §IV.E | [practice, P] |
| 2009 | Guest editor, *OMS* special issue on global optimization (foreword, DOI 10.1080/10556780903135287). Luis Miguel Rios PhD ("Algorithms for derivative-free optimization"). BARON 9: multilinear relaxations, 64-bit | CV; Crossref; TOF release notes | [practice, P] |
| 2010 | Computing in Chemical Engineering Award (AIChE CAST). Award lecture: "Computing in Chemical Engineering: Three decades in the development of algorithms and software" (no slides or transcript found). NSF CBET grant **"Process optimization without an algebraic model"** ($364,093, 2010–2013). NSF CMMI grant "Novel relaxations for global optimization" (2010–2013). First ALAMO-line talk: Cozad, black-box optimization of power-plant simulations with carbon capture (AIChE, Nov 2010) | CV §III, D2 #6, §IV.E, D3 #116; CMU news 2010 | [practice, P]; [observed, S] |
| 2011–2012 | GPU-BLAST, *Bioinformatics* 27(2) (DOI 10.1093/bioinformatics/btq644). SAS-Pro, *PLoS ONE* 7(5):e37493, 2012 (DOI 10.1371/journal.pone.0037493): **the last bioinformatics journal paper in the CV**. Dow contracts (2011–2016) on molecular design and on risk optimization over discrete-event simulators. AIChE 2012 talk "Third generation branch-and-reduce algorithms and software" | Crossref; CV | [practice, P] |
| 2013 | Rios & Sahinidis DFO review, *JOGO* 56(3):1247–1293 (DOI 10.1007/s10898-012-9951-y; received 20 Dec 2011). Oct 2013: "Initial public distribution of ALAMO-Fortran, to members of the CCSI Industrial Advisory Board" | Crossref; TOF ALAMO release notes | [practice, P] |
| 2014 | Cozad, Sahinidis & Miller, "Learning surrogate models for simulation-based optimization", *AIChE J.* 60(6):2211–2227 (DOI 10.1002/aic.14418). INFORMS Fellow. Co-chair of the MINLP 2014 workshop. ISCB membership ends (2002–2014) | Crossref; CV | [practice, P] |
| 2015 | Carathéodory Prize (with Floudas and Grossmann). **Director of CAPD (Jul 2015 – Jun 2020)**. ISMP 2015 local organizing committee | CV | [stated, P] |
| 2016–2017 | HELORS National Award and Gold Medal (2016). R&D 100 with the CCSI toolset (2016). Four plenaries on ALAMO (2016–2017), three of them titled "The ALAMO approach to machine learning". AIChE Fellow (2017). Wilson & Sahinidis, *CACE* 106:785–795 (DOI 10.1016/j.compchemeng.2017.02.010; arXiv 1705.10918). **First arXiv postings (2017)**. Named editor-in-chief of *Optimization and Engineering* (CMU news, Jun 2017; the CV gives 2018–2023). Eli Lilly grant ($2,442,861, 2017–2021) | CV; Crossref; arXiv; CMU news | [practice, P]; [observed, S] |
| 2018 | Cozad & Sahinidis, global MINLP for symbolic regression, *Math. Program.* 170(1):97–119 (DOI 10.1007/s10107-018-1289-x). Khajavirad & Sahinidis, hybrid LP/NLP relaxations, *MPC* 10(3):383–421 (DOI 10.1007/s12532-018-0138-5). Kılınç & Sahinidis, integrality in BARON, *OMS* 33(3):540–562 (DOI 10.1080/10556788.2017.1350178). ISMP 2018 semi-plenary "The BARON software for MINLP". Dagstuhl MINLP seminar (Feb 2018) | Crossref; CV | [practice, P] |
| 2019 | Editorial "Mixed-integer nonlinear programming 2018", *Optim. Eng.* 20(2):301–306 (DOI 10.1007/s11081-019-09438-1). ARPA-E grant ($250,000, 2019) with A. Khajavirad on security-constrained optimal power flow. Oberwolfach MINLP workshop | Crossref; CV | [practice, P] |
| Jan – Aug 2020 | Seminars at Georgia Tech ISyE and ChBE (Jan 2020). **Joined Georgia Tech ISyE on 15 Aug 2020** as inaugural Gary C. Butler Family Chair, jointly with ChBE. Adjunct at CMU. Consultant for Aspen Technology (Oct 2020 – May 2024). Deep reinforcement learning for production scheduling, *CACE* 141:106982 (DOI 10.1016/j.compchemeng.2020.106982). OR-Gym preprint (arXiv 2008.06319) | CV D4 #77–78, §II, §IV.H; ISyE news 2020; Crossref; arXiv | [practice, P]; [observed, S] |
| 2021 | Nohra, Raghunathan & Sahinidis, spectral MIQP relaxations, *SIOPT* 31(1):142–171 (DOI 10.1137/19M1271762). Senior investigator in the NSF AI Institute AI4OPT (2021–2026). Keynote on deep RL for chemical processes (Cambridge, Jul 2021) | Crossref; CV | [practice, P] |
| Feb 2022 | **Elected to the US National Academy of Engineering**. Georgia Tech, quoting the NAE announcement: "his contributions to global optimization and the development of widely used software for optimization and machine learning." Nohra et al., *Math. Program.* 196 (DOI 10.1007/s10107-021-01680-9). Ploskas & Sahinidis, mixed-integer DFO review, *JOGO* 82(3) (DOI 10.1007/s10898-021-01085-0) | GT Research news (Wayback); Crossref | [observed, S]; [practice, P] |
| 2023 | AFOSR grant ($485,910, 2023–2026), "Convexification of extremely nonconvex compositions with norms". DOE PROMMIS grant (2023–2026). Branch-and-Model, *COAP* 85(2):337–367 (DOI 10.1007/s10589-023-00466-3). ISGO Best Theory Paper (with Yi Zhang). Co-organizer of the ICERM mixed-integer workshop (Feb–Mar 2023). Yijiang Li PhD (co-supervised with S. S. Dey) | CV; Crossref | [practice, P] |
| 2024 | Plenary at the 2024 IOS Conference on convexification with Euclidean norms (Mar 2024). Hagler Fellow, Texas A&M (class of 2024–25). **DARPA "Automated algorithm design" ($744,000, 16 Jul 2024 – 15 Jul 2026, with G. Lan and M. Singh)**. Li, Dey & Sahinidis, gas network design, *JOGO* 90(4):931–963 (DOI 10.1007/s10898-024-01424-x). Anatoliy Kuznetsov PhD | CV; HIAS page; Crossref | [practice, P]; [observed, S] |
| 2025 | **Editor-in-chief of *Mathematical Programming Computation* (CV: "2025-present")**. Associate editor, *INFORMS J. Optim.* Zhang & Sahinidis, "Solving continuous and discrete nonlinear programs with BARON", *COAP* 92(3):1123–1161 (online 5 Dec 2024; DOI 10.1007/s10589-024-00633-0). Model-and-Search, *COAP* 92(3):889–921 (online 11 May 2025; DOI 10.1007/s10589-025-00686-9). 10 Jul 2025: first four-platform BAM release | CV; MPC editorial board page; Crossref; TOF BAM release notes | [practice, P] |
| 2026 | Khachiyan Prize, INFORMS Optimization Society (**CV only**; not on the INFORMS pages fetched 2026-10-10). Co-organizer of the IOS 2026 conference (Atlanta, Mar 2026). BAM launch (2 Jun 2026). BARON, ALAMO and BAM 26.9.10 (10 Sep 2026). Sourabh Choudhary PhD (with Dey). Details in §7 | CV; TOF news | [stated, P]; [practice, P] |

---

## 2. Periods and their resource context

| Period | Position and home | Team and funding scale (from the CV) | Tools and compute | Typical output |
|---|---|---|---|---|
| 1986–1991 | CMU ChemE PhD and postdoc under Grossmann | — | GAMS models (three CACHE case-study chapters, 1991) | Planning and scheduling MILP/MINLP, decomposition, reformulation |
| 1991–1997 | Assistant Professor in an **industrial-engineering program** (UIUC MIE), teaching OR | Internal grants of $6k–$20k. NSF CAREER $310k (1995–2000). NSF DMII $80k. ACS-PRF $50k. TAPPI $40k. Mostly IE MS students (Vander Wiel, Ryoo, Shectman, Gutierrez, Ghildyal, Ahmed, Tawarmalani) | BARON 1.0 written in GAMS (~1,800 lines), then Fortran 77 (~10,000 lines). Distribution by anonymous FTP (1995) | Global-optimization algorithms, finiteness results, the software paper |
| 1997–2007 | Associate, then full Professor of **Chemical Engineering**, UIUC. Visiting at NYU Stern 1999–2000 | NSF CTS $153k, NSF/Lucent $100k, NSF/EPA $425k, NSF OR $233k, NSF ECS $158k. **NIH $2.08M (2004–2010)**. Gifts from Mobil, DuPont, Mitsubishi and ExxonMobil. Founded TOF (2001) | BARON 4–7: interfaces to CPLEX, SNOPT, OSL and MINOS; SDP module; built under Sun/OS, HP-UX and Windows 98; commercial links via GAMS (2001), then AIMMS and AMPL | Convexification theory, MINLP branch-and-cut, informatics (crystallography, proteins, metabolism), stochastic integer programming, two prizes |
| 2007–2020 | Swearingen Professor of ChemE at CMU. **DOE NETL faculty fellow**. **CAPD director 2015–2020** | Multi-year DOE NETL and LBNL streams. Several Dow contracts ($0.27–0.56M each). Eli Lilly $2.44M. ARPA-E $250k. NSF CBET and CMMI. 18 PhDs graduated 2010–2021 (21 through 2022). **38 MS students in 2015–2019 alone** | GPUs (2008–2011, 2017–2020). BARON 8–20: 64-bit (2009), THREADS (2015), CBC/OSI and IPOPT links. ALAMO in Fortran (2013) | Surrogate and black-box methods, ML from data, BARON relaxations, industrial case studies |
| 2020– | Butler Family Chair at **Georgia Tech ISyE** with ChBE. Adjunct at CMU | AFOSR $486k. **DARPA $744k**. DOE NETL (PROMMIS $567k; IDAES AIML). NSF AI4OPT (~$175k share). PhDs co-supervised with Dey, Nemhauser, Correa-Baena and W. Xie. **Only 2 MS students 2020–2025**. Postdoc Yongzheng Dai from 1 Nov 2025 | BARON 21–26: HiGHS default and deterministic work units (2026). BAM (2025–26) with a PyPI Python API. Teaches a GPU computing course (ISyE 6679) | Theory with colleagues (treewidth, branching, diving, network decomposition), convexification with norms, ML for solvers, automated algorithm design, self-driving labs |

MS-student counts by five-year window (CV §V.B2): 1990–94: 1 · 1995–99: 11 · 2000–04: 4 · 2005–09: 10 · 2010–14: 18 · **2015–19: 38** · 2020–24: 1 · 2025: 1 (two entries undated). [practice, P]

- [inferred] The CMU MS cohort was his **cheap-probe channel**. MS theses in 2013–2019 include "Effect of low-discrepancy sequence in ALAMO" (Sobol, and Hammersley/Halton), three on A-, D- and I-optimal designs in ALAMO, three on tuning solvers with DFO ("Tuning BARON using derivative-free optimization (DFO) algorithms", 2012; "Tuning mixed integer programming solvers using derivative-free optimization algorithms" and "Tuning nonlinear programming solvers using derivative-free optimization algorithms", 2017), several DFO application studies, and ML application studies. At Georgia Tech this channel almost vanished. Exploration now runs through PhD students co-supervised with ISyE colleagues.
- [inferred] Era dependence: the 1991–1995 practice of prototyping a solver inside a modeling language (GAMS), then rewriting it in Fortran and shipping it by FTP, belongs to a pre-web, pre-open-source-ecosystem period. Today's analogue would be a Python/Julia prototype followed by a compiled core, as the 2025 BAM PyPI release does.

---

## 3. Lineage

### 3.1 Upstream

- **Roger W. H. Sargent** (PhD Imperial College London, 1954; MGP 96603) → **Ignacio E. Grossmann** (PhD University of London, 1977; MGP 36078; 8 students and 80 descendants on MGP) → **Nikolaos V. Sahinidis** (PhD CMU, 1990; MGP 22106). [observed, S]
- Grossmann remained a collaborator across the whole career. Co-edited the *Optim. Eng.* special issues on mixed-integer programming (2002–2003). Shared the Carathéodory Prize (2015). Co-supervised Christian Hubbs (PhD 2021). Co-PI on the Eli Lilly grant (2017–2021) and the Dow supply-chain ML grant (2018–2020). Coauthor of "Educator Profile: Ignacio Grossmann of Carnegie Mellon University" in *Chem. Eng. Educ.* 53(3), 2019 (DOI 10.18260/2-1-370.660-114401). [practice, P]
- In his 2019 editorial he credits the MINLP field's origin to his advisor's line, without naming the relationship: "It is therefore not surprising that some of the first systematic approaches to (1) were developed by chemical engineers (Duran and Grossmann 1986)." (*Optim. Eng.* 20:302). [stated, P]

### 3.2 Downstream (CV §V.B: 36 graduated PhDs, 86 MS students, 9 postdocs, 7 visiting scholars)

The CV does not say which university granted each degree. The institution labels below are inferred from the degree field (Industrial Engineering exists only at UIUC), the dates and MGP where it lists the student. [inferred]

| Cohort (PhD year) | Students and thesis themes | Where they went (as listed in the CV, a mix of first and current posts) |
|---|---|---|
| 1995–2001 (UIUC, all Industrial Engineering) | Liu (process planning, 1995). Ryoo (multiplicative programs, 1999). Shectman (finite concave/QP algorithms, 1999). **Ahmed** (stochastic IP, 2000). **Tawarmalani** (MINLP theory, 2001) | **4 of 5 in academia**: National Chengchi U., Korea U., Georgia Tech, Purdue |
| 2002–2010 (UIUC ChemE/IE; the 2008–2010 graduates finished after his 2007 move) | Furman (heat-exchanger-network complexity). Vaia (FTIR, crystallography). Chang (systems biology). Xie (protein bioinformatics). Smith (crystallographic phasing). Rios (DFO). Bao (polyhedral relaxations). Elble (simplex and LP computation) | Industry: ExxonMobil, BP Amoco, Merck, American Airlines, Pavilion, Kimberly Clark, Sabre, Citadel |
| 2011–2019 (mostly CMU; MGP confirms CMU for Samudra, Amaran and Rajagopalan) | Khajavirad (convexification; ME, with Michalek). Shah (protein alignment). Samudra (molecular design). Zorn (intermediate structures). Yan Zhang (CCS risk). Cozad (ALAMO). Amaran (chemical-site operations). Puranik (bounds tightening). Austin (CAMD). Rajagopalan (maintenance planning). Wilson (integer programming for data-driven modeling). Tong Zhang (text mining) | Mostly industry: ExxonMobil, Dow, Rockwell, BASF, Air Liquide, Alibaba, SCM. Khajavirad went to IBM Research, then (per the CV) UT Austin after a second postdoc |
| 2020–2026 (CMU, then GT) | Nohra (relaxations). Sauk (GPU). Hubbs (deep RL, with Grossmann). Sun (product design). Engle (symbolic regression). Johnson (time series). Ma (data-driven optimization). Sarwar (sparse regression). Li (network decomposition, ISyE, with Dey). Kuznetsov (Euclidean-norm convexification). Choudhary (MINLP reformulations and heuristics, ISyE, with Dey, 2026) | MERL, ExxonMobil, Dow, Morgan Stanley, Eli Lilly, IDA, J&J, Argonne, Aspen Technology |
| In progress (Oct 2026) | Oh (with Correa-Baena, MSE). Bayramoglu (with Nemhauser). Fardis. Tao. Deng (with Weijun Xie) | — |

- **Academic descendants concentrate in the earliest cohort**. On MGP, Shabbir Ahmed alone has 45 of Sahinidis's 55 recorded descendants. Ahmed joined Georgia Tech ISyE in 2000, advised 26 PhD students, received the 2017 ICS Prize and the 2018 Farkas Prize, and died in 2019 (ISyE memoriam; group news "Shabbir Ahmed (1970-2019)"). [observed, S; practice, P]
- [inferred] Placement shifted from academia (1995–2001 IE cohort) to industry (from 2002). This tracks the department switch to ChemE and the industry-funded projects at CMU (Dow, Lilly, ExxonMobil gifts). It also explains why his methods spread through products (BARON, ALAMO in gPROMS, AMODEO at Dow) more than through academic descendants.
- **Postdocs who became academics**: Khajavirad (two postdoc stints in the group), N. Ploskas (University of Western Macedonia) and J. Na (Ewha Womans University). **Zhejiang University visiting-student pipeline**: Kai Zhou (2014–15), Yi Zhang (2017–18), Shaohan Chen (2018), Sen Xue (2023), Xiaoyu Luo (2024). Yi Zhang later appears as BARON's lead coauthor at TOF (2020, 2023, 2025). [practice, P]

### 3.3 Collaborator arcs (first and last joint item checked in this run)

| Collaborator | Arc | Anchor evidence |
|---|---|---|
| M. Tawarmalani | 1996 (MS student) → 2015 (multilinear intermediates, *MPC* 7, DOI 10.1007/s12532-014-0073-z). BARON co-developer per the 2001 poster | Crossref; GAMS poster |
| S. Ahmed | 1996 (INFORMS talk) → 2008 ("Selection, acquisition, and allocation of manufacturing technology in a multi-period environment", *EJOR* 189(3):807–821, DOI 10.1016/j.ejor.2006.11.046) | CV; Crossref |
| A. Khajavirad | 2009 (ISMP talk) → 2020 (running-intersection inequalities, *MPC* 12, DOI 10.1007/s12532-019-00169-z). ARPA-E 2019 | Crossref; CV |
| D. C. Miller (NETL/CCSI) | 2010 → 2018 (IDAES chapter, DOI 10.1016/B978-0-444-64241-7.50363-3) | Crossref |
| A. U. Raghunathan (MERL) | 2018 → 2025 (Strahl et al. I/II, DOIs 10.1007/s10898-025-01565-7, 10.1007/s10898-025-01567-5) | Crossref |
| S. S. Dey (GT) | 2022 → 2026 (gas networks; water networks; treewidth; diving) | Crossref; CV |
| G. L. Nemhauser (GT) | 2023 → 2026 (learning to branch; arXiv 2604.00094) | arXiv; CV |
| E. N. Pistikopoulos | 2000 (Ahmed, Sahinidis & Pistikopoulos, "An improved decomposition algorithm for optimization under uncertainty", *CACE* 23(11-12):1589–1604, DOI 10.1016/S0098-1354(99)00317-8) → 2026 (multiparametric planning, *Appl. Energy* 426, DOI 10.1016/j.apenergy.2026.128714): a 26-year gap | CV; Crossref |
| L. M. Rios | 2003 (portfolio talk) → 2025 (Model-and-Search) | CV; Crossref |

---

## 4. Turns and what triggered them

| # | Turn | When | Trigger evidence (dated) | Trigger type | Tag |
|---|---|---|---|---|---|
| A | Chemical engineer → optimization | 1986–1990 | The news writer's account: as a CMU graduate student he read every past issue of *Operations Research* and *Management Science* he could find and took business classes in mathematical programming. His own words: "I tried out optimization, and I loved it, so I stuck with it." (ISyE news, 15 Jul 2021) | exposure, advisor | [observed, S]; [stated-quoted, S] |
| B | Local MINLP and decomposition for planning → **deterministic global optimization** | 1991–1995 | (1) **Move** to an IE program where "I taught basic operations research classes" (same article). (2) First grant: "An aid to molecular structure prediction" (1992–93). (3) Molecular-mechanics global-minimum talks (1992–93). (4) BARON 1.0 prototyped in GAMS (1991–93) and applied to engineering design and planning. **No stated reason for choosing *global* optimization was found** | move + new problem class (nonconvex molecular and design models) | [practice, P]; the causal link is [inferred] |
| C | Prototype → general-purpose public software | 1994–1997 | BARON 2.0 in Fortran (1994–95). FTP release (2 Mar 1995). MS theses on range reduction (Ryoo 1995) and on "Design and development of a global optimization system" (Ghildyal 1997). NSF CAREER, NSF DMII and PRF grants (1995–97) | students + funding | [practice, P] |
| D | Range reduction → **convexification theory** and polyhedral relaxations | 1997–2005 | Tawarmalani (MS 1997, PhD 2001). BARON 4.0 (1997–98): "entirely linear-programming-based" factorable approach. BARON 5.0 (1999–2000): SDP relaxations. Book (2002). Prizes (2004, 2006) | student-driven theory | [practice, P] |
| E | Department switch → **chemistry and biology informatics** | 1997/2000 → c. 2012 | Move from MIE to ChemE (Dec 1997). Teaching Metabolic Engineering (2002–08) and Algorithms in Bioinformatics (2003). NSF/Lucent (1998), NSF/EPA (2001–05) and **NIH (2004–10)** funding. Stated rationale on his site: "With the recent accumulation of vast amounts of chemical, biological, and clinical data, many scientific fields are becoming increasingly data-driven as opposed to model-driven." and "Even though these problems originate from very disparate fields, they have very similar mathematical structures." (informatics page, undated) | move + funding + data-rich field | [stated, P]; [practice, P] |
| F | Research code → **company** | 2001– | TOF founded 2001 and BARON licensed from UIUC. GAMS/BARON (Oct 2001), then AIMMS and AMPL links (BARON 7.x, 2004–2007). BARON 6.0 notes: "Following extensive testing of BARON 5.0 by external groups, BARON 6.0 incorporated those fixes". Stated aim (CV §IV.F): "This multi-pronged approach to technology transfer aims for maximum impact in the academic and commercial worlds." | maturity + external users | [practice, P]; [stated, P] |
| G | Algebraic models → **black-box, DFO and surrogate models** | 2007–2015 | **Move** to CMU (Aug 2007) and **DOE NETL fellowship** (Jan 2008): CO2 storage, drilling fluids, carbon capture (CCSI). NSF CBET 2010–13 "Process optimization without an algebraic model". DFO entry through Rios (2007). Stated in 2018: "What we started looking at back seven years ago was the modeling and optimization of very complex processes for which we don't have analytical models." (CMU news, 31 Jul 2018). Stated on the ALAMO motivation page: "However, when the design of a process involves discrete variables and complex nonlinear objectives and constraints, the resulting problem topology is often too complex for DFO methods to solve reliably." | move + funding + new problem class (simulators) | [stated-quoted, S]; [stated, P]; [practice, P] |
| H | Surrogates → **machine learning with optimization** (sparse regression, symbolic regression, RL, text mining) | 2014–2022 | ALAMO plenaries (2016–17). Industry projects: Dow "Next-generation data analytics" (2017–18), Dow "Advanced machine learning for supply chain operations" (2018–20), Lilly (2017–21). CAPD directorship (2015–20). He organized the "Big Data Plenary I/II" sessions (AIChE Spring 2015). Stated: "If the problem is too complex or too modern for first principles, then that's where we see the potential usefulness of machine learning." (CMU news 2018). Joint paper: ALAMO was "motivated by the need to obtain simple models from experimental and simulation data" (Wilson & Sahinidis, arXiv 1705.10918, p. 2) | industry funding + field wave (big data, deep learning) | [stated-quoted, S]; [stated-joint, P]; [practice, P] |
| I | CMU ChemE → **Georgia Tech ISyE**: core MIP/MINLP theory with colleagues, ML for solvers, algorithm design, self-driving labs | 2020– | Quoted: "ISyE has the world’s best optimization group – and a top machine learning group, too. I am excited that I am working with [Institute Emeritus Professor] George Nemhauser and [A. Russell Chandler III Professor] Santanu Dey on some problems – linear, mixed, and nonlinear – that our field has struggled for decades to solve," (ISyE news 2021). Then AFOSR (2023), DARPA (2024) and PhDs co-supervised with Dey, Nemhauser and Correa-Baena | move + colleagues + defense funding | [stated-quoted, S]; [practice, P] |

### 4.1 Recurring lines that went dormant and came back (re-entries)

| Line | First phase | Dormant | Return | Tag |
|---|---|---|---|---|
| Molecular global minima | 1992–93 talks and grant; no journal paper | ~1994–2020 (Hartree–Fock RLT talks 2009–10, no paper) | Kuznetsov 2021–26: Lennard-Jones clusters, *JOGO* 2025 (DOI 10.1007/s10898-025-01476-7); Thomson and Tammes problems, *DAM* 391, 2026 (DOI 10.1016/j.dam.2026.05.015). The 2025 abstract: the question "has remained elusive for all but the smallest clusters", and the work proves optimality "for the putatively optimal 5- and 6-atom Lennard–Jones clusters" | [practice, P]; [stated-joint, P] |
| Neural networks via global optimization | Voudouris MS 1999. NSF ECS 2001–04. Shi MS 2008. **No journal paper** | 2005–2015 | ALAMO as ML (2016–). Deep RL (2019–21). Graph-convolutional probing control, *Optim. Lett.* 2025 (DOI 10.1007/s11590-025-02208-2) | [practice, P] |
| LP engine internals | Elble: scaling, *COAP* 52, 2012 (DOI 10.1007/s10589-011-9420-4); "A review of LU factorisation in the simplex algorithm" and "A review of the LU update in the simplex algorithm", *IJMOR* 4(4), 2012 (DOIs 10.1504/IJMOR.2012.048900, 10.1504/IJMOR.2012.048901). Course "Computational Aspects of the Simplex Method" (2004, 2009–12) | 2013–2015 | Ploskas: simplex initialization, *MPC* 13, 2021 (DOI 10.1007/s12532-020-00188-1). Fourier–Motzkin LP presolve, *MPC* 18(2), 2026 (DOI 10.1007/s12532-026-00316-3), shipped in BARON 2026.9.10 ("Fourier-Motzkin elimination extended to linear columns that appear in nonlinear rows") | [practice, P] |
| GPU computing | Elble and Vouzis 2008–11 (DOI 10.1016/j.parco.2009.12.003; GPU-BLAST) | 2012–2016 | Sauk 2017–21. GT course ISyE 6679 (2021–24). Tao's CPU/GPU randomized rounding for symbolic regression (talks Oct 2025 and Mar 2026) | [practice, P] |
| Optimization under uncertainty | Liu & Sahinidis, *IECR* 35, 1996 (DOI 10.1021/ie9504516). Ahmed (1998–2004). The 2004 review | partly 2005–2013 | Turnaround planning under uncertainty, *CACE* 84, 2016 (DOI 10.1016/j.compchemeng.2015.09.007). Multiparametric planning with Pistikopoulos (2026) | [practice, P] |
| Own DFO algorithms | Model-and-Search talk (CMS, Vienna, Jul 2010). Rios PhD 2009 | — | Zheng MS 2014 → *COAP* 2025. Branch-and-Model: Bhosekar MS 2015 → *COAP* 2023 → **BAM product 2025–26** | [practice, P] |

### 4.2 What the turns share [inferred]

1. **The engine stays, the problem source moves.** Every turn changes where hard instances come from (planning → molecules → biology → simulators → data → networks and experiments). None abandons the core: BARON is the client or backend of each new line. The ALAMO motivation page gives the purpose as "To facilitate use of standard algebraic optimization methods for the solution of simulated or experimental systems". BAM calls ALAMO and Model-and-Search internally (BAM 2025.7.10 notes).
2. **Turns follow institutional moves and funding, with a 1–3 year lag.** IE program (1991) → OR-style global optimization. ChemE (1997) → molecules and biology. CMU and NETL (2007–08) → simulators and energy. ISyE (2020) → MIP theory and ML-for-solvers with ISyE colleagues. No document shows him announcing a turn before a move.
3. **Long incubation before publication or product**: 10–15 years for Model-and-Search (2010 → 2025) and Branch-and-Model (2015 → 2023 → 2026), and ~30 years for molecular clusters (1992 → 2025).
4. **Exits are silent.** No stated reason was found for leaving bioinformatics (c. 2012), deep RL (after 2021) or the "science of heuristics" (after 2004). The record shows a line ending when its student graduates or its grant ends (NIH 2010).

### 4.3 How his self-description changed [stated, P unless marked]

- **1996** (BARON abstract): "a computational system for facilitating the solution of nonconvex optimization problems to global optimality."
- **Undated group-site bio** (live 2026-10-10; also on the ISyE profile): "His current research activities are at the interface between computer science and operations research, with applications in various engineering and scientific areas, including: theory, algorithms, and software for global optimization of mixed-integer nonlinear programs; informatics problems in chemistry and biology; process and energy systems engineering."
- **2018** [stated-quoted, S]: "We don't just use algorithms that others develop," … "In our group, we also develop the algorithms ourselves and then we apply them to many application domains, both within and outside of process systems engineering."
- **2021** [stated-quoted, S]: "The math underneath is the same. Application agnostic algorithms can be applied by many people in different domains, and that was what particularly fascinated me."
- **CV, Oct 2026**: "Professor Sahinidis conducts research at the interface of optimization, machine learning, and computational science. He has made seminal contributions to mixed-integer nonlinear optimization, sparse model discovery, and data-driven optimization of complex systems."
- [inferred] The framing moved from "computer science and operations research" plus informatics to "optimization, machine learning, and computational science" plus **sparse model discovery** and **data-driven optimization**. ALAMO and BAM are now named as first-rank contributions next to MINLP. His self-selected "Representative Publications" on the ISyE profile (live 2026-10-10) give the newest lines equal weight with the classics. The list contains the SIAM Review paper (accepted), the 2025 perovskite paper, the 2025 BARON paper, Branch-and-Model (2023), symbolic regression (2018), COSMO-based CAMD (2018), the DFO review (2013), GPU-BLAST (2011), the 2004 MINLP study and the 2004 uncertainty review.

**Plenary and keynote topics as a public-flagship time series** (CV D1) [practice, P]: 2002, 2005, 2007, 2008: informatics and "the new Biology". 2004: stochastic integer programming. 2008, 2011: branch-and-reduce and multi-term relaxations. 2016–2017: ALAMO (four plenaries). 2018: BARON for MINLP (ISMP semi-plenary). 2021: deep RL for chemical processes. 2022: data-driven optimization. 2023: global black-box optimization. 2024: convexification with the Euclidean norm.

---

## 5. Entry and exit relative to the field

| Topic | Entered | Left | Field timing (checked in this run) | Reading [inferred] |
|---|---|---|---|---|
| Deterministic global optimization / BARON | 1991–92 (BARON 1.0; molecular-mechanics talks) | ongoing | Horst & Tuy's *Global Optimization* is dated 1990 (DOI 10.1007/978-3-662-02598-7). *JOGO* volume 1 is dated 1991 (e.g., DOI 10.1007/BF00119990). The αBB journal paper is 1998 (DOI 10.1016/S0098-1354(98)00027-1) | Entered **as the field was being institutionalized**. His public code (1995) predates most general-purpose MINLP solvers |
| General-purpose MINLP solvers | 1995 public FTP; commercial in 2001 | ongoing | His own 2019 editorial: "Interestingly, over 20 general-purpose MINLP solvers are reported in this special issue. This is a rather remarkable development in an area for which only a handful of solvers existed a decade ago." (*Optim. Eng.* 20:304) | **Early**, by about a decade |
| Stochastic integer programming | 1996 (Ahmed) | ~2004–2008 | not checked | Concurrent. Ahmed carried the line on at Georgia Tech |
| "Science of heuristics" (complexity and approximation in process synthesis) | 1996–97 | after 2004 (last paper: Furman & Sahinidis, *IECR* 43, DOI 10.1021/ie049978l) | not checked | Left early. The stated "long term goal" was not pursued (§6) |
| Computer-aided molecular design | 1999 talks; 2003 paper | ~2022 (retrosynthesis review) | His own site: "In the 1980s, it was proposed to search computationally for CFC replacements by using group contribution techniques" | Entered **after** the field formed, with global optimization as his lever |
| Crystallography and bioinformatics | 2000–02 | ~2012 (SAS-Pro). ISCB 2002–2014. American Crystallographic Association to 2025 | not checked | Entered on NIH money and left as it ended |
| DFO and black-box | 2007 (ICCOPT talk) | ongoing | Conn–Scheinberg–Vicente textbook 2009 (DOI 10.1137/1.9780898718768). His review calls DFO "an area of long history and current rapid growth" (*JOGO* 56:1248) | Entered **after the convergence-theory consensus**, as a **benchmarker** (22 solvers on 502 problems), then as an algorithm and product builder |
| Best-subset / MIP-based sparse regression (ALAMO) | 2010–2014 | ongoing (2026 symbolic-regression reports) | The ALAMO abstract (2014) already uses "a best subset technique that leverages an integer programming formulation" and compares with the lasso. Bertsimas–King–Mazumder appeared in 2016 (DOI 10.1214/15-AOS1388). The 2020 *Statistical Science* exchange: Hastie et al. (DOI 10.1214/19-STS733), Bertsimas et al. (DOI 10.1214/19-STS701), Sarwar, Sauk & Sahinidis discussion (DOI 10.1214/20-STS806) | **Early** from the engineering side. Joined the statistics debate in 2020 |
| Deep RL for scheduling | 2018–19 talks | 2021 (Hubbs graduates). OR-Gym stayed a preprint | not checked | Concurrent with the deep-RL wave. **Short visit** |
| ML for MIP branching | 2023 talk | ongoing (arXiv 2604.00094, 2026) | Khalil, Le Bodic, Song, **Nemhauser**, Dilkina, AAAI 2016 (DOI 10.1609/aaai.v30i1.10080) | **Late entry**, through his GT colleague's established line |
| Self-driving labs / algorithm-guided experimentation | 2024 talks | ongoing | not checked | Unknown relative timing. Enters with BAM as the optimizer |

---

## 6. Failures, abandoned directions, delays and unfinished items

**Corrections and bugs (record of errors)**

- **1992 erratum** to the 1991 *IECR* multiperiod investment paper (DOI 10.1021/ie00004a041). Content not read. [practice, P]
- BARON 7.x (2004–2007) notes: "Multiple fixes in secant-method monomial reduction and relaxation construction (these were major bugs, identified through customer test cases)." [practice, P]
- BARON 18.x (2018) notes: "Fixed a serious bug in identification of integers in the type-of-variable routine that had been introduced in 2013." A five-year latent bug. [practice, P]
- BARON 2025.11.17: "Fix in the range-reduction routine that addressed failures reported by the SECQUOIA testing framework." BARON 2025.12.10: "Serious bug fix in the use of marginals-based tests during probing of the objective: these are now applied only to safe LPs." BARON 2026.5.28: "Serious fix in initialization that led to BARON ignoring variable bounds, although rarely affecting problems." [practice, P] The SECQUOIA framework itself was not identified (Gaps).
- ALAMO 2014.8: "Fixed serious issues in the calculation of binomial coefficients that had led to complete enumeration timeouts for problems with more than 17 basis functions." [practice, P]
- [inferred] He publishes his own serious bugs in public release notes. This is a practice of error disclosure that the papers do not show.

**Publication failures, delays and things that never appeared**

- "Matrix binormalization on a GPU": per the CV, "accepted in 2009 although the guest editor never forward the proceedings issue to the publisher." An external failure that he records in his CV. [stated, P]
- **Model-and-Search**: first talk July 2010, MS thesis 2014, received by *COAP* 10 Feb 2024, accepted 9 Apr 2025. The paper says "Code availability Interested readers should contact N. V. Sahinidis." (*COAP* 92:919). **Branch-and-Model**: MS thesis 2015 → *COAP* 2023 → product 2025–26. [practice, P]
- **OR-Gym** (arXiv 2008.06319, 2020): no journal version found in Crossref. The CV lists only an AIChE 2020 talk. [practice, P; "never published" is inferred from absence]
- Molecular-mechanics global optimization (1992–93) and globally optimal neural-network training (1999–2008, including an NSF grant): **no journal papers in the CV** (§4.1). [practice, P]

**Stated plans without a later record**

- Process synthesis page (undated): "The long term goal of this work is to build an optimization-based science of heuristics that will lead to the design of new, provably optimal heuristics for process synthesis and operations." The last related paper is 2004. [stated, P; practice, P]
- Informatics page (undated) on breast-cancer diagnosis from FNA data: "We plan to: (a) apply this methodology to a variety of cancer data sets, (b) extend our methodology to diagnosis of other types of medical conditions, and (c) develop a similar methodology for prognosis of the long-term disease behavior." The CV shows only talks (AIChE 2003, INFORMS 2004) and no journal paper. "SBH: software for finding all near-optimal solutions of the combinatorial problem in DNA sequencing by hybridization—forthcoming" is still listed as forthcoming. [stated, P; practice, P]

**Choices declined or not taken**

- "Marie Curie Excellence Chair, European Commission, declined, 2006." He moved to CMU in 2007. No reason found. [stated, P]
- Rejected papers, negative referee exchanges and retracted claims: **none found publicly** (Gaps).

---

## 7. The last 12 months (10 Oct 2025 → 10 Oct 2026)

| Date | Item | Evidence | Tag |
|---|---|---|---|
| Oct 2025 (month only) | INFORMS Annual Meeting, Atlanta: seven group talks. Water networks with Dey; MINLP regularized symbolic regression; sparse learning for branching with Nemhauser; "Recent progress in the global optimization of NLPs and MINLPs with BARON" (with Y. Zhang); DFO benchmarking (Oh); "Automated discovery of optimization algorithms" (Mitrai); CPU/GPU randomized rounding (Tao) | CV D2 #190–196 | [practice, P] |
| 1 Nov 2025 | Postdoc Yongzheng Dai starts | CV §V.B5 | [practice, P] |
| 10 Nov 2025 (online) | Oh, Kim, Perini, Correa-Baena & Sahinidis, "Algorithm-Guided Experimentation for Optimization of High-Performance Perovskite Solar Cells", *ACS Energy Lett.* 10(12):6037–6046 (DOI 10.1021/acsenergylett.5c02477) | Crossref | [practice, P] |
| Nov–Dec 2025 | AIChE Annual Meeting (Boston; four talks), MRS Fall (Boston), Pacifichem (Honolulu; self-driving labs), seminar at Johns Hopkins ChBE | CV D3 #255–259, D2 #197, D4 #87 | [practice, P] |
| 17 Nov 2025 → 10 Sep 2026 | BARON releases: cut selection by efficacy, orthogonality and parallelism (2025.11.17); first hierarchical RLT cuts and repeated-SOC relaxation (2026.2.10); first SOCP relaxation for convex MINLPs (2026.4.12); 2026.9.10 adds "deterministic termination based on work units, a link to HiGHS as the default subsolver when CPLEX is unavailable" and convex-MIQP speedups. 2 Dec 2025 vendor news: "BARON maintains its top win rate on the Mittelmann benchmarks" (not independently checked) | TOF BARON release notes; TOF news | [practice, P]; vendor claim unverified |
| 8 and 11 Dec 2025 (online) | Strahl, Raghunathan, Sahinidis & Gounaris, "Constructing Tight Quadratic Relaxations for Global Optimization: I. Outer-Approximating Twice-Differentiable Convex Functions" and "Constructing tight quadratic relaxations for global optimization: II. underestimating difference-of-convex (D.C.) functions" (Crossref titles), *JOGO* 93(4):923–952 and 953–987 (DOIs 10.1007/s10898-025-01565-7, 10.1007/s10898-025-01567-5; arXiv 2408.13053, 2408.13058) | Crossref; arXiv | [practice, P] |
| Mar 2026 | **IOS 2026 Conference, Atlanta**: he is co-organizer and on the local organizing committee. Talks include "Automated design of algorithms" (with Mitrai). ACS Spring 2026 (three talks). Two OSTI reports by Fardis, Tumbalam Gooty and Sahinidis, dated 22 and 24 Mar 2026 (DOIs 10.2172/3028332, 10.2172/3027686), whose titles match the IOS 2026 and ACS Spring 2026 symbolic-regression talks | CV; Crossref | [practice, P] |
| 31 Mar 2026 | Bayramoğlu, Nemhauser & Sahinidis, "Speeding Up Mixed-Integer Programming Solvers with Sparse Learning for Branching", arXiv 2604.00094 (CV: submitted to *INFORMS J. Comput.*) | arXiv API; CV | [practice, P] |
| 10 Apr 2026 (online) | Zhang, Ploskas & Sahinidis, "A novel linear optimization presolve technique based on Fourier-Motzkin elimination", *MPC* 18(2):345–378 (DOI 10.1007/s12532-026-00316-3) | Crossref | [practice, P] |
| 2 Jun 2026 | **BAM launched**: "We launched BAM, a deterministic global optimizer for black-box simulations, lab experiments, and data-driven models." Product page claim: "At a fixed evaluation budget, BAM finds the best solution for over 80% of 750+ test problems." (vendor claim, not checked) | TOF news; BAM page | [practice, P]; claim unverified |
| Jun–Jul 2026 | Talks: "Data-driven optimization: Efficient adaptive learning for self-driving laboratories" (DFOS26, Montreal; FOPAM 2026, Decatur GA). Euclidean-distance global optimization (Kuznetsov, SIAM OP26, Edinburgh). PSE+ webinar (Jun 2026) | CV D2 #202–204, D4 #88 | [practice, P] |
| 2026 | Choudhary, Dey & Sahinidis, *EURO J. Comput. Optim.* 14:100145 (DOI 10.1016/j.ejco.2026.100145). Shah, Kakodkar, Kenefake, Sahinidis & Pistikopoulos, *Appl. Energy* 426:128714 (DOI 10.1016/j.apenergy.2026.128714; SSRN DOI 10.2139/ssrn.6722440). Kuznetsov & Sahinidis, Thomson and Tammes, *DAM* 391:464–478 (Oct 2026 issue; DOI 10.1016/j.dam.2026.05.015). Sourabh Choudhary PhD (ISyE, with Dey) | Crossref; CV | [practice, P] |
| 10 Sep 2026 | BARON, ALAMO and BAM 26.9.10. ALAMO "adds callable-library integration … improved BARON integration, and completely rewritten documentation". BAM "adds noise-aware optimization, new variable types, campaign workflows" | TOF news | [practice, P] |
| 7 Oct 2026 | CV lists **Khachiyan Prize, INFORMS Optimization Society, 2026**. The INFORMS Khachiyan pages and the "2026 INFORMS Optimization Society Prizes" call fetched on 2026-10-10 show only the committee (Cornuéjols, Hochbaum (chair), Morton) and no winner. **Not externally confirmed** | CV §III; INFORMS pages | [stated, P] |
| Oct 2026 (month only) | Seminar at UW–Madison ChBE (CV). Google Scholar also lists two "AIChE Annual Meeting (2026)" abstracts, on a new MINLP formulation for symbolic regression and on DFO benchmarking for self-driving labs (from a WebFetch summary; not checked further) | CV D4 #89; Scholar (WebFetch) | [practice, P]; [observed, S] |

**Standing roles during the window**: editor-in-chief of *Mathematical Programming Computation* (Springer board page, 2026-10-10; former EICs listed include Bienstock 2014–2018); associate editor of *INFORMS J. Optim.* (2025–); chair of the 2027 Beale–Orchard-Hays Prize committee (CV); CEO of TOF (TOF news, Feb 2025: "CEO Dr. Nick Sahinidis"). Active grants: AFOSR (2023–26), DARPA (to 15 Jul 2026), DOE PROMMIS and IDAES AIML (to 2026), NSF AI4OPT (2021–26). No institutional move. [practice, P]

**Submitted or accepted but not traceable**: Kuznetsov & Sahinidis, "Nonconvex optimization problems involving the Euclidean norm: Challenges, progress, and opportunities", *SIAM Review* ("accepted, 2025" per the CV and ISyE profile). Not found in Crossref or arXiv on 2026-10-10. Choudhary, Dey & Sahinidis, "New proofs of exact LP reformulations for binary polynomial optimization with bounded treewidth" (CV: submitted to *Discrete Optimization*, 2026): no public trace. [stated, P]

[inferred] Direction of travel in the window: (1) **productization of the DFO line** (BAM, with self-driving-lab experiments as the flagship application); (2) **solver engineering for determinism and robustness** (work units, ULP-aware comparisons, pinned seeds), which fits his new role as EIC of a computation journal; (3) **core MIP/MINLP theory with GT colleagues** (treewidth, diving, branching); (4) **algorithm discovery** (DARPA). His 2019 forecast named "convexification, decomposition, and parallel implementations … uncertainty and machine learning" (*Optim. Eng.* 20:304). Each item has since appeared in his own output: norm and quadratic convexification; network decomposition with Dey; CPU/GPU symbolic regression; multiparametric planning; learning to branch.

---

## 8. Candidate trajectory heuristics for the skill (all [inferred] from §§1–7)

1. **Change the problem source, keep the engine.** On moving to a new home, adopt its application stream (and funding) and pull its hardest instances into your own solver. Do not restart the method. Era caveat: this assumes you own a mature solver. Early-career analogue: own a reusable code base, however small (BARON 1.0 was 1,800 lines of GAMS).
2. **Enter an unfamiliar method area with a benchmark, not a new method.** DFO (22 solvers, 502 problems), mixed-integer DFO (13 implementations), SDP relaxations for QCQP (2011 review), simulation optimization (2014/2016 reviews), CAMD (2016 review). In the DFO study, developers tuned their codes over several rounds and were then tested on held-out problems "to confirm that the process had not led to overtraining of the software on our test problem collection" (*JOGO* 56:1249). [stated-joint, P for the procedure]
3. **Expect a decade between a promising algorithm and a product.** Run it through MS and PhD theses, publish when it is mature, ship it last: MAS 2010 → 2025, BAM 2015 → 2026. Resource caveat: this needs a company or long-lived code base to land in.
4. **Revisit an old hard problem when the relaxation toolbox has matured**: molecular global minima, 1992 → 2025.
5. **Use cheap student projects to probe options.** At CMU, 38 MS theses in five years tested ALAMO design choices, solver tuning and application domains. Resource caveat: this needs a large MS program. At GT he probes through co-supervised PhDs instead.
6. **Keep a public, dated record of solver progress and errors**: yearly INFORMS "BARON project" status talks (2020–2025) and release notes that name serious bugs.
7. **Exits need no announcement**: let a line end when its student graduates or its grant ends. Downside (not a recommendation): stated long-term goals on the website go stale (§6).

---

## Contradictions (kept, not reconciled)

1. **PhD thesis title**: the CV gives "Mixed-Integer Nonlinear Programming Approaches to Planning and Scheduling Problems in the Chemical Process Industries" (301 pages, 1990). MGP gives "Mixed-Integer Nonlinear Programming Techniques for Planning and Scheduling in the Chemical Process Industries".
2. **Page ranges**: Ryoo & Sahinidis 1996, *JOGO* 8: CV and TOF page "107-139" vs Crossref "107-138". Tawarmalani & Sahinidis 2001, *JOGO* 20: CV "137-158" vs Crossref "133-154".
3. **Titles, CV vs Crossref**: "A Perspective on Systematic Design of Materials and Molecules" vs "Process Systems Engineering Perspective on the Design of Materials and Molecules" (DOI 10.1021/acs.iecr.0c05399). "Tight quadratic relaxations for global optimization: I. …" and "…: II. …" (CV) vs "Constructing Tight Quadratic Relaxations for Global Optimization: I. …" (Crossref). "A novel linear programming presolve technique…" vs "A novel linear optimization presolve technique…". "Scaling linear programs prior to application of the simplex method" vs "Scaling linear optimization problems prior to application of the simplex method" (DOI 10.1007/s10589-011-9420-4). "State-of-the-art in mixed-integer nonlinear programming" vs "Chapter 21: State of the Art in Mixed-Integer Nonlinear Optimization" (DOI 10.1137/1.9781611974683.ch21). "…in a multi-product environment" vs "…in a multi-period environment" (DOI 10.1016/j.ejor.2006.11.046). "An improved decomposition algorithm for process planning under uncertainty" vs "An improved decomposition algorithm for optimization under uncertainty" (DOI 10.1016/S0098-1354(99)00317-8).
4. ***Optimization and Engineering* EIC dates**: CMU news (June 2017) says he "has been named editor-in-chief"; the CV gives "2018-2023".
5. **BAM's first release**: the release notes describe 2025.7.10 as "The first BAM release built and distributed for four target platforms". TOF news announces "New Solver: BAM … We launched BAM" on 2 June 2026.
6. **Group page vs CV**: the group page's "Current Group Members" lists Kuznetsov, Li, Ma and Sarwar as PhD students. The CV (Oct 2026) lists them as graduated in 2022–2024. The page is stale.
7. **Stated plans vs record**: the "science of heuristics" goal, the breast-cancer diagnosis plans and the "forthcoming" SBH software on his own site have no later publication or software release in the CV (§6).
8. **Students 9 (MGP) vs 36 (CV)**.
9. **Khachiyan Prize 2026**: present in his CV dated 7 Oct 2026, absent from the INFORMS prize pages fetched 2026-10-10. This may be a timing difference (announcement at the fall meeting). It is not reconciled here.
10. **ORCID vs Crossref** on the PRIMO OSTI report (DOI 10.2172/3031242): ORCID claims it, and Crossref's author list omits him.
11. **INFORMS ICS Prize page** lists the 2004 award to "Nikolaos V. Sahinidis, Carnegie Mellon University". In 2004 he was at UIUC (CV). The page uses a later affiliation.

## Gaps

- **No first-person account of why he moved into global optimization (1991–92)** or why he built BARON as general-purpose software. The triggers in §4-B are circumstantial. The 1991 GBD-convergence paper, a candidate trigger, was not read: no abstract in Crossref or OpenAlex, and the full text is paywalled.
- **No stated reasons** for the UIUC → CMU move (2007), for declining the Marie Curie chair (2006), or for leaving bioinformatics, deep RL or the science-of-heuristics line.
- **No transcript, video or slides** found for any talk, including the 2010 award lecture "Three decades in the development of algorithms and software" and the yearly BARON status talks. Nothing was saved under `sources/talks/`.
- **Blocked or not read**: DBLP (anti-bot challenge); the 2009 *OMS* "Global optimization" foreword (Taylor & Francis returned 403 to the automated download); the ACS Energy Letters 2025 full text (403); the CityU 2022–23 seminar abstract (Incapsula block). No circumvention was attempted.
- **Khachiyan Prize citation** not found (see Contradictions 9). Citations for the Carathéodory Prize (2015; the isogop.org page returned 404) and the NAE election beyond the one-line quote: not found.
- **Rejected papers, review exchanges, retractions**: none public.
- **Field-timing context** was not checked for stochastic integer programming, deep RL for scheduling or self-driving labs (§5 marks these "not checked").
- **SECQUOIA** testing framework (BARON 2025.11.17 notes): not identified.
- **Exact start month** of the *MPC* editorship (CV: "2025-present").
- **Placements** in §3.2 are as listed in the CV, a mix of first and current positions. Not checked individually.
- The 2021 quote that a "famous collection of challenging test problems" went from "about 5-10%" to "about two-thirds" solved does not name the collection. Unverified.

## Sources

Primary (P)
1. Sahinidis, N. V., *Curriculum Vitae*, 76 pp., footer dated 7 Oct 2026 (PDF created 9 Oct 2026). https://sahinidis.coe.gatech.edu/sites/default/files/content/nikos/NVS%20cv.pdf. P
2. Sahinidis Optimization Group website: /nick, /research (and the global optimization, informatics, black-box and ML, process synthesis, and test-problems pages), /software (BARON, ALAMO, ALAMO motivation, AMODEO, bioinformatics), /group, /news, /sponsors, /student-openings. Undated, live 2026-10-10. https://sahinidis.coe.gatech.edu/. P
3. Georgia Tech ISyE faculty profile "Nikolaos Sahinidis" (education, about, representative publications), live 2026-10-10. https://www.isye.gatech.edu/users/nikolaos-sahinidis. P
4. ORCID public record 0000-0003-2087-9131 (works, employments, educations), via https://pub.orcid.org/v3.0/0000-0003-2087-9131, 2026-10-10. P
5. arXiv API, query au:Sahinidis (14 entries, 2017–2026). http://export.arxiv.org/api/query?search_query=au:Sahinidis. P
6. The Optimization Firm, "About The Optimization Firm", "Our team", "Latest News". https://minlp.com/about-us, https://minlp.com/our-team, https://minlp.com/news, live 2026-10-10. P
7. The Optimization Firm, BARON release notes (BARON 1.0, 1991 → 2026.9.10). https://minlp.com/baron-release-notes. P
8. The Optimization Firm, ALAMO release notes (2013.10 → 2026.9.10). https://minlp.com/alamo-release-notes. P
9. The Optimization Firm, BAM release notes and the "Branch-And-Model (BAM) Optimization Tool" page. https://minlp.com/bam-release-notes, https://minlp.com/bam-data-driven-optimizer. P
10. The Optimization Firm, BARON publications list. https://minlp.com/baron-publications. P
11. GAMS Development, "GAMS/BARON" poster (PDF created 12 Oct 2001). https://www.gams.com/archives/ads/poster_baron.pdf. P
12. Sahinidis, N. V., "Mixed-integer nonlinear programming 2018", *Optimization and Engineering* 20(2):301–306, 2019. DOI 10.1007/s11081-019-09438-1 (full text read). P
13. Rios, L. M. & Sahinidis, N. V., "Derivative-free optimization: a review of algorithms and comparison of software implementations", *J. Global Optim.* 56(3):1247–1293, 2013. DOI 10.1007/s10898-012-9951-y (abstract and §1 read). P
14. Ma, K., Rios, L. M., Zheng, H., Sahinidis, N. V. & Rajagopalan, S., "Model-and-search: a derivative-free local optimization algorithm", *Comput. Optim. Appl.* 92(3):889–921, 2025. DOI 10.1007/s10589-025-00686-9 (front matter, §1, §7, declarations read). P
15. Wilson, Z. T. & Sahinidis, N. V., "The ALAMO approach to machine learning", arXiv 1705.10918 (2017); published in *Comput. Chem. Eng.* 106:785–795, DOI 10.1016/j.compchemeng.2017.02.010 (abstract and §1 read). P
16. Springer article pages, abstracts: Sahinidis 1996 (DOI 10.1007/BF00138693); Ryoo & Sahinidis 1996 (DOI 10.1007/BF00138689); Zhang & Sahinidis 2025 (DOI 10.1007/s10589-024-00633-0); Kuznetsov & Sahinidis 2025 (DOI 10.1007/s10898-025-01476-7). P
17. Cozad, A., Sahinidis, N. V. & Miller, D. C., "Learning surrogate models for simulation-based optimization", *AIChE J.* 60(6):2211–2227, 2014. DOI 10.1002/aic.14418 (abstract via Crossref). P
18. MIT Applied Mathematics Colloquium, "Global optimization with branch-and-reduce" (abstract), Sahinidis, 1 Oct 2007. https://math.mit.edu/amc/2007fa/Nikolaos_Sahinidis.pdf. P
19. Springer, *Mathematical Programming Computation* editorial board page (Editor-in-Chief and former EICs), live 2026-10-10. https://link.springer.com/journal/12532/editorial-board. P
20. Crossref REST API (api.crossref.org) records for the 123 DOIs checked in this run, 79 of them cited in this file (bibliographic metadata and online/print dates), queried 2026-10-10. P (registry)

Secondary (S)
21. Mathematics Genealogy Project: Nikolaos V. Sahinidis (id 22106), Ignacio E. Grossmann (id 36078), Roger W. H. Sargent (id 96603). https://www.mathgenealogy.org/id.php?id=22106. S
22. Georgia Tech ISyE news, "ISyE Welcomes Nick Sahinidis", 19 Aug 2020. https://www.isye.gatech.edu/news/isye-welcomes-nick-sahinidis. S
23. Georgia Tech ISyE news on Sahinidis joining as inaugural Butler Family Chair (contains quoted statements), 15 Jul 2021. https://www.isye.gatech.edu/news/nick-sahinidis-joins-isye-inaugural-butler-family-chair. S
24. CMU Chemical Engineering news, "Optimizing processes with AI", 31 Jul 2018 (Wayback snapshot 2019-08-23; contains quoted statements). https://www.cmu.edu/cheme/news/2018/07_july/sahinidis-ai.html. S
25. CMU Chemical Engineering news item on his 2010 AIChE Computing in Chemical Engineering Award, with the award citation (Wayback snapshot 2019-08-25). https://www.cmu.edu/cheme/news/archived-news/2010/sahinidis-aiche-computing.html. S
26. CMU Chemical Engineering news, "Sahinidis name Editor-In-Chief of OPTE", June 2017 (Wayback snapshot 2019-07-19). https://www.cmu.edu/cheme/news/2017/06_june/Sahinidis-OPTE.html. S
27. Georgia Tech Research news, on three faculty and two alumni elected to the NAE, 9 Feb 2022 (Wayback snapshot 2022-02-23). https://research.gatech.edu/trio-faculty-join-alums-named-national-academy-engineering. S
28. Mathematical Optimization Society, "2006 Beale-Orchard-Hays Prize Citation" (Wayback snapshot 2013-06-17). http://www.mathopt.org/?nav=boh_2006. S
29. INFORMS, "INFORMS Computing Society Prize" (list of winners), live 2026-10-10. https://www.informs.org/Recognizing-Excellence/Community-Prizes/INFORMS-Computing-Society/INFORMS-Computing-Society-Prize. S
30. INFORMS Optimization Society, Khachiyan Prize pages and the "2026 INFORMS Optimization Society Prizes" call, live 2026-10-10. https://connect.informs.org/optimizationsociety/prizes/khachiyan-prize, https://connect.informs.org/discussion/2026-informs-optimization-society-prizes. S
31. Texas A&M Hagler Institute for Advanced Study, "Dr. Nick Sahinidis" (Class of 2024–25), live 2026-10-10. https://hias.tamu.edu/fellow/dr-nick-sahinidis/. S
32. Georgia Tech ISyE, "In Memoriam: Shabbir Ahmed" (2019). https://www.isye.gatech.edu/news/memoriam-shabbir-ahmed. S
33. Google Scholar profile PTXe50QAAAAJ (interests, citation totals, recent items; read through a WebFetch summary on 2026-10-10, not checked line by line). https://scholar.google.com/citations?user=PTXe50QAAAAJ. S
34. GAMS, "BARON" solver manual page (development history statement). https://www.gams.com/54/docs/S_BARON.html. S
35. Horst, R. & Tuy, H., *Global Optimization: Deterministic Approaches*, Springer, 1990. DOI 10.1007/978-3-662-02598-7 (field context). S
36. Pardalos, P. M. & Phillips, A. T., "Global optimization of fractional programs", *J. Global Optim.* 1(2):173–182, 1991. DOI 10.1007/BF00119990 (field context: dates *JOGO* volume 1 to 1991). S
37. Adjiman, C. S., Dallwig, S., Floudas, C. A. & Neumaier, A., "A global optimization method, αBB, for general twice-differentiable constrained NLPs — I. Theoretical advances", *Comput. Chem. Eng.* 22(9):1137–1158, 1998. DOI 10.1016/S0098-1354(98)00027-1 (field context). S
38. Conn, A. R., Scheinberg, K. & Vicente, L. N., *Introduction to Derivative-Free Optimization*, SIAM, 2009. DOI 10.1137/1.9780898718768 (field context). S
39. Bertsimas, D., King, A. & Mazumder, R., "Best subset selection via a modern optimization lens", *Ann. Statist.* 44(2):813–852, 2016. DOI 10.1214/15-AOS1388 (field context). S
40. Khalil, E., Le Bodic, P., Song, L., Nemhauser, G. & Dilkina, B., "Learning to Branch in Mixed Integer Programming", *AAAI* 30(1), 2016. DOI 10.1609/aaai.v30i1.10080 (field context). S
41. Hastie, T., Tibshirani, R. & Tibshirani, R., "Best Subset, Forward Stepwise or Lasso? Analysis and Recommendations Based on Extensive Comparisons", *Statist. Sci.* 35(4):579–592, 2020. DOI 10.1214/19-STS733 (field context). S
42. Bertsimas, D., Pauphilet, J. & Van Parys, B., "Sparse Regression: Scalable Algorithms and Empirical Performance", *Statist. Sci.* 35(4):555–578, 2020. DOI 10.1214/19-STS701 (field context). S

---

## Update 2026-11-20 (full-text pass, T3.6)

Source: `08-deep-reading-synthesis.md` §8–§9, built from the paper cards (`07-paper-cards.md`; 115 works read in full or in part, 111 at abstract level, 44 at metadata level). Citations like [S006 p. 15] point to the card and the page of the file it read; a version word (manuscript, preprint, arXiv, manual) names a file that is not the journal edition. §§1–8 above stay as the web-research record of 2026-10-10; where the full texts change the picture, this section says so.

### 9. Topics and turns in the full texts (08 §8, copied)

Topic counts are carded works per period (non-skip; any read level), classified by this note from titles and cards; *full* is the number read in full or in part.

| Period | Carded works (full) | Main topics in the cards | Full-text anchors |
|---|---|---|---|
| 1987–1995 | 20 (0) | Planning, scheduling and capacity expansion (13, eleven of them with Grossmann); GBD convergence; the first global papers | Abstracts and metadata only [S023; S036; S008; S013] |
| 1996–2000 | 25 (6) | Global optimization and BARON (8), planning under uncertainty and the heuristics line (6), robust control (3) | [H010; S025; S079; S058; S077] |
| 2001–2005 | 39 (22) | Convexification and relaxations (9), BARON manuals (7), complexity and approximation (5), stochastic programming (3), crystallography (3) | [S032; S028; S053; S101; S006; S003; S024; S010; S029; S119; S014; S002; S069; S168; S198; S035] |
| 2006–2010 | 28 (7) | Crystallography, proteins and drug delivery (12), global algorithms (3), relaxations (2) | [S161; S361; S044; S204; S254; S218; S118] |
| 2011–2015 | 40 (14) | Surrogates and CCSI (14), relaxations (9), LP and GPU linear algebra (3), molecular design (3) | [S217; S173; S347; S052; S039; S018; S109; S001; S015] |
| 2016–2020 | 59 (29) | ALAMO, ML and RL (15), editorial service (8), DFO and tuning (6), relaxations (6), global algorithms (6), planning (5), molecular design (5) | [S017; S104; S046; S084; S031; S022; S007; S182; S090; S159; S112; S191] |
| 2021–2026 | 58 (36) | Surrogates and symbolic regression (13), DFO benchmarks (8), relaxations (6), molecular and materials design (5), networks with Dey (4), Euclidean-norm problems (4), ML inside solvers (3), self-driving labs (3) | [S116; S133; S128; S165; S238; H007; S190; S284; S212; S269; S170; S205; S206; S239; S272; H009] |

**Turns visible in the full texts.**
- *The heuristics line* runs in full texts from a 2000 manuscript to 2004 [S118 preprint p. 1; S119 preprint p. 1] and then goes quiet, with echoes in 2021 [S213] and 2026 [S238 manuscript pp. 10–14] (Method 6).
- *Convexification feeds the engine*: the theory papers of 2001–2002 [S032; S028; S053; S101] become BARON's 2004–2005 relaxation machinery [S006 pp. 4–7; S003 pp. 15–23].
- *The move to CMU (2007)* adds sponsor-driven surrogate work [S217; S347; S173] and benchmark-first DFO [S001]; the crystallography and protein line thins out (12 carded works in 2006–10, 3 in 2011–15, none later).
- *Georgia Tech (from 2021)* adds co-supervised theory and applications with ISyE colleagues [S128; S165; S238; S388; H009; S284; S269], with method development moving outside BARON (§2, Method 2), and a return to large DFO benchmarks around BAM [S270; S272; S273; S277].
- *The relaxation stance moves with subsolver technology* (§3.2 item 10).

**What stayed constant.** Certified global optima as the yardstick, from 1999 [S025 pp. 14–15] to 2026 [S272 p. 8]; duality-based reduction, from 2000 [S077 pp. 12, 15] to 2025 [S190 pp. 4–9; H007 pp. 18–25]; BARON as the instrument, from the 2000 manual [S077 pp. 7–9] to a 2026 presolve [S239 p. 32]; LP-first relaxations with cheaper emulations of strong ones, from 2005 [S003 p. 1] to 2022 [S133 arXiv p. 1]; small algebraic models, from 2013 [S052 manuscript p. 10] to learned branching in 2026 [S269 arXiv pp. 9–10].

**Against note 06.** The full texts agree that turns follow institutional moves (UIUC → CMU → Georgia Tech), and they date the end of the heuristics line more precisely: last manuscripts 2000–2004, not only a gap after 2004 [06 §4.2].

### 10. Collaboration pattern (08 §9, copied)

Counts are carded works (non-skip, any read level) with the coauthor named on the card.

| Period | Most frequent coauthors (carded works) | Pattern seen in the full texts |
|---|---|---|
| 1987–1995 | Grossmann 12 (all but two in 1991–92) | PhD-era planning MILP/MINLP with his adviser; first global papers with Ryoo [S008] |
| 1996–2000 | M. L. Liu 5, Shectman 3, Ahmed 3, VanAntwerp and Braatz 3, Vander Wiel 2, Tawarmalani 2 | Two-author papers, student first and he last; a robust-control collaboration with a colleague's group in the same department [S079 p. 1]; the manual is his alone and credits 17 students [S077 pp. 8–9] |
| 2001–2005 | Tawarmalani 18 of 39, Ahmed 6, Furman 4, Vaia 3 | The convexification years with one former student, then at Purdue; the complexity and approximation papers with Furman and Ahmed [S024; S010; S119; S029] |
| 2006–2010 | W. Xie 6, A. B. Smith 4, Chang 2, Bao 2, Elble 2 | Students on crystallography, proteins and GPU computing; a phasing module released inside another group's program, SnB [S161 manuscript pp. 1, 3, 7–8] |
| 2011–2015 | D. C. Miller (NETL) 9, Cozad 4, Khajavirad 4, Yan Zhang 3, Chang 3, Zorn 3 | Consortium papers in which he is one of many authors [S217 p. 3; S347 p. 3] beside two-author student papers [S052; S039] |
| 2016–2020 | Puranik 5, Ploskas 5, Wassick (Dow) 5, Grossmann 5, Agarwal 5, Austin 4, Trahan (Dow) 4, Kılınç 4 | Dow-sponsored projects with company engineers as co-authors [S007 arXiv p. 1; S022 arXiv p. 1; S183 p. 1]; CMU students and postdocs; editor-in-chief notices [H011; S306; S318; S304] |
| 2021–2026 | Dey 7, D. Oh 7, Kuznetsov 5, K. Ma 5, Rajagopalan (Dow) 5, Y. Zhang (TOF) 4, Raghunathan (MERL) 4, Fardis 4 | Students co-supervised with Dey (Li, Choudhary; per note 04) [S128 arXiv p. 1; S238 manuscript p. 1]; papers with Nemhauser and Bayramoglu [S284 p. 1; S269 arXiv p. 1] and with Gounaris, who is corresponding author [S189 arXiv p. 1]; BARON work with TOF staff [S239 p. 1]; NETL and DOE programmes [S165 manuscript p. 30; S206 manuscript p. 1] |

**Across the career.** Tawarmalani is the most frequent coauthor (25 coauthored works, 1999–2015), then Grossmann (19, 1989–2020), D. C. Miller (12, 2011–2018), Ahmed (12, 1998–2019), Ploskas (8, 2018–2026) and Raghunathan (7, 2018–2025). Sole-authored items are manuals, the 2004 review, a 1996 book review, editorials and prize notices [S077; S159; S112; S191; S002; H010; S038; S306].

**Partners.** Dow (2015–2025), DOE/NETL (2011–2026), MERL (2018–2025) and TOF (2020–2026) supply problems, co-authors and funding [S007 arXiv p. 1; S183 p. 8; S165 manuscript pp. 1, 30; S074 arXiv p. 1; S239 p. 1]. Students carry topics to him as well as from him: in the acknowledgments of the 2003–04 review, his former students Liu and Ahmed "introduced me to many of the topics discussed in this paper" [S002 manuscript p. 22] (the FOCAPO version has the same sentence); black-box applications were MS theses [S001 pp. 41–47].

**Editorial practice, one instance.** As guest editor, his co-authored submission to the special issue was handled by a co-editor, and he saw nothing of its review [S208 p. 5] (§10 item 6).

### 11. Corrections and refinements to §§1–8

- **§5 row "Science of heuristics" and §6 (the stated long-term goal "not pursued")**: the line was pursued and practised before it went quiet. Four full texts written 2000–2004 prove hardness first and give LP-based heuristics with proven and computed bounds [S024 manuscript pp. 10–25; S029 preprint pp. 9–26; S118 preprint pp. 9–21; S119 preprint pp. 6–22], and two reviews state the paradigm, one in his sole voice [S002 manuscript p. 18; S010 preprint p. 8]; S118 was written in 2000 and published in 2008; the last manuscripts date from 2000 to 2004 [S118 preprint p. 1; S119 preprint p. 1]; echoes follow in 2021 [S213] and 2026 [S238 manuscript pp. 10–17]. What stays unpursued is the stated goal of provably optimal heuristics. SKILL.md now carries the line as Method 6.
- **§4.2 item 4 (exits are silent)**: still no stated reason for any exit; the full texts only date the end of the heuristics line more precisely (above) and show the crystallography and protein line thinning after the move to CMU (12 carded works in 2006–10, 3 in 2011–15, none later; 08 §8).
- **Relaxation stance (BARON's second generation, §1 and §4)**: not one change from polyhedral (2005) to hybrid (2018) but a dated sequence that follows subsolver technology: in 2000 the IQP module defaulted to a quadratic relaxation (the NLP module to a linear one) and a mixed-integer SDP module shipped [S077 pp. 40, 53, 92–95]; SDPs argued on strength in 2001 [S032 pp. 2, 20]; an LP chosen by gap and time in 2002 [S053 pp. 21–25]; LP-only in 2004–05 [S006 pp. 3, 7; S003 pp. 1–2]; the strongest SDPs priced at three orders of magnitude more time than weaker ones in 2011 [S018 pp. 18–19]; hybrid LP/NLP in 2018 [S030]; SDP-quality bounds from convex quadratic cuts in 2021–22 [S133 arXiv pp. 12, 18–22]; quadratic relaxations re-tested in 2025 [S189 arXiv pp. 1–2] (08 §3.2 item 10).
- **Georgia Tech period (§1, §2)**: the theory and application lines with Dey (co-supervised), Nemhauser and Gounaris prototype in Python/Pyomo or SCIP: with Dey, BARON or SCIP as baseline or bound source [S128 arXiv pp. 17–19; S165 manuscript pp. 23–24]; with Nemhauser, a module in SCIP with no BARON [S269 arXiv p. 11]; with Gounaris, BARON as comparator [S189 arXiv pp. 19, 21]; the BARON-internal papers of 2025–26 are first-authored by TOF staff [S212 pp. 1, 16; S239 p. 1] (08 §2, Method 2; corrected at the T3.6 review).
- **Turns follow institutional moves (§4.2)**: confirmed by the full texts (08 §8, "Against note 06").

---

## Update 2026-11-28 (second full-text pass, T4)

Source: `08-deep-reading-synthesis.md` §12, built from the 36 cards of batches c4-01–c4-09, b4-01, s4-01 and s4-02 (149 works now read in full or in part). Citations as in the 2026-11-20 update; `TR` names a technical report read instead of the journal text. §§1–11 stay as written.

### 12. Full texts by period, after the pass

Full or partial cards by digest year (the journal year; several texts were written earlier, e.g. S021 in 1988, S054 in 1989, S023, S036 and S062 in 1990, S004, S013 and S093 in 1995, S059 in 2012, S009 and S030 in 2013): 1985–95: 0 → 8 · 1996–2000: 6 → 14 · 2001–05: 22 → 31 · 2006–10: 7 → 7 · 2011–15: 14 → 20 · 2016–20: 29 → 32 · 2021–26: 36 → 38 · undated: 1.

| Period | Added full texts | What they add |
|---|---|---|
| 1987–1995 | S021 TR, S054 TR, S263, S023 TR, S036 TR, S062 TR (CMU reports with Grossmann); S178; S051 manuscript (partial) | Planning and scheduling MILP/MINLP formulations judged by nodes and time [S054 TR p. 42; S036 TR pp. 30–31]; GBD's failure on nonconvex problems analysed [S023 TR pp. 18–24]; BARON's first report: a research platform with user subroutines and two modules [S178 pp. 2–5] |
| 1996–2000 | S004 preprint, S013 preprint, S093 preprint (all written in 1995); H027, H028, S019 preprint, S138 manuscript; S077 (now in full) | Branch and reduce at its source [S013 preprint pp. 5–15]; five modules in the note's file of 4 December 1995 (the text carries no date) [S004 preprint pp. 2–3; RESOURCES row 348]; planning under uncertainty with Ahmed [H027; S019 preprint]; the complexity-first line in full text from 1997 [H028 pp. 2–6; S138 manuscript pp. 1, 4] |
| 2001–2005 | H015, H017–H022, H014, S194 | His teaching and talks of 2002–03 (course cee498 at UIUC; COCOS 2002; GAMS 2003) |
| 2011–2015 | X002, S009 manuscript, H025, S109, H026, S059 TR | The Khajavirad convexification line (thesis, papers, a 2012 IBM report); ALAMO's 2013 manuscript and the 2013 and 2015 manuals |
| 2016–2020 | S030 TR (written 2013), H023, X001 | The hybrid relaxation (BARON 12.0, 2013); his 2017 ALAMO lecture; Nohra's thesis (three BARON modules) |
| 2021–2026 | H024 (partial), S158 | His 2021 spectral-relaxation talk; a simplex crash paper with Ploskas |

### 13. Turns, refined

- **Before the global line** (inferred link): the PhD reports analyse decomposition failing on nonconvex models [S054 TR pp. 41–42; S023 TR pp. 18–24]; the two-minimum instance of the 1990 report [S023 TR p. 18] returns in 2002–03 as the root-node proof by range reduction [H021 p. 3; H014 p. 15]. No text gives a reason for the turn (§4, *no stated reason*, stands).
- **BARON as the instrument from 1995**: "The software's main purpose is to serve as a flexible platform for research." [S178 p. 3]; free for non-commercial use [S004 preprint p. 5; S178 p. 2].
- **The relaxation stance, dated from 1995**: convex nonlinear relaxations solved by MINOS [S013 preprint p. 22]; the 2000 module defaults [S077 pp. 43, 52–53]; LP argued from robustness in the 2002–03 slides while NLP and SDP solvers are listed [H020 pp. 36, 38; H014 pp. 10, 18]; polyhedral 2004–05; the hybrid by May 2013 in BARON 12.0, at convex nodes only [S030 TR pp. 1, 21–24]; QP and QCP modules as BARON 19.12 builds by April 2020 [X001 pp. 1, 93, 136]; his own 2021 slide gives the same history from 1995 on [H024 p. 2].
- **The heuristics line** starts in full text in 1997 [H028; S138 manuscript], three years before the 2000–2004 texts; it is announced as an agenda in his 2002 deck [H020 p. 4].
- **Teaching (2002)**: the UIUC course cee498 [H017–H022] shares a deck line with his COCOS talk [H015].
- **Last 12 months (§7)**: unchanged; the newest of the 36 texts is from 2021 (H024, S158), so there is no *Latest* item.

### 14. Corrections and refinements to §§1–11

- **§11, relaxation stance**: *hybrid LP/NLP in 2018* → written by May 2013 and shipped in BARON 12.0, for nodes proven convex only [S030 TR pp. 1, 21–24]; the sequence now starts in 1995 (above).
- **§9 table, 1987–1995 row**: *Abstracts and metadata only [S023; S036; S008; S013]* → eight full texts (above); S008 stays abstract-level.
- **§3.2 and §6 (students and lineage)**: two theses read as the students' voice: Khajavirad, co-advised with Michalek, from mechanical engineering [X002 pp. 2, 6]; Nohra, whose acknowledgments name former members who answered his BARON questions [X001 pp. 3–5].
- **§1 dated timeline, 1995**: the BARON report UILU-ENG-95-4002 is a separate report of March 1995, revised June 1995, not the report version of the 1996 note [S178 pp. 1–9; S004 preprint p. 1].
