# Ivet Galabova — stated research methodology

- **Dimension** · Choosing and testing LP presolve, postsolve, crash procedures and changes to HiGHS.
- **Research date** · 2026-11-30
- **Sources consulted** · 17 public sources for the findings and gaps, 16 primary and one secondary. Five web searches. Four verified DOI or arXiv identifiers cover three works, including one checked for attribution.

Galabova’s University of Edinburgh PhD thesis is dated 2022 on the title page. The archive issued it on 2023-01-18, names Julian Hall and Jacek Gondzio as supervisors, and provides an open PDF. Crash-paper page numbers refer to the open arXiv preprint. The journal’s version of record was **not read**. The four local public source folders held only placeholders. Findings are faithful paraphrases except for the short passages in quotation marks. [Thesis][thesis] · [Archive metadata][thesis-record]

## 1. Research taste

- [stated] **Primary, joint with Hall, 2018.** Galabova and Hall asked two questions about John Forrest’s Idiot crash in Clp. Does it shorten the full run to a basic optimum? Can an approximate point be useful in its own right for a particular application? Each question requires a different measurement. [Crash paper, pp. 1–2, 14–15][crash] · [Joint talk, slides 7, 9, 13][crash-talk]
- [stated] **Primary, individual, 2026.** Asked about first-order LP on GPUs, Galabova wanted to explore which problems would benefit. She expressed doubt that the advantage would extend across the full range faced by HiGHS users. [Nextmv interview, question about the future of open source][interview]

## 2. Problem choice

- [stated] **Primary, individual recollection, 2022.** As a PhD student in autumn 2016, she combined “my prototype presolve implementation” with Huangfu’s serial dual simplex. Hall then reimplemented the Maros–Mitra crash. A comparison against EMSOL on a customer’s feed-formulation LP, `dcp2`, secured development funding. [Thesis, p. 41, Tables 5.1–5.2][thesis]
- [stated] **Primary, joint with Hall, 2018.** Clp’s performance on several difficult LPs, including linearizations of quadratic assignment problems (QAPs), was striking and poorly explained. The authors asked how much of that advantage came from the crash and why those instances responded. They credited Forrest with the algorithm. [Crash paper, p. 2][crash] · [Joint talk, slides 2–4, 8][crash-talk]

## 3. Idea generation

- [stated] **Primary, individual, 2022.** A zero-cost column singleton worked well in Glop. She compared elimination order using matching subsets of reductions in Glop and HiGHS. [Thesis, pp. 19, 22][thesis]
- [stated] **Primary, joint with Hall, 2018.** The authors checked competing explanations for crash accuracy. They found an association with the condition of the presolved constraint matrix and no meaningful association with primal or dual degeneracy. They disclosed that `storm_1000` exceeded the resources available to compute its condition number. [Crash paper, §4.1, pp. 12–13][crash]
- [stated] **Primary, individual, 2026.** Galabova traced her choice of an initial style guide to a Google internship. She described borrowing practices for formatting, testing and modular design, with exceptions as HiGHS developed. [Nextmv interview, question about knowledge transfer][interview]

## 4. Experiments and execution

- [stated] **Primary, individual, 2022.** Record which row or column implied a bound. Check the Karush–Kuhn–Tucker (KKT) conditions at each reversal. For a doubleton equality, use the retained variable’s bounds and basis status. A dual choice feasible at one reversal may fail later. [Thesis, pp. 20–24][thesis]
- [stated] **Primary, joint with Hall, 2018.** On 30 LPs the authors forced Clp 1.16.10 to use primal simplex with and without crash, included presolve in both total times, then checked Clp’s default primal/dual choice. On their Intel i7-6700T with 16 GB, `truss` ran 20% longer with crash. [Crash paper, pp. 6–7, Table 1][crash]
- [stated] **Primary, individual, May–June 2024.** When Linux users needed a path change or a downstream patch to run HiGHS, Galabova asked both reporters to test whether her branch removed their respective workarounds. One found a second problem on CMake 3.22.1. She promised a build change and closed the issue after telling the reporter the fix was in v1.7.1. [Issue 1676, May 3 through June 12][issue1676] · [PR 1745][pr1745]

## 5. Judging results

- [stated] **Primary, individual, 2022.** Zero-cost singletons sometimes reduced elimination counts. Their doubleton-equality special case added little to more frequent fixed-column checks. Only the fixed-column change became a default. Extending the singleton to bounded inequalities risked incorrect eliminations. [Thesis, pp. 23–24][thesis]
- [stated] **Primary, individual, 2022.** Of 74 challenging LPs with a one-hour limit, 40 had reductions and solved in both settings. For those 40 she reported a 1.67× geometric-mean speedup and a 1.35× ratio of shifted geometric-mean times. Seventeen failed in at least one setting and 17 had no reductions. [Thesis, pp. 24–26][thesis]
- [observed] [inferred] **Primary table, independent check.** For `neos5251015`, the 0.26 s spent in presolve accompanied a rise from 40.40 s to 337 s overall. This loss cannot be explained by the time spent running presolve alone. [Thesis, Table 3.1, p. 26][thesis]
- [stated] **Primary, joint with Hall, 2018.** The convergence theorem assumed exact subproblem solves. Clp used approximate solves and stopped after finitely many iterations. Applying the crash to the dual of the QAP linearization yielded lower bounds too weak to certify the primal approximation. [Crash paper, pp. 14–15][crash] · [Joint talk, slides 9, 12–13][crash-talk]
- [stated] **Primary, five coauthors, 2025.** The JuMP/HiGHS energy-modeling team pointed out that even a trivially presolved empty row costs memory and time to construct. They described using a model analyzer to examine numerical issues and check the returned point against primal, dual and optimality tolerances. [JuMP update, model diagnostics][jump]

## 6. Writing and talks

- [stated] **Primary, individual, 2022.** For solver documentation she advocated examples that guide users through setup and the public API. She credited Ramey and Brooks in explaining this choice. [Thesis, p. 43][thesis]
- [stated] **Primary, joint talk, 2018.** On the slide showing crash accuracy, the authors told the audience that calculating objective error required a known optimum. A benchmark figure could therefore answer a question the solver could not answer for a new LP. [Joint talk, slide 9][crash-talk]

## 7. Research organisation

- [stated] **Primary, individual, 2026.** Users contributed language interfaces. The team also sought help from experienced C# programmers. Galabova said solver changes faced a maintenance test because “we have to ensure we can maintain it in the future”. She also described the early investment in a consistent C API for multiple language interfaces. [Nextmv interview, questions about contributions and knowledge transfer][interview]
- [stated] **Primary, individual, 2026.** She valued users who shared a model the team could inspect. Her reason was that “we do miss edge cases sometimes.” [Nextmv interview, question about participation][interview]
- [observed] **Primary project record, January 2024.** The HiGHS newsletter identified her as Integration and Development Manager from 2022 and described development with Hall from solvers written by graduate students and a developer. [HiGHS Newsletter 24.0, p. 2][newsletter]

### Repetition counts

- [inferred] **Three independent occasions, all primary and individual.** The recurring criterion was what the user would have to install or configure. Galabova discussed minimal build dependencies in 2022, asked users to verify the removal of two workarounds in 2024, and in 2025 asked whether a proposed Python packaging change preserved a single installation step. [Thesis, pp. 44–45][thesis] · [Issue 1676, May 3][issue1676] · [Issue 2479, July 30][issue2479]
- [inferred] **Two independent occasions, primary and individual.** The risk that ordinary tests miss unusual numerical behavior appears in the thesis and in her interview about user models. For the crash, the paper, talk and later thesis chapter report the same investigation and count as one study. Other findings above have one documented occasion each unless a separate occasion is given. [Thesis, p. 22 and ch. 4][thesis] · [Nextmv interview][interview] · [Crash paper][crash] · [Joint talk][crash-talk]

## Authorship and account identification

- [practice] **Primary records, strong identification.** PaPILO explicitly links Ivet Galabova to `@galabovaa` and credits its initial dual-postsolve draft to her. The same account opened and merged HiGHS PR 1745. The associated commit `ab766f8` names Ivet Galabova as author of a change to `app/CMakeLists.txt`. [PaPILO contributors][papilo] · [HiGHS PR][pr1745] · [Commit with author and file][patch1745]
- [observed] **Primary team accounts, 2018–2019.** The OR60 deck credited Galabova with presolve/postsolve. Hall’s INFORMS deck credited crash jointly to Hall and Galabova. Huangfu’s simplex work, Schork’s interior-point work and Feldmeier’s QP work belonged to other members of the HiGHS team. The HSOL 1.0 README credited Hall and Galabova jointly for the additions of presolve, crash and an advanced-basis start. [OR60, slides 19, 22][or60] · [Hall, slide 6][informs] · [HSOL README, lines 18–21][hsol]
- [practice] **Primary team code.** In HiGHS v1.1.1, `src/presolve/Presolve.cpp` optionally checks KKT conditions after restoring a doubleton equation. Its header names Hall, Galabova, Huangfu, Gottwald and Feldmeier collectively. The line-level implementer and authorship of later rules remain unverified by this record. [Pinned source, header and lines 3661–3669][presolve]

## Contradictions

- [stated] **Primary** and [observed] **secondary.** Galabova dated the integration to autumn 2016. The October 2025 JuliaCon biography placed the start of the project in 2017. Neither source explains the different dates. [Thesis, p. 41][thesis] · [JuliaCon biography][juliacon]
- [stated] **Primary, July 30, 2025.** Galabova said `scikit-build-core` allowed a single library per wheel. LecrisUT disputed that limit and distinguished bundling libraries from making the runtime links work. She then described a previous Windows linking failure. The exchange leaves their difference on the claimed limit intact. [Issue 2479][issue2479]
- [observed] **Primary, unclear denominator.** Table 3.1 has 40 model rows. Six paired times increased, including three the text called significantly slower. A separate sentence counts two postsolve cleanups among 42 solved problems without specifying how that group relates to the table. [Thesis, pp. 24–26][thesis]

## Gaps

- [observed] **Primary material reviewed.** No individual statement was located on supervising students, writing research papers or preparing talks. No account of a rejected paper or formal retraction was found. Section 5 records the abandoned default reduction and the unsuccessful attempt to bound the QAP optimum.
- [observed] **Primary records.** Separate postsolve time is absent from Table 3.1. The 2025 workshop programme lists Galabova’s *Build systems and interfaces* on June 27. Slides **not read** because the public viewer did not expose the deck. The written Nextmv Q&A was read, though a subsequent visit to its URL redirected. [Thesis, p. 26][thesis] · [Workshop programme][workshop] · [Nextmv Q&A][interview]
- [observed] **Primary bibliographic check.** *Presolve heuristics in HiGHS: implementation and computational study* lists Simon Spoorendonk alone and studies MIP primal heuristics. Author record and abstract read, full text **not read**. Galabova’s later LP presolve authorship remains unverified. [arXiv:2609.22938][other-paper]

## Differences from the prior

- **Overturned for the singleton decision** · [stated] Primary. Prior item 5 expected a timing comparison for each proposed rule. The rule-selection experiment in §3.5 and the whole-presolver timing comparison in §3.7 answer different questions. [Thesis, pp. 23–26][thesis]
- **Deepened** · [stated] Primary. Prior item 3 anticipated recovery of an eliminated variable. The doubleton example also requires a choice of duals and a valid simplex basis. [Thesis, pp. 20–23][thesis]
- **Deepened** · [stated] Primary. The prior left the test sets and parallel-simplex credit uncertain. The thesis distinguishes Netlib from the Mittelmann-plus-industrial set. The OR60 team credited Huangfu with the PAMI ideas used in Xpress. [Thesis, pp. 24–25][thesis] · [OR60, slide 18][or60]
- **New** · [stated] Primary. Future maintenance capacity informed how she assessed outside contributions to the solver core. [Nextmv interview][interview]
- **New** · [practice] Primary. PaPILO names both her contribution and her account, extending the prior’s code attribution beyond HiGHS. [PaPILO contributors][papilo]

## Sources

The count treats a work and its bibliographic record as one source, and a pull request and its constituent commit as one source. *Primary* includes a collaborator’s first-hand project record. The JuliaCon biography is secondary for the project-start date. The prior snapshot is excluded.

1. *Presolve, crash and software engineering for HiGHS*, Ivet Galabova, University of Edinburgh PhD thesis, 2022, archive issue 2023-01-18. Primary. [Public PDF][thesis] · [Archive record, DOI 10.7488/era/2974][thesis-record]
2. *The “Idiot” crash quadratic penalty algorithm for linear programming and its application to linearizations of quadratic assignment problems*, I. L. Galabova and J. A. J. Hall, online 2019-04-23, *Optimization Methods and Software* 35(3), 488–501, 2020. Primary. The 2018 preprint’s title begins *A quadratic penalty algorithm*. [arXiv:1804.09172][crash-id] · [Preprint PDF][crash] · [University publication record, DOI 10.1080/10556788.2019.1604702][published]
3. *A quadratic penalty algorithm for linear programming and its application to linearizations of quadratic assignment problems*, Julian Hall and Ivet Galabova, Computational Optimization in Action, 2018-06-08. Primary joint slides. [Slide deck][crash-talk]
4. *In conversation with Pyomo and HiGHS: Open source in OR*, Tiffany Bogich interviewing Ivet Galabova and other panelists, written up by Dawn VanDerWende, Nextmv, published 2026-03-24. Primary edited Q&A for attributed responses. [Publisher’s interview][interview]
5. *An Open Energy Modeling update*, Oscar Dowson, Ivet Galabova, Joaquim Dias Garcia, Julian Hall and Mark Turner, JuMP, 2025-07-21. Primary joint post. [JuMP][jump]
6. *HiGHS cmake instructions result in bad linking*, ERGO-Code/HiGHS issue 1676, Ivet Galabova and reporters, March–June 2024. Primary. [Issue discussion][issue1676]
7. *add rpath to binary*, Ivet Galabova, ERGO-Code/HiGHS PR 1745 and commit `ab766f8e0e287bfc876755b92981ce717933bdba`, 2024-05-03 to 2024-05-07. Primary. [PR][pr1745] · [Commit patch][patch1745]
8. *Pybind11 3.0 support*, ERGO-Code/HiGHS issue 2479, Galabova, LecrisUT and other participants, July 2025. Primary. [Issue discussion][issue2479]
9. *HiGHS v1.1.1*, ERGO-Code/HiGHS contributors, `src/presolve/Presolve.cpp`, revision `31608db682ed3e0fddcdbc5bc899e03fec38c324`, inspected 2026-11-30. Primary team source. [Pinned file][presolve]
10. *Welcome to HSOL 1.0*, HSOL project, `mattmilten/h2gmp/README.md`, revision `ccbcccdf965c53b6c8504578f42c0356fe417607`, 2018-03-20 snapshot. Primary project credits. [Pinned README][hsol]
11. *PaPILO — Parallel Presolve for Integer and Linear Optimization*, PaPILO contributors, `scipopt/papilo/README.md`, revision `449e50da7f8eb8fe4c95cb729b58fab107f36323`, 2026-11-17 snapshot. Primary project credits. [Pinned contributor list][papilo]
12. *HiGHS: A High-Performance Linear Optimizer*, Julian Hall, Qi Huangfu, Ivet Galabova, Lukas Schork and Michael Feldmeier, 60th OR Society Conference, 2018-09-12. Primary team slides. [OR60 deck][or60]
13. *HiGHS: A High-performance Linear Optimizer*, Julian Hall, INFORMS Annual Meeting, Seattle, 2019-10-21. Primary collaborator account. [INFORMS deck][informs]
14. *HiGHS Newsletter 24.0*, HiGHS project, January 2024, p. 2. Primary project record. [Newsletter][newsletter]
15. *Keynotes*, JuliaCon Local Paris organisers, October 2025, entry for Ivet Galabova. Secondary for the project chronology. [Keynote biography][juliacon]
16. *Presolve heuristics in HiGHS: implementation and computational study*, Simon Spoorendonk, 2026-09-19. Primary author record and abstract, used for exclusion. [arXiv:2609.22938][other-paper]
17. *HiGHS Workshop 2025 — Schedule*, HiGHS workshop organisers, 2025-06-26 to 2025-06-27. Primary programme. [Friday schedule][workshop]

[thesis]: https://era.ed.ac.uk/bitstream/handle/1842/39725/GalabovaI_2022.pdf
[thesis-record]: https://hdl.handle.net/1842/39725
[crash]: https://arxiv.org/pdf/1804.09172
[crash-id]: https://arxiv.org/abs/1804.09172
[published]: https://www.research.ed.ac.uk/en/publications/the-idiot-crash-quadratic-penalty-algorithm-for-linear-programmin/
[crash-talk]: https://webhomes.maths.ed.ac.uk/hall/COA18/COA18.pdf
[interview]: https://www.nextmv.io/blog/in-conversation-with-pyomo-and-highs-open-source-in-or
[jump]: https://jump.dev/open-energy-modeling/2025/07/21/oem_update/
[issue1676]: https://github.com/ERGO-Code/HiGHS/issues/1676
[pr1745]: https://github.com/ERGO-Code/HiGHS/pull/1745
[patch1745]: https://github.com/ERGO-Code/HiGHS/commit/ab766f8e0e287bfc876755b92981ce717933bdba.patch
[issue2479]: https://github.com/ERGO-Code/HiGHS/issues/2479
[presolve]: https://raw.githubusercontent.com/ERGO-Code/HiGHS/31608db682ed3e0fddcdbc5bc899e03fec38c324/src/presolve/Presolve.cpp
[hsol]: https://raw.githubusercontent.com/mattmilten/h2gmp/ccbcccdf965c53b6c8504578f42c0356fe417607/README.md
[papilo]: https://raw.githubusercontent.com/scipopt/papilo/449e50da7f8eb8fe4c95cb729b58fab107f36323/README.md
[or60]: https://webhomes.maths.ed.ac.uk/hall/OR18/OR18.pdf
[informs]: https://webhomes.maths.ed.ac.uk/hall/INFORMS-HiGHS19/INFORMS-HiGHS19.pdf
[newsletter]: https://highs.dev/assets/HiGHS_Newsletter_24_0.pdf
[juliacon]: https://juliacon.org/local/paris2025/keynotes/
[other-paper]: https://arxiv.org/abs/2609.22938
[workshop]: https://workshop25.highs.dev/schedule
