# NOMAD and the bbopt GitHub organisation — process-evidence notes

Fetched 2026-09-27 via raw.githubusercontent.com (the GitHub web UI / API and gerad.ca / readthedocs were blocked by the egress proxy).
All quotes below are verbatim from the fetched files. Authorship of the user guide is collective (the NOMAD team: Audet, Le Digabel, Rochon Montplaisir, Tribes); individual sentences cannot be attributed to Audet alone.

## 1. NOMAD 4 user guide (source files in bbopt/nomad)

Files: `doc/user_guide/source/{index,Introduction,TricksOfTheTrade,HowToUseNomad,GettingStarted,ReleaseNotes}.rst`
URL pattern: https://raw.githubusercontent.com/bbopt/nomad/master/doc/user_guide/source/Introduction.rst

Verbatim excerpts (Introduction.rst):

- "NOMAD is a software application for simulation-based optimization. [...] NOMAD is at its best when applied to blackbox functions."
- "Such functions are typically the result of expensive computer simulations which have no exploitable property such as derivatives, may be contaminated by noise, may fail to give a result even for feasible points."
- "The *Search* step is crucial in practice because it is so flexible and can improve the performance significantly."
- "Since the *Poll* step is the basis of the convergence analysis, it is the part of the algorithm where most research has been concentrated."
- Commented-out preface still present in the source: "If the optimization problem is convex, or if the functions are smooth and easy to evaluate, or if the number of variables is large, then NOMAD is not the solution that you should use. NOMAD is intended for time-consuming blackbox simulation with a small number of variables. NOMAD is often useful when other optimizers fail."
- Same preface: "Launching twice the simulation from the same input may produce different outputs. These unreliable properties are frequently encountered when dealing with real problems."
- "The development of NOMAD started in 2001, with three versions preceding NOMAD 4."
- Funding: NOMAD 4 "funded by Huawei Canada, Rio Tinto, Hydro-Québec, NSERC [...], InnovÉÉ [...] and IVADO"; NOMAD 3 and NOMAD 1–2 "funded by AFOSR and Exxon Mobil".
- NOMAD 1 and 2 "created and developed by Mark Abramson, Charles Audet, Gilles Couture, and John E. Dennis Jr."
- NOMAD 3 "created and developed by Charles Audet, Sebastien Le Digabel, Christophe Tribes and Viviane Rochon Montplaisir".
- "Some features of NOMAD have been developed under the impulsion of enthusiastic users/developers/interns: [names]".
- "The integration of the Adaptive Direct Search (ADS) algorithm into NOMAD was conducted in collaboration with Youssef Diouane and Théo Denorme." / "The new MadsPIP algorithm was developed in collaboration with Andrea Brilli and Youssef Diouane."
- "Bug reports and suggestions are valuable to us! We are committed to answer to posted requests as quickly as possible."

TricksOfTheTrade.rst:

- "NOMAD has default values for all algorithmic parameters. These values represent a compromise between robustness and performance obtained by developers on sets of problems used for benchmarking."
- Before the table: "The suggestions can be tested one by one or all together." (added 2026-12-22, same file)
- A symptom → suggestion table, e.g. "Difficult constraint — Try PB instead of EB"; "No initial point — Add a LH search"; "Variables of different magnitudes — Change blackbox input scaling / Change Δ0 per variable / Tighten bounds"; "Many variables — Fix some variables / Use PSD-MADS"; "Unsatisfactory solution — Change direction type [...] Change initial point [...] Add a VNS Mads search [...] Try Mads-PIP or ADS algorithms [...] Disable quadratic models"; "Optimization is time consuming — Perform parallel blackbox evaluations"; "Blackbox is not that expensive — Setup maximum wall-clock time".

HowToUseNomad.rst:

- "EB constraints correspond to constraints that need to be always satisfied (*unrelaxable constraints*). The technique used to deal with those is the **Extreme Barrier** approach, consisting in simply rejecting the infeasible points."
- "PB and F constraints correspond to constraints that need to be satisfied only at the solution, and not necessarily at intermediate points (*relaxable constraints*)."
- "There may be another type of constraints, the *hidden constraints*, but these only appear inside the blackbox during an execution [...] (when such a constraint is violated, the evaluation simply fails and the point is not considered)."
- "If the user is not sure about the nature of its constraints, we suggest using the keyword CSTR, which corresponds by default to PB constraints."
- On `BB_INPUT_TYPE`: "Input types t are values in R, B, I. R is for real/continuous variables, B for binary variables, and I for integer variables." and "Categorical variables are supported in NOMAD 4 only through the NomadBBO python interface" (line 118 at tag `v.4.6.0`; added 2026-12-22, same file)
- On `X0`: "If no starting point is indicated, NOMAD considers the best evaluated point from an existing cache file [...] or from an initial *Latin-Hypercube search*" (added 2026-12-22, same file)
- On `DIRECTION_TYPE`: `ORTHO N+1 QUAD` is "OrthoMADS, n+1, with (n+1)th dir = quad model optimization [Default since 4.2]", citing Audet, Ianni, Le Digabel and Tribes (SIAM J. Optim. 2014) (added 2026-12-22, same file)
- EQPB (equality constraints) "Since version 4.6 [...] It is supported in Mads-PB but not very good. [...] With EQPB, Mads-PIP works better than Mads-PB."
- Batch mode: "if your blackbox program crashes, it will not affect NOMAD: The point that caused this crash will simply be tagged as a blackbox failure."

ReleaseNotes.rst:

- "NOMAD 4 is a complete redesign compared with NOMAD 3 [...]" ; RobustMads and StoMads still to be ported from NOMAD 3; "Categorical variables are handled using the CatMads algorithm [...] in the python version of NOMAD 4 called NomadBBO soon available in PyPI." (Read again 2026-12-22: unchanged. PyPI has no package of that name; a beta is on TestPyPI, see the next list.)
- "The performance of NOMAD 4 and 3 are similar when the default parameters of NOMAD 3 are used".

Categorical variables in NOMAD 4: CatMads and NomadBBO (added 2026-12-22; read at tag `v.4.6.0`, release of 2026-08-26, commit 945fa3e; URL pattern https://raw.githubusercontent.com/bbopt/nomad/v.4.6.0/interfaces/NomadBBO/pyproject.toml):

- Sources: `src/Algos/CatMads/` stands beside `Ads` and `DMultiMads`; the comment in `CatMads.hpp` says "Algorithm is only for the NomadBBO interface." The parameter `CATMADS_OPTIMIZATION` (`src/Attribute/runAttributesDefinition.txt`, line 791) is marked "Only for NomadBBO Python interface."; so is `CATADS_OPTIMIZATION` (line 821).
- Interface: `interfaces/NomadBBO/`, version 1.0b5 in `pyproject.toml`, built with the CMake option `BUILD_INTERFACE_PYTHON_CAT` (default OFF; it cannot be combined with `BUILD_INTERFACE_PYTHON`, which builds PyNomad).
- Package: PyPI has none. TestPyPI has wheels from 1.0b0 (2026-08-26) to 1.0b4 (2026-10-14): https://test.pypi.org/project/NomadBBO/. The release page of 4.6.0 says that the interface "will be available soon" from PyPI: https://github.com/bbopt/nomad/releases/tag/v.4.6.0
- Outputs: `python_src/problem_definition.py` allows only `OBJ` and `PB`, so there is no `EB` and no `EQPB`. An exception raised in `evaluate` counts as a failed evaluation (`NomadBBO_src.pyx`), which leaves that way to signal a violated unrelaxable constraint. ⚠ Not at a point of the initial design: there an exception blocks the default categorical poll, as a crash does (see the condition on the start below).
- Algorithm: `MixedOptimizer` sets `quantPollType="ADS"` by default, which turns on `CATADS_OPTIMIZATION`; "MADS" turns on `CATMADS_OPTIMIZATION`. The categorical poll defaults to `QUANTILE` (Wasserstein distances), not to the cross-validated distance of the CatMADS paper's own instance [S121 p. 20].
- Start: points from the user are optional. A Latin-hypercube design completes them, up to 20% of the budget (`NomadBBO_src.pyx`). The rule in lines 560–571: the design has min(⌊0.2 · budget⌋, 35 · (n_quant + ⌈√L⌉)) points, with n_quant the number of real, integer and binary variables and L the number of combinations of categories; without a budget only the second term counts. User points count toward that number, and the design is larger only if the user gives more.
- ⚠ Condition on that start (read in the source at the same tag, not run; on 2026-12-22 the files named here were the same on `master`, and the Python files of beta 1.0b4 kept both checks). The default categorical poll, `QUANTILE`, learns its distances once, from the initial design. In two cases it raises a `RuntimeError` instead of returning directions; what the run does after that error was not tested.
  - A point of the design, drawn or given by the user, was not evaluated successfully (`python_src/optimizers/mixed_optimizer.py`, lines 358–360). The check wants every design point in the table of evaluated points (`python_src/data_managers/data_manager.py`, lines 487–497), and `nomadCySimpleInterface.cpp` adds a point only if its evaluation succeeded (lines 405–409 and 429–433) and no output is infinite (lines 87–92). So one crash is enough, and so is one exception raised for an unrelaxable constraint.
  - Some category of a categorical variable has no finite value of the objective (`mixed_optimizer.py`, lines 413–417) or of a `PB` constraint (lines 429–434). The paper states this case: "The initial DoE must therefore provide at least one valid observation for each category of every categorical variable." (p. 13) It can arise without a crash: a drawn design with fewer points than a variable has categories misses some of them (`python_src/doe.py`, lines 27–34), so without user points the budget has to be at least five times the largest number of categories.
- Ways round that condition (which one to take is this skill's inference):
  - User points `X0s`: a fifth of the budget in points known to run, every category among them, leaves none to be drawn (`NomadBBO_src.pyx`, line 571). At this tag they are numbers only, a category by its index (`python_src/problem_definition.py`, lines 103–111), although Listing 1 of the paper names the category (p. 16). They are evaluated again (`NomadBBO_src.pyx`, line 624), within the budget.
  - `catPollType="EXHAUSTIVE"` uses no distances: it proposes every other combination of categories (`mixed_optimizer.py`, lines 646–647), so it is affordable only when there are few.
  - `catPollType="SURROGATE"` does not make the check either: its Gaussian-process model is fitted to the valid points of the table and needs at least two (`python_src/data_managers/mixed_data_manager.py`, lines 229–236; read, not run). These are the neighbourhoods of Audet et al. 2026 [S157]. On constrained problems the NomadBBO paper finds that this poll with a Bayesian search "generally performs best" and the default configuration "generally performs the worst", with limited differences (arXiv:2609.19333, p. 22).
  - NOMAD 3, with neighbours and a start from the user [S019 pp. 87–89].
- Paper: E. Hallé-Hannan and C. Tribes, *NomadBBO: A direct-search framework for constrained mixed-variable blackbox optimization in Python*, arXiv:2609.19333, 16 September 2026 (not an Audet paper). "NomadBBO is currently distributed as a beta package through TestPyPI. A stable release on PyPI is planned" (pp. 24–25). It "currently focuses on single-objective problems with inequality constraints" (p. 24), assumed relaxable and quantifiable (p. 3). For the theory of CatADS it refers to ADS and CatMADS: "The convergence properties of CatADS therefore follow directly from those of ADS and CatMADS"; "A detailed theoretical analysis is outside the scope of this work." (p. 7)

## 2. bbopt organisation repositories (metadata via GitHub repository search; READMEs via raw.githubusercontent.com)

| Repo | What it shows (README) |
|---|---|
| bbopt/nomad | C++ MADS implementation; C, MATLAB, Python (PyNomad), Java interfaces; batch & library modes; LGPL v3 |
| bbopt/styrene | "blackbox optimization problem offered as a benchmark case for the derivative-free optimization community"; 8 vars scaled to [0;100]; 11 constraints split into "4 unrelaxable and nonquantifiable" and "7 relaxable and quantifiable" per the Le Digabel–Wild taxonomy; truth + static surrogate executables; feasible and infeasible x0; best-known solution credited to named students; cite Audet, Béchard, Le Digabel (JOGO 2008) |
| bbopt/solar | "a solar thermal power plant simulator for blackbox optimization benchmarking"; multiple instances; some stochastic (seed / replications); fidelity parameter ("The execution time increases with the fidelity") |
| bbopt/aircraft_range | supersonic business jet MDO from NASA BLISS TM; "specifically adapted for benchmarking derivative free optimization algorithms"; two variants (fixed-point MDA vs consistency equality constraints); ten initial points; variables scaled to [0,100] |
| bbopt/simplified_wing | MDO problem (Tribes, Dubé, Trépanier, Eng. Optim. 2005) packaged for benchmarking (Jan 2025) |
| bbopt/Micro-PRIAD | v1.0 (August 2026) "stochastic blackbox collection of ten problems [...] simulates an electrical grid to evaluate the cost of a given maintenance strategy" |
| bbopt/Cat-Suite | "60 mixed-variable analytical problems with categorical and quantitative variables for benchmarking. Half of the problems are constrained." Cite Hallé-Hannan, Audet, Diouane, Le Digabel, Tribes, GERAD G-2025 |
| bbopt/CatMADS_prototype | "The current code is a proof of concept. While the code is shared for transparency, it is still under development and not intended for direct reuse at this stage." (quotation completed 2026-12-22; the algorithm is in NOMAD 4 since release 4.6.0, see §1) |
| bbopt/RunnerPost | post-processing tool that "produces text data profiles from existing optimization results"; algo/problem/output selection files; GERAD G-2025-36 |
| bbopt/StoMADS | MATLAB; runs on 40 problems from Argonne's YATSOp collection used in the STARS paper, several noise types and levels |
| bbopt/HyperNOMAD | hyperparameter optimisation of deep networks via NOMAD 3 |
| bbopt/bibtex | shared group bibliography with strict entry pattern; "**NEVER** change a key, even if it is not standard or with the wrong year" |
| bbopt/dfbbo | "Repository for the DF-BBO book of Audet and Hare" |
| Others | sgtelib (surrogate library), DMultiMadsPB/EB, rungekutta, bbob-benchmark ("Blackbox optimization benchmarks using COCO"), Nomad_HPO_Llama-2_With_LoRa, BBPF (Blackbox Power Flow) |
