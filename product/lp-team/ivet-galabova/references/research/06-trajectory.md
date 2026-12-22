# Ivet Galabova — research trajectory

| Researcher | Dimension | Team | Research date | Sources consulted and cited | `searches_used` |
| --- | --- | --- | --- | --- | --- |
| Ivet Galabova | 06 · Research trajectory | LP Team | 2026-11-30 | 30 distinct records · 29 primary, 1 secondary for project history | 5 |

[practice] [observed] primary · The earliest dated technical credit located here was for LP presolve **and postsolve** in November 2016. The latest personal action verified was a HiGHS merge on **29 November 2026**. An industrial feed model, an unexpectedly effective crash in Clp and a user’s failing binary each gave Galabova a concrete problem to investigate. [Thesis, p. 41][S02] · [2016 slides, p. 40][S03] · [Crash study, §2][S07] · [Issue 3105][S19] · [November 2026 merge][S25]

## Dated decisions and their consequences

| Date | Situation, choice and result | Evidence |
| --- | --- | --- |
| Before the PhD, by 2016 | Galabova studied Computer Science and Mathematics at Edinburgh. She wanted more mathematics while continuing to program. She chose the one-year MSc in Operational Research with Computational Optimization, stayed in the same group for a PhD in linear optimization, and tutored courses there. Her explanation began “I always liked maths more”. The testimony is undated within a school page published in 2025. | [stated] primary · [Student account][S01]. [observed] primary · [2018 team slide, p. 3][S08] dated the PhD start to 2016. |
| Autumn 2016 | As a doctoral student, she joined her prototype presolve to Qi Huangfu’s **serial** dual simplex solver. Julian Hall then reimplemented the Maros–Mitra crash from his Fortran solver EMSOL. Format International’s feed-formulation LP `dcp2` let them time each contribution. Switching presolve on sped up HSOL by 3.64× without crash and 1.97× with crash. A three-year consultancy followed to develop industrial presolve and a basic MIP solver. | [stated] [practice] primary · [Thesis, p. 41, Tables 5.1–5.2][S02]. [observed] primary · Huangfu and Hall already credited her presolve and postsolve on [30 November 2016, slide 40][S03]. |
| 22 May and 10 October 2017 | The SIAM talk with Hall and Huangfu tested the value of starting dual simplex from an advanced basis after presolve and crash. Its abstract described the prevailing judgment that this had seldom been worthwhile. By October, Hall and Galabova were also examining a different start procedure. Forrest’s Idiot crash in Clp sometimes produced an unusually good approximate LP solution. Their Berlin talk put that behaviour alongside the new `h2gmp` solver and its SCIP interface. | [practice] [stated] primary · [SIAM abstract and slide 5][S04] · [Berlin talk][S05]. |
| 16 March 2018 | In the HSOL executable, the branch for presolve with no crash, edge-weight option or time limit called an experiment routine. Galabova changed that branch to call `solvePlainWithPresolve`. The dated diff establishes her individual change in `src/HApp.cpp`. The README in the same revision credited Hall and Galabova jointly for the presolve, crash and advanced-start additions to Huangfu’s original code. | [practice] primary · [Commit 5a7a347][S06]. |
| 24 April 2018 → 23 April 2019 → 30 June 2020 | Galabova and Hall posted their analysis of Forrest’s implementation. It appeared online in 2019 and in the 2020 journal issue. The striking performance of Clp on QAP linearizations and the lack of an analysis prompted the study. They forced the same Clp primal solver to run with and without the crash, and then checked what Clp’s automatic choice would actually do. Google funded the investigation. The OR 2018 team slide also listed Google beside her name in 2018. | [practice] primary · [arXiv:1804.09172][S07] · [Journal dates and DOI 10.1080/10556788.2019.1604702][journal]. [stated] primary · [Thesis, pp. 9–10][S02]. [observed] primary · [OR 2018, slide 3][S08]. |
| 2019 | The ICCOPT Berlin programme listed Galabova herself to speak about sequences of unconstrained quadratic problems for obtaining an approximate LP solution and objective bound. At INFORMS on 21 October, Hall credited her with presolve, shared crash credit with her, and credited model management and interfaces to several people. He reported that HiGHS beat Clp on his **size-reduction measure** on only 2 of 29 LPs. Improving presolve and adding Idiot crash were items on his roadmap. | [observed] primary · [ICCOPT speaker and abstract][S10] · [Hall’s slides 6, 11 and 14][S09]. |
| 2021 | The first tagged HiGHS release, v1.1.1, identified the September 2021 benchmark code. Its `src/presolve/Presolve.cpp` contained postsolve and basis-recovery code under a shared suite author header. The early presentation credit identifies Galabova’s part in developing presolve. The header gives no division of later functions among the named developers. | [practice] primary, team source · [v1.1.1 at 31608db][S11] · [Original division of work][S09]. |
| 2022–18 January 2023 | Her Edinburgh PhD brought the crash analysis, primal and dual postsolve, and solver interfaces into one account. The title page gave **2022**. Edinburgh recorded accession, availability and issue on **18 January 2023**. The archive served the 52-page PDF without login on the research date. The project later dated her employment as HiGHS Integration and Development Manager to 2022. | [practice] primary · [Thesis, title page][S02] · [Archive metadata][era]. [observed] primary · [Project newsletter, p. 2][S12]. |
| 2023–2025 | Galabova and Hall met users at the German OR conference and INFORMS in autumn 2023. The team reported receiving advice about interior-point development. They went on to organise the June 2025 Edinburgh workshop, where 16 representatives of 14 user companies attended. The school reported that the development team had grown from three to six over the preceding year. The Paris JuliaCon programme later listed her keynote on scaling HiGHS across platforms and interfaces. | [observed] primary · [January 2024 newsletter, p. 1][S12] · [2025 workshop report][S14] · [JuliaCon programme][S15]. |

### What the experiments made her keep or drop

- [practice] primary · **Choosing default reductions.** Galabova restricted glop to comparable rules when testing order effects. A zero-cost column-singleton rule reduced eliminations on some models. Its doubleton-equality special case added little to more frequent fixed-column processing, so only the fixed-column change became a default. Other reductions already removed many parallel rows and columns, allowing her to omit dedicated rules for them. [Thesis, pp. 19–24][S02]
- [practice] primary · **Postsolve had to return a usable basis.** In the HSOL snapshot, `HPresolve::postsolve` restored values and basis flags by unwinding changes in reverse order. For a singleton row the primal value was already available, but restoring the old bounds could leave the column dual infeasible. The routine recovered the duals, then optionally tested the optimality (KKT) conditions at that step. This located failures before subsequent undo steps propagated them. The team code corroborates the debugging method Galabova described. [HSOL, `src/HPresolve.cpp` at 5a7a347][hsol-code] · [Thesis, pp. 20–24][S02]
- [practice] primary · **Total time preserved the losses.** Of 74 harder LPs with a one-hour limit, 40 both shrank and solved with presolve on and off. Seventeen had no reductions and 17 failed in at least one run. On the 40, the geometric-mean speedup was 1.67×, yet `neos5251015` went from 40.40 to 337 seconds. Conversely, presolve took nearly 38% of the much faster `sgpf5y6` run. Table 3.1 reported presolve and total time. Tables 3.2–3.4 reported infeasibilities and residuals. [Thesis, pp. 24–29][S02]
- [practice] primary · **A better primal start did not settle the choice of solver.** In the joint crash study, Clp 1.16.10 ran 30 LPs on an i7-6700T with 16 GB RAM. Both runs included Clp presolve. Forcing the crash gave a 1.9× geometric-mean speedup, but slowed `truss`. On ten models the crash improved forced primal simplex by at least 2.5×, yet on five of them ordinary Clp selected dual simplex and was at least as fast on each. On the other five it already used crash and primal simplex. The authors also disclosed replacing an industrial instance, which they called not a public test problem, with a public QAP instance. Hall’s site does offer that industrial instance for download ([note 01, S28](01-publications.md#s28)). [arXiv:1804.09172, §3.2, Table 1, pp. 6–7][S07]
- [stated] [practice] primary · **External callers changed how the team tested the solver.** Galabova traced the redesign to information and operations the original C++ program did not expose. In the 2021 snapshot, the C entry point `Highs_run` called the C++ object’s `run()`. CMake registered C API unit tests and exercised the executable on named models, including `afiro`. The later contribution guide required testing on `latest` before updating `master`. [Thesis, §§5.1–5.2][S02] · [C interface at 31608db][highs-api] · [CMake tests at 31608db][highs-tests] · [Release guide][S21]

## Latest activity · 1 December 2025 through 30 November 2026

| Date | What the record established | Evidence |
| --- | --- | --- |
| 9 December 2025 | Nextmv listed Galabova and Hall as the HiGHS developers for a public Q&A with Pyomo maintainers about adoption and support. The event listing was read. The recording and transcript were **not read**. | [observed] primary, organiser’s programme · [Nextmv][S16]. |
| April–1 June 2026 | The project credited Galabova with build work needed to expose optional solvers to Python users. At that point HiPO and the GPU LP solver were unavailable through Python, and the team identified licensing as one of the build constraints. She and Hall co-organised the 1 June HiGHS workshop alongside JuMP-dev in Edinburgh. | [observed] primary · [April newsletter, p. 2][S17] · [Workshop organisers][S18]. |
| 28 June–1 July 2026 | A user ran the v1.15.0 Apple ARM static binary on `afiro`. It could not start HiPO, whereas two earlier versions could. The user suggested a CMake switch. Galabova took the issue, merged the static-package build fix with tests on 30 June, and closed the report on 1 July with a link to the fix and the intended patch release. The report separates the user’s diagnosis from her release work. | [practice] [stated] primary · [User report and her reply][S19] · [PR 3112][S20]. |
| 16–19 September 2026 | Two presolve records had other authors. GitHub recorded `fwesselm` submitting and merging the Fourier–Motzkin reduction in PR 3255. Simon Spoorendonk alone signed the 19 September preprint *Presolve heuristics in HiGHS: implementation and computational study* (arXiv:2609.22938). Its subject was MIP primal heuristics. Its author list and abstract were read, full text **not read**. | [practice] primary, other authors’ work · [PR 3255][S23] · [arXiv:2609.22938][S24]. |
| 11 November 2026 | Galabova published the team’s HiGHS v1.16.0 release, which included the Fourier–Motzkin work. PyPI also recorded `highspy-extras` 1.16.0, an optional package carrying external libraries used by HiPO. This verified delivery of the Python/HiPO support discussed in April. The package record makes no corresponding claim here for GPU support. | [practice] primary · [Release f3f113d][S22] · [PyPI package][S30]. |
| 27–29 November 2026 | A MIP option named only a rounding heuristic, although disabling the analytic centre also disabled centre-based variable fixing. Galabova explained that “the old name described only part of the effect”. She changed the option in `highs/lp_data/HighsOptions.h`, its use in `highs/mip/HighsMipSolverData.cpp`, and its test in `check/TestMipSolver.cpp`. She requested review and merged it to `latest` on the 29th. | [practice] [stated] primary · [PR 3827 and its rationale][S25] · [Commit ce4e20c][option-diff]. |

## Academic lineage, authorship and timing

- [stated] [observed] primary · Galabova named Julian Hall as her supervisor and Jacek Gondzio as her second supervisor. She credited Gondzio with help on presolve and encouragement to write. Edinburgh listed both advisers. Hall identified Roger Fletcher as the supervisor of his Dundee doctorate in 1992. Galabova described tutoring while she was a doctoral student. [Thesis acknowledgements, p. 4][S02] · [Edinburgh metadata][era] · [Hall’s autobiography][S29] · [Galabova’s student account][S01]
- [observed] [practice] primary · **GitHub identity is strongly established.** The project explicitly linked its build-and-interfaces contact **Ivet** to `galabovaa` in the v1.16.0 contribution guide. The university gave Ivet Galabova the corresponding Integration and Development Manager title. GitHub attributed both the early HSOL change and the November 2026 change to that account. [Project’s direct account link][S21] · [University directory][S13] · [HSOL commit][S06] · [HiGHS commit][option-diff]
- [observed] primary · HiGHS was a team project. Hall, Huangfu, Schork, Galabova, Feldmeier and others had distinct roles. The 2019 slides assigned early presolve to Galabova, crash to Galabova and Hall, the interior-point solver to Schork, and interface work to Feldmeier, Galabova and Vigerske. The 2021 source header also named Leona Gottwald. Advanced-basis start has joint README credit. Individual credit for that entire feature or for current presolve rules exceeds those sources. [Hall, slides 3, 6 and 14][S09] · [HSOL README][hsol-readme] · [HiGHS presolve source][highs-code]
- [inferred] from primary records · She entered LP presolve when established reductions already existed. The distinctive challenge she documented was making their undo steps work in a bounded LP and testing their combined effects. She entered crash analysis about 15 years after Forrest’s implementation appeared in Clp in 2002. The integration appointment and subsequent commits show a widening of responsibility. No dated personal decision to leave LP presolve was located. [Thesis, ch. 3][S02] · [Berlin talk][S05] · [Crash paper, §2][S07] · [Project appointment][S12]

## Contradictions

- [stated] primary / [observed] secondary · **Start date.** Galabova traced the prototype to autumn 2016. A presentation on 30 November of that year already credited the implemented presolve/postsolve to her. The 2025 JuliaCon biography called **2017** the start of the project. The biography supplied no criterion for that date. Both descriptions are retained. [Thesis, p. 41][S02] · [2016 deck, slide 40][S03] · [JuliaCon biography][S15]
- [stated] primary · **Interpretation of the crash changed.** The October 2017 ZIB abstract described the algorithm as a variant of the augmented Lagrangian method. In the paper the same authors limited that analogy to early iterations and described the later behaviour as quadratic penalty. These are dated formulations of their claim. No formal retraction was identified. [ZIB abstract][S05] · [arXiv:1804.09172, §§2–3][S07]
- [stated] primary / [inferred] independent arithmetic check · **A bound in the thesis example.** On p. 20 the displayed constraints are `0 ≤ x+y ≤ 1`, `0 ≤ x ≤ 1`, `−5 ≤ y ≤ 5`. The text deduced `0 ≤ y ≤ 1`. Subtracting the bounds on `x` gives `−1 ≤ y ≤ 1`, and both endpoints are attainable. I checked the feasible points `(1, −1)` and `(0, 1)` with exact arithmetic. The original bounds on `y` are still redundant. The discrepancy concerns the worked example. [Thesis, §3.2.3, p. 20][S02]
- [observed] primary for the published rosters · **Industrial credit.** Two Edinburgh pages dated 22 April 2025 named different teams for the same optimal diet formulation case. The OR group included Galabova with Hall, Ken McKinnon and Andreas Grothey. The school-wide case list named those three alone. Neither page assigned ownership of an algorithm. [OR group roster][S26] · [School-wide roster][S27]

## Gaps

- [observed] primary-record coverage · Exact undergraduate and MSc award dates, a personal prize, and named doctoral students supervised by Galabova were unverified. The 2015 and 2018 best-paper prizes in Hall’s slides were credited to Huangfu and Hall. The Mathematics Genealogy Project search page was inaccessible. The direct Edinburgh supervisor records were available. [Education][S01] · [Adviser record][era] · [Award slide 5][S09]
- [observed] primary-record coverage · The Google entry on the 2018 slide does not give a job title, duration or location. No dated field exit, later move of institution, rejected paper or public retraction was established. The documented negative decisions concern specific rules, test results and release defects. [OR 2018][S08] · [Thesis, §§3.5–3.7][S02] · [Release issue][S19]
- [observed] primary-record coverage · The arXiv mathematics index for the published name form *Galabova, I L* returned only the 2018 preprint. This was a name-specific check. No new Galabova-authored presolve paper was verified in the 12-month window. The thesis tables checked did not give a separate postsolve-only wall time. No independent rerun of either solver benchmark was made. [Author index][S28] · [September 2026 authorship][S24] · [Thesis, Tables 3.1–3.4][S02]

## Differences from the prior

- **Overturned (tentative attribution)** · [observed] primary · The possible association with parallel dual simplex now has a named owner. Huangfu and Hall developed the parallel simplex work. Galabova’s 2016 contribution attached presolve to Huangfu’s serial solver. [2016 slides, pp. 39–40][S03] · [Thesis, p. 41][S02]
- **Deepened** · [practice] primary · The prior expected that rules would interact. A default actually changed when fixed-column processing alone matched the combination with a new singleton special case. The code also shows how a developer could examine optimality during reversal. [Thesis, pp. 22–24][S02] · [HSOL source][hsol-code]
- **Deepened** · [practice] primary · The prior’s proposed on/off comparison now has named losers, denominators and two distinct experiments. The presolve study counted failed and unchanged LPs separately. The crash study compared a forced primal path with the solver’s automatic choice. [Thesis, §3.7][S02] · [Crash study, §3.2][S07]
- **New** · [practice] [observed] primary · An industrial feed LP brought in funding, and an anomalous result from a competitor prompted the crash study. Both precede the later integration role. The user-reported Apple binary failure and the rename of a misleading option document what that role involved. [Thesis, pp. 10, 41][S02] · [Crash study, §2][S07] · [Static-package fix][S20] · [Option change][S25]

## Sources

Each numbered line is one evidence record. A paper’s versions, a thesis and its catalogue, or a code change and its diff are grouped together. Four distinct DOI/arXiv identifiers cover three scholarly works, including the 2026 paper checked for exclusion. The prior snapshot and search-result snippets are outside the source count. Page references to the thesis use its printed numbering.

1. **S01** · *Student experience*, Ivet Galabova’s account in the School of Mathematics MSc profiles, testimony undated, page published 22 April 2025. Primary. [Edinburgh][S01]
2. **S02** · *Presolve, crash and software engineering for HiGHS*, Ivet Galabova, University of Edinburgh PhD, 2022, DOI 10.7488/era/2974, handle 1842/39725. Primary. [Public thesis PDF][S02] · [ERA metadata, 18 January 2023][era]
3. **S03** · *Novel update techniques for the revised simplex method (and their application)*, Qi Huangfu, Julian Hall and collaborators, Edinburgh, 30 November 2016. Primary contemporary collaborator account. [Slides][S03]
4. **S04** · *An open-source high performance dual simplex solver*, Julian Hall, Qi Huangfu and Ivet Galabova, SIAM Conference on Optimization, 22 May 2017. Primary. [Talk abstract][S04] · [Slides][siam-slides]
5. **S05** · *Fast solution of LP problems*, Julian Hall and Ivet Galabova, Zuse Institute Berlin, 10 October 2017. Primary. [Abstract][S05] · [Slides][zib-slides]
6. **S06** · *solvePlainWithPresolve enabled*, `galabovaa`, HSOL 1.0, 16 March 2018. Primary. [`mattmilten/h2gmp` commit and `src/HApp.cpp` diff][S06] · [Dated patch][hsol-patch] · [README][hsol-readme] · [`src/HPresolve.cpp`][hsol-code]
7. **S07** · *A quadratic penalty algorithm for linear programming and its application to linearizations of quadratic assignment problems*, I. L. Galabova and J. A. J. Hall, arXiv:1804.09172, 24 April 2018. Published as *The ‘Idiot’ crash quadratic penalty algorithm for linear programming and its application to linearizations of quadratic assignment problems*, *Optimization Methods and Software* 35(3), 488–501, online 23 April 2019, issue 30 June 2020, DOI 10.1080/10556788.2019.1604702. Primary. [Preprint full text][S07] · [Publication record][journal]
8. **S08** · *HiGHS: A High-Performance Linear Optimizer*, Julian Hall, Qi Huangfu, Ivet Galabova, Lukas Schork and Michael Feldmeier, OR 2018, 12 September 2018. Primary. [Slides][S08]
9. **S09** · *HiGHS: A High-performance Linear Optimizer*, Julian Hall, INFORMS Annual Meeting, 21 October 2019. Primary collaborator account of credits, benchmark and plans. [Slides][S09]
10. **S10** · *Advances in Linear Programming*, ICCOPT Berlin programme committee, 2019. Includes Ivet Galabova’s abstract *Solution of quadratic programming problems for fast approximate solution of linear programming problems*. Primary programme. [Session][S10]
11. **S11** · *HiGHS v1.1.1*, ERGO-Code/HiGHS, benchmark snapshot created 27 September 2021, commit `31608db682ed3e0fddcdbc5bc899e03fec38c324`. Primary team record. [Release][S11] · [`src/presolve/Presolve.cpp`][highs-code] · [`src/interfaces/highs_c_api.cpp`][highs-api] · [`check/CMakeLists.txt`][highs-tests]
12. **S12** · *HiGHS Newsletter 24.0*, HiGHS team, January 2024, pp. 1–2. Primary project account. [Newsletter][S12]
13. **S13** · *People*, University of Edinburgh Optimization and Operational Research group, 22 April 2025. Primary institutional role listing. [Directory][S13]
14. **S14** · *The second HiGHS Workshop*, University of Edinburgh School of Mathematics, 29 July 2025. Primary host report on the 26–27 June event. [Report][S14]
15. **S15** · *HiGHS: The Story So Far*, JuliaCon Local Paris organisers, October 2025. Primary for the programme, counted as secondary for the project origin in the speaker biography. [Keynote and biography][S15]
16. **S16** · *Open source in OR: Q&A with Pyomo and HiGHS*, Nextmv, 9 December 2025. Primary host listing. [Event][S16]
17. **S17** · *HiGHS Newsletter 26.0*, HiGHS team, April 2026, p. 2. Primary project account. [Newsletter][S17]
18. **S18** · *HiGHS Workshop 2026*, Ivet Galabova and Julian Hall, organisers, 1 June 2026. Primary. [Workshop][S18]
19. **S19** · *highs-1.15.0-arm-apple-static-apache hipo features unavailable*, `ollie-bell`, `galabovaa` and other participants, 28 June–1 July 2026. Primary reproduction report and maintainer replies. [ERGO-Code/HiGHS issue 3105][S19]
20. **S20** · *Static packages generation bug fix*, `galabovaa` and reviewers, merged 30 June 2026. Primary. [ERGO-Code/HiGHS PR 3112][S20]
21. **S21** · *Contributing to HiGHS*, ERGO-Code/HiGHS, `CONTRIBUTING.md` at release commit `f3f113d`, 11 November 2026. Primary project identification of its contacts. [Pinned file][S21]
22. **S22** · *v.1.16.0*, ERGO-Code/HiGHS team, released by `galabovaa` on 11 November 2026, commit `f3f113d`. Primary. [Release][S22]
23. **S23** · *Fourier-Motzkin presolve*, `fwesselm` and contributors, opened 2 September and merged 16 September 2026. Primary change record. [ERGO-Code/HiGHS PR 3255][S23]
24. **S24** · *Presolve heuristics in HiGHS: implementation and computational study*, Simon Spoorendonk, 19 September 2026, arXiv:2609.22938. Primary author record and abstract. [arXiv][S24]
25. **S25** · *Rename option to mip_find_analytic_centre*, `galabovaa`, 27–29 November 2026, commit `ce4e20c752588df8bcc9c4bd4c8a555a43a65e8e`, merge `71c03a9`. Primary. [ERGO-Code/HiGHS PR 3827][S25] · [Option, solver and test diff][option-diff]
26. **S26** · *Impact*, University of Edinburgh Optimization and Operational Research group, 22 April 2025. Primary for the group’s published diet-formulation roster. [Group account][S26]
27. **S27** · *Impact cases*, University of Edinburgh School of Mathematics, 22 April 2025. Primary for the school’s published roster for the same case. [School account][S27]
28. **S28** · *Mathematics author listing for Galabova, I L*, arXiv, checked 30 November 2026. Primary index for this exact name form. [Index][S28]
29. **S29** · *J A Julian Hall*, Julian Hall, undated, checked 30 November 2026. Primary autobiographical statement about his doctoral adviser. [Edinburgh homepage][S29]
30. **S30** · *highspy-extras 1.16.0*, HiGHS developers and PyPI, uploaded 11 November 2026. Primary package and provenance record. [PyPI][S30]

[S01]: https://maths.ed.ac.uk/studying-here/msc/or/student-experience
[S02]: https://era.ed.ac.uk/server/api/core/bitstreams/a7ae4781-0250-4104-a47c-92a96eaedf37/content
[era]: https://era.ed.ac.uk/items/2b1d8a95-e422-44a4-b141-2fae99f87330/full
[S03]: https://webhomes.maths.ed.ac.uk/hall/ERGO_301116/ERGO_301116.pdf
[S04]: https://webhomes.maths.ed.ac.uk/hall/SIOPT17/
[siam-slides]: https://webhomes.maths.ed.ac.uk/hall/SIOPT17/SIOPT17.pdf
[S05]: https://webhomes.maths.ed.ac.uk/hall/ZIB17/
[zib-slides]: https://webhomes.maths.ed.ac.uk/hall/ZIB17/ZIB17.pdf
[S06]: https://github.com/mattmilten/h2gmp/commit/5a7a34783638d940a45e44156da370f117e473bf
[hsol-patch]: https://github.com/mattmilten/h2gmp/commit/5a7a34783638d940a45e44156da370f117e473bf.patch
[hsol-readme]: https://raw.githubusercontent.com/mattmilten/h2gmp/5a7a34783638d940a45e44156da370f117e473bf/README.md
[hsol-code]: https://raw.githubusercontent.com/mattmilten/h2gmp/5a7a34783638d940a45e44156da370f117e473bf/src/HPresolve.cpp
[S07]: https://arxiv.org/pdf/1804.09172
[journal]: https://www.research.ed.ac.uk/en/publications/the-idiot-crash-quadratic-penalty-algorithm-for-linear-programmin/
[S08]: https://webhomes.maths.ed.ac.uk/hall/OR18/OR18.pdf
[S09]: https://webhomes.maths.ed.ac.uk/hall/INFORMS-HiGHS19/INFORMS-HiGHS19.pdf
[S10]: https://iccopt2019.berlin/conference_app/schedulesessions/10209.html
[S11]: https://github.com/ERGO-Code/HiGHS/releases/tag/v1.1.1
[highs-code]: https://raw.githubusercontent.com/ERGO-Code/HiGHS/31608db/src/presolve/Presolve.cpp
[highs-api]: https://raw.githubusercontent.com/ERGO-Code/HiGHS/31608db/src/interfaces/highs_c_api.cpp
[highs-tests]: https://raw.githubusercontent.com/ERGO-Code/HiGHS/31608db/check/CMakeLists.txt
[S12]: https://highs.dev/assets/HiGHS_Newsletter_24_0.pdf
[S13]: https://maths.ed.ac.uk/research/data-decisions/optimization-and-operational-research/people
[S14]: https://blogs.ed.ac.uk/mathematics/2025/07/29/the-second-highs-workshop/
[S15]: https://juliacon.org/local/paris2025/keynotes/
[S16]: https://webflow.nextmv.io/videos/open-source-in-or-q-a-with-pyomo-and-highs
[S17]: https://highs.dev/assets/HiGHS_Newsletter_26_0.pdf
[S18]: https://workshop26.highs.dev/
[S19]: https://github.com/ERGO-Code/HiGHS/issues/3105
[S20]: https://github.com/ERGO-Code/HiGHS/pull/3112
[S21]: https://raw.githubusercontent.com/ERGO-Code/HiGHS/f3f113d/CONTRIBUTING.md
[S22]: https://github.com/ERGO-Code/HiGHS/releases/tag/v1.16.0
[S23]: https://github.com/ERGO-Code/HiGHS/pull/3255
[S24]: https://arxiv.org/abs/2609.22938
[S25]: https://github.com/ERGO-Code/HiGHS/pull/3827
[option-diff]: https://github.com/ERGO-Code/HiGHS/commit/ce4e20c752588df8bcc9c4bd4c8a555a43a65e8e
[S26]: https://maths.ed.ac.uk/research/data-decisions/optimization-and-operational-research/impact
[S27]: https://maths.ed.ac.uk/research-innovation/impact-cases
[S28]: https://arxiv.org/search/math?query=Galabova%2C+I+L&searchtype=author
[S29]: https://webhomes.maths.ed.ac.uk/hall/
[S30]: https://pypi.org/project/highspy-extras/1.16.0/
