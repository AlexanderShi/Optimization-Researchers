# Ivet Galabova — peer critique

| Researcher | Dimension | Research date | Sources consulted | Web searches |
|---|---|---|---|---|
| Ivet Galabova | LP presolve, postsolve, crash starts and solver engineering | 2026-11-30 | 18 primary evidence records | 5 |

The source count treats the crash preprint and the accepted manuscript separately because their numerical results differ. Catalogue pages and permalinks for the same record count once. The four public local source folders held placeholders only. Numerical checks below use the published tables and public logs.

## Attribution

- [stated] [primary] Galabova dated the prototype to autumn 2016. As a PhD researcher, she combined her presolve with Qi Huangfu’s serial dual simplex solver. This enabled Julian Hall to reimplement the Maros–Mitra crash from EMSOL. She reported timings for the combinations on DCP2, an industrial feed-formulation LP. The HSOL 1.0 README credited the presolve, crash and advanced-basis additions jointly to Hall and Galabova. Hall’s 2019 slides credited her specifically with presolve. [Thesis, ch. 5, Tables 5.1–5.2][thesis] · [HSOL README][hsol] · [Hall, slide 11][hall]
- [observed] [primary] The link to **`galabovaa` is strong and explicit**. JuMP’s maintainer roster linked Galabova by name to that account for HiGHS.jl. The PaPILO contributors also linked her name to it, crediting her with the initial dual-postsolve draft. Their upstream revision also credited her work on the KKT checker. Gleixner, Gottwald and Hoen authored the accompanying paper. [JuMP roster][jump] · [PaPILO archive][papilo] · [Pinned contributor record][papilocredit] · [Paper record][papilopaper]
- [observed] [primary] The HiGHS team credited Galabova with ongoing software engineering, Hall with project management, Huangfu with dual simplex, Schork with the LP interior-point solver, Feldmeier with the QP solver and Gottwald with the MIP solver. Later work needs its own attribution. The September 2026 preprint bearing *Presolve heuristics in HiGHS* in its title listed Simon Spoorendonk alone and evaluated MIP primal heuristics. Its abstract and byline were read. Full text not read. [HiGHS project background][team] · [arXiv:2609.22938][spoorendonk]

## Research taste, problem selection and idea generation (layers 1–3)

- [practice] [primary] **A useful rule in another solver lost its place in the default sequence.** Galabova saw a zero-cost singleton column perform well in Glop. Enabling it in HiGHS decreased elimination counts on some LPs. She tried the narrower case of a singleton in a doubleton equality and more frequent removal of fixed and empty columns. Combining them added little over the latter change alone. She retained the fixed-column change and left the singleton and alternative orderings out of the defaults. The v1.1.1 source retains the singleton routine behind an always-false guard. The thesis gives her rationale. The source header credits a team. [Thesis, §§3.2.2, 3.4–3.5][thesis] · [Presolve.cpp, lines 2366–2372][presolve]

## Experiments and result judgment (layers 4–5)

### Presolve time and recovery on the original LP

- [practice] [primary] Galabova compared HiGHS with presolve on and off under a 3,600-second limit. Of 74 Mittelmann and industrial LPs, 40 both reduced and reached optimality in both runs. Seventeen failed in at least one run and another 17 had no reductions. The reported geometric-mean speed-up of **1.67** applies to the 40 paired cases. The shifted geometric-mean times were 111 and 82 seconds, a factor of **1.35**. Six of the 40 printed time pairs favored presolve off. Galabova described three slowdowns as substantial. The rows below give the three largest losses and the largest gain. [Thesis, §3.7, Table 3.1][thesis]

  | LP | Without presolve (s) | Presolve alone (s) | Total with presolve (s) |
  |---|---:|---:|---:|
  | NEOS5251015 | 40.40 | 0.26 | 337.00 |
  | CONT4 | 913.00 | 0.05 | 3440.00 |
  | S250R10 | 218.00 | 0.21 | 317.00 |
  | SGPF5Y6 | 133.00 | 1.12 | 2.97 |

- [stated] [primary] **A postsolve error could first appear several reversals after the choice that caused it.** A restored row could admit several dual assignments. Later reversals or residual scaling could expose an infeasibility. Galabova specified that the implementation must remember which row or column supplied an implied bound. [practice] [primary] She described checking the optimality conditions after each reversal during development. For a singleton row, the tagged code recovered the row dual, recorded the restored state and conditionally called `checkKkt()`. The thesis named RAIL02 and WATSON_1 as cases requiring simplex cleanup after postsolve in the harder collection. [Thesis, §§3.4–3.7][thesis] · [Presolve.cpp, lines 4056–4071][presolve]
- [observed] [primary] **A competing presolver removed more, at a cost to dual recovery.** On 2 July 2024, `sstroemer` posted one Calliope-derived MPS model and the command logs. HiGHS 1.7.1 left 7,137 rows and 4,774 columns. PaPILO 2.2.0 left 1,923 and 986. Its SoPlex run warned that several reductions had to be disabled for dual postsolve. With settings chosen for basis recovery, standalone PaPILO left 5,360 and 3,239. The author measured dimensions only and described dual recovery with the custom settings as an expectation. The gist contains no Galabova reply. [Model, settings and logs][gist]
- [observed] [primary] **A faster HiGHS run could still lose to GLPK.** In August 2025, `infinity77` timed 67 small network-flow LP snapshots through the C APIs on Windows 10, an i7-13850HX and 32 GB RAM. Each mean covered 50 runs after four warmups. GLPK was generally faster on the 16 snapshots selected by a one-millisecond cutoff. After receiving the instances, Hall reported that presolve helped HiGHS on those LPs. Presolve took 39–63% of total time, solving the reduced LP 5–30%, and simplex cleanup after postsolve 17–36%. Hall offered an explanation for GLPK’s timings as a conjecture and deferred further investigation. The phase measurements and reply were Hall’s. [Benchmark and replies, 25–26 August 2025][small]

### Crash starts and the limits of an approximate solution

- [practice] [primary] In 2018 Galabova and Hall examined **John Forrest’s Clp crash**. They modified Clp 1.16.10 to force crash followed by primal simplex and ran the same 30 LPs with primal simplex alone. Both timings included presolve on an i7-6700T with 16 GB RAM. The preprint reported a 1.9 geometric-mean speed-up, but TRUSS took about 20% longer. On five of the ten LPs where crash accelerated primal simplex by at least 2.5 times, Clp’s default dual simplex was at least as fast as the accelerated primal run in every case. On the other five the default already ran crash and primal simplex. The comparison with the default changes what one can infer about the value of a new start procedure. [Preprint, §3.2, pp. 6–7, arXiv:1804.09172][crashpre]
- [practice] [primary] Clp’s class header described a primal output with no dual solution. To obtain a usable optimality interval, Galabova and Hall applied the crash to the dual QAP linearization as well. It reached dual feasibility within Clp’s tolerance, but the lower bounds were “too weak to be of value” (accepted manuscript, p. 14). Their limit-point theorem assumed exact inner minimization. The running code used approximate minimization and stopped after finitely many iterations. In the thesis, Galabova also reported that solving the subproblem exactly with a dedicated bound-constrained QP solver took prohibitively long. [Clp 1.16.10 class header][clp] · [Accepted manuscript, §4.2][crashpub] · [Thesis, §§4.3–4.4][thesis]

## Communication and research organization (layers 6–7)

- [practice] [primary] In March 2018, Galabova changed the HSOL command-line path for presolve without crash from the experiment driver to `solvePlainWithPresolve`. Four days later Matthias Miltenberger extended CTest across default, parallel and presolve settings. [inferred] [primary] His script listed reference objective values, but its pass expression checked output text. It also gave infeasible and unbounded inputs the same expected postsolve status. A passing test under that expression could not establish objective accuracy or distinguish the two outcomes. This is a limit of Miltenberger’s test at that commit. [Galabova’s change to HApp.cpp][happ] · [Miltenberger’s test, lines 4–32 and 53–85][ctest]
- [observed] [primary] In April 2025, `adbuerger` could build HiGHS 1.10.0 but could not link it as SCIP’s LP solver. [practice] [primary] Galabova confirmed the CMake target defect, proposed an installation-prefix workaround and promised a regression test. The reporter tried it and exposed a second failure, an imported target pointing to a missing include directory. Galabova took responsibility for that second defect and directed the reporter to the `latest` branch. On 8 April the reporter confirmed a SCIP build and toy solves. On 9 May she closed the issue and said the fix would enter the next release. The user verified the development branch. The thread does not identify the promised test. [HiGHS issue 2283][cmake]

## Contradictions

- [practice] [primary] **The two crash manuscripts give different NUG20 results.** Both Table 4s use an optimal objective of 2182.00 and describe the default Clp iteration limit. The arXiv version lists a crash objective of **2852.50** after **41.32 s**. The accepted manuscript lists **2183.03** after **14.94 s**. The authors of the preprint explicitly left NUG20’s large error unexplained. The 2022 thesis reproduces the later row. A cause for the change was not identified in the sources read. [arXiv v1, Table 4, p. 14][crashpre] · [Accepted manuscript, Table 4, p. 14][crashpub] · [Thesis, Table 4.4][thesis]
- [observed] [primary] **A closed interface issue contained an unresolved design disagreement.** In 2019 Michael Feldmeier objected that HiGHS mixed execution errors, termination reasons and mathematical model status. Hall first asked to wait for three branches to merge. Galabova posted “Done.” and closed the issue on 11 November. Feldmeier reopened it the same day. Hall defended a single status and closed it again. The GAMS and JuMP contributors `svigerske` and `odow` explained why a time limit or presolve infeasibility leaves callers unsure whether a primal point, dual solution or certificate is available. Hall acknowledged that distinction and deferred separate statuses. His design argument is attributable to him. [HiGHS issue 151, May–November 2019][status]
- [observed] [primary] **A caller withdrew a warm-start complaint.** In March 2026, `MaykThewessen` said parallel simplex ignored a saved basis. Hall tested loading one. The caller then reported that crossover had been off and solver state had been cleared, so their original run had supplied no valid basis. Hall clarified that an available original basis then started simplex directly and bypassed presolve. The caller separately tried passing basis statuses forward by row and column indices. On `25fv47`, this prototype cut iterations from 2,583 to 2,077 but took 1.9 times as long. Hall acknowledged the result. This failed prototype belonged to the caller. Galabova’s thesis concerned recovering a basis in the reverse direction. [HiGHS issue 2913, 17–18 March 2026][warm] · [Thesis, §3.3][thesis]

## Gaps

- [inferred] [primary] No public referee report, author rebuttal, rejection, formal retraction or independent reproduction of the two crash tables was located in this search. The author’s accepted manuscript was available. The publisher’s typeset full text was not read. [Edinburgh publication record][crashrecord] · [arXiv version history][crashid]
- [inferred] [primary] The presolve table gives presolve time and total time. It does not isolate postsolve time or explain the NEOS5251015 slowdown. A rule-level cause, machine configuration for that table and a rerun on the original solver build remain unverified. The later user benchmarks address different LPs and releases. [Thesis, §3.7][thesis] · [2025 timings][small]
- [inferred] [primary] There is no Galabova response in the cited performance comparison threads. The public engineering exchanges support conclusions about particular code changes and interface decisions. They provide no evidence about private supervision or editorial advice. [2024 model comparison][gist] · [2025 discussion][small] · [2026 basis report][warm]

## Differences from the prior

- **Deepened** [practice] [primary] The prior anticipated timing reductions. The actual decision included a rule that reduced fewer objects when enabled, a narrower variant tested in combination, and a different update kept in the default solver. [Thesis, §3.5][thesis] · [Historical guard in Presolve.cpp][presolve]
- **Deepened** [practice] [primary] The prior expected recovery of an eliminated primal variable. Galabova documented an additional choice for a doubleton equality. When either column could be basic, postsolve tried the eliminated column first and switched to the retained column if the assignment was infeasible. A correct primal substitution alone did not settle the choice of basis. [Thesis, §3.3, pp. 20–22][thesis]
- **New** [practice] [primary] The prior omitted the crash investigation. The unsuccessful dual-bound experiment and the version-dependent NUG20 result establish limits on treating an approximate point as an LP solution. [Accepted manuscript, §4.2][crashpub] · [Preprint, Table 4][crashpre]
- **New** [observed] [primary] A user compared HiGHS with another presolver whose maintainers explicitly credited Galabova with early dual-postsolve work. The comparison therefore bears on two implementations with some shared contributor history. [PaPILO credits][papilocredit] · [User comparison][gist]

## Sources

- S01. *Presolve, crash and software engineering for HiGHS*, Ivet Galabova, University of Edinburgh PhD, title page 2022, repository issue date 18 January 2023, DOI 10.7488/era/2974. Primary. [Public thesis PDF][thesis] · [Archive record and advisors](https://era.ed.ac.uk/items/2b1d8a95-e422-44a4-b141-2fae99f87330/full)
- S02. *HSOL 1.0* README and `src/HApp.cpp` change at `5a7a347`, HSOL developers and commit author `galabovaa`, 16 March 2018. Primary. [Pinned README][hsol] · [Commit and diff][happ]
- S03. *HiGHS: a high-performance linear optimizer — Turning gradware into software*, Julian Hall, 27 June 2019, slide 11. Primary. [Talk slides][hall]
- S04. *Extend ctest to include more instances and settings*, Matthias Miltenberger, 20 March 2018, `mattmilten/h2gmp`, `check/CMakeLists.txt`, commit `ccbcccdf`. Primary. [Test definition][ctest] · [Commit](https://github.com/mattmilten/h2gmp/commit/ccbcccdf965c53b6c8504578f42c0356fe417607)
- S05. *HiGHS v1.1.1*, `src/presolve/Presolve.cpp`, HiGHS developers, 2008–2021 file header, release commit `31608db6`. Primary. [Pinned source][presolve] · [Release tag](https://github.com/ERGO-Code/HiGHS/releases/tag/v1.1.1)
- S06. *Clp 1.16.10*, `Clp/src/Idiot.hpp`, COIN-OR Clp, release commit `ad689598`, 12 February 2016. Primary. [Pinned class documentation][clp]
- S07. *A quadratic penalty algorithm for linear programming and its application to linearizations of quadratic assignment problems*, I. L. Galabova and J. A. J. Hall, 24 April 2018, arXiv:1804.09172v1. Primary. [Preprint][crashpre] · [Submission record][crashid]
- S08. *The ‘Idiot’ crash quadratic penalty algorithm for linear programming and its application to linearizations of quadratic assignment problems*, I. L. Galabova and J. A. J. Hall, online 23 April 2019, *Optimization Methods and Software* 35(3), 488–501, 2020, DOI 10.1080/10556788.2019.1604702. Primary. [Accepted manuscript][crashpub] · [Bibliographic record][crashrecord]
- S09. *PaPILO* software and research archive, A. Gleixner, L. Gottwald and A. Hoen, archive citation year 2022, DOI 10.1287/ijoc.2022.0171.cd. Primary. [Archived credits][papilo] · [Linked upstream README at ca33f612][papilocredit]
- S10. *PaPILO: A Parallel Presolving Library for Integer and Linear Optimization with Multiprecision Support*, Ambros Gleixner, Leona Gottwald and Alexander Hoen, *INFORMS Journal on Computing*, online 12 June 2023, DOI 10.1287/ijoc.2022.0171. Primary for the byline. Paper body not read. [Publisher record][papilopaper]
- S11. *Repository Maintainers*, JuMP project, undated, consulted 30 November 2026. Primary for its maintainer assignments. [Maintainer roster][jump]
- S12. *HiGHS vs. PaPILO test model*, `sstroemer`, 2 July 2024. Primary user experiment. [Model, logs and commands][gist]
- S13. *“Benchmarks” on small models*, `infinity77`, with replies from Julian Hall and `odow`, 25–26 August 2025. Primary user experiment and maintainer analysis. [HiGHS discussion 2516][small]
- S14. *Document basis warm-start behavior: PAMI ignores readBasis(), presolve invalidates basis*, `MaykThewessen` and Julian Hall, March 2026. Primary report, withdrawal and follow-up prototype. [HiGHS issue 2913][warm]
- S15. *Make Status enums clearer*, Michael Feldmeier, Galabova, Hall, `svigerske` and `odow`, May–November 2019. Primary design discussion. [HiGHS issue 151][status]
- S16. *CMake Error when trying to linstall HiGHS as LP solver in SCIP*, `adbuerger`, Hall and Galabova, 7 April–9 May 2025. Primary bug report, replies and user retest. [HiGHS issue 2283][cmake]
- S17. *HiGHS — Background and HiGHS team*, HiGHS project, undated, consulted 30 November 2026. Primary project credits. [Project site][team]
- S18. *Presolve heuristics in HiGHS: implementation and computational study*, Simon Spoorendonk, 19 September 2026, arXiv:2609.22938. Primary for authorship and scope. [Preprint record and abstract][spoorendonk]

[thesis]: https://era.ed.ac.uk/server/api/core/bitstreams/a7ae4781-0250-4104-a47c-92a96eaedf37/content
[hsol]: https://raw.githubusercontent.com/mattmilten/h2gmp/5a7a34783638d940a45e44156da370f117e473bf/README.md
[happ]: https://github.com/mattmilten/h2gmp/commit/5a7a34783638d940a45e44156da370f117e473bf
[hall]: https://webhomes.maths.ed.ac.uk/hall/NA19/NA19.pdf#page=11
[ctest]: https://raw.githubusercontent.com/mattmilten/h2gmp/ccbcccdf965c53b6c8504578f42c0356fe417607/check/CMakeLists.txt
[presolve]: https://raw.githubusercontent.com/ERGO-Code/HiGHS/31608db682ed3e0fddcdbc5bc899e03fec38c324/src/presolve/Presolve.cpp
[clp]: https://raw.githubusercontent.com/coin-or/Clp/ad6895981c66c50d73eab39917ac705179585fd0/Clp/src/Idiot.hpp
[crashpre]: https://arxiv.org/pdf/1804.09172
[crashid]: https://arxiv.org/abs/1804.09172
[crashpub]: https://www.pure.ed.ac.uk/ws/files/82448636/ERGO_18_009.pdf
[crashrecord]: https://www.research.ed.ac.uk/en/publications/the-idiot-crash-quadratic-penalty-algorithm-for-linear-programmin/
[papilo]: https://github.com/INFORMSJoC/2022.0171#contributors
[papilocredit]: https://raw.githubusercontent.com/scipopt/papilo/ca33f61281e6f3f96d2bf115b0008c279e19bfd7/README.md
[papilopaper]: https://doi.org/10.1287/ijoc.2022.0171
[jump]: https://jump.dev/pages/maintainers/
[gist]: https://gist.github.com/sstroemer/3aa5c943b4a14ae499efe44bb37da13c
[small]: https://github.com/ERGO-Code/HiGHS/discussions/2516
[warm]: https://github.com/ERGO-Code/HiGHS/issues/2913
[status]: https://github.com/ERGO-Code/HiGHS/issues/151
[cmake]: https://github.com/ERGO-Code/HiGHS/issues/2283
[team]: https://highs.dev/
[spoorendonk]: https://arxiv.org/abs/2609.22938
