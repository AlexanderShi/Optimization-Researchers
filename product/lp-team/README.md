# LP Team · Personal Research Advisors

Research-craft skills distilled from the public work of Qi Huangfu, John J. H. Forrest, Robert E. Bixby, Haihao Lu and Ivet Galabova, plus a roundtable that brings their methods to your LP.

The team builds and benchmarks sparse revised simplex, first-order LP on CPUs and GPUs, and presolve and postsolve on production models, while barrier internals and general crossover call for specialists and Forrest and Bixby take MIP design and release comparisons to the MILP Team as guests. [Outside the Team](lp-roundtable/SKILL.md#outside-the-team) · [MILP Team](../milp-team/README.md)

<details>
<summary>Full field description</summary>

Field: linear programming solver engineering, centred on the revised simplex method and above all the dual revised simplex method (pricing and CHUZR, bound-flipping ratio tests, dual steepest edge, sparse LU factorization and its updates, hyper-sparsity, parallel simplex), together with the primal simplex, start bases and crash, sifting, and the measurement of production LP codes on real models, as built into research and production LP solvers; the MIP work of two members (John J. H. Forrest: Cbc and earlier MIP codes; Robert E. Bixby: CPLEX and Gurobi MIP progress measurement) is seated in the MILP Team (product/milp-team, where they sit as guests from lp-team) and is not this team's centre; first-order LP (PDHG-type methods such as PDLP and cuPDLP, on CPUs and GPUs: restarts, preconditioning, step sizes, termination at a stated accuracy, and their benchmarking against simplex and barrier) is the centre of Haihao Lu's work, and LP presolve and postsolve, crash and the software engineering of an open-source LP solver (HiGHS) of Ivet Galabova's; interior-point / barrier and crossover internals are not the centre of any member's work.

</details>

## The Team

| Member | Lens · known for | Status |
|--------|------------------|--------|
| [Qi Huangfu](qi-huangfu/SKILL.md) | Judge changes inside a competitive sparse dual simplex solver. When a weaker pivot rule enables parallel work, measure and cap its serial cost.<br>Huangfu wrote hsol, which became the simplex core of HiGHS. With J. A. J. Hall he developed PAMI for parallel work across pivots, SIP for work within a pivot, and three basis-update variants. [hsol](https://raw.githubusercontent.com/mattmilten/h2gmp/d1472d1/README.md) · [HiGHS](https://github.com/ERGO-Code/HiGHS) · [Parallel simplex](https://webhomes.maths.ed.ac.uk/hall/HuHa13/) · [Basis updates](https://www.research.ed.ac.uk/en/publications/novel-update-techniques-for-the-revised-simplex-method/) | In progress · T1 base skill |
| [John J. H. Forrest](john-j-h-forrest/SKILL.md) | Choose simplex and branch-and-cut defaults from model statistics. Start cheaply, finish to tolerance and diagnose the failing instance.<br>Forrest coauthored the Forrest–Tomlin basis update and Forrest–Goldfarb steepest-edge pricing. He wrote the Clp simplex core, Abc/Aboca and CoinFactorization, and co-developed Cbc. [Basis update](https://link.springer.com/article/10.1007/BF01584548) · [Steepest-edge pricing](https://link.springer.com/article/10.1007/BF01581089) · [Clp](https://raw.githubusercontent.com/coin-or/Clp/874465237db8/src/ClpSimplex.hpp) · [Abc](https://raw.githubusercontent.com/coin-or/Clp/874465237db8/src/AbcSimplex.hpp) · [CoinFactorization](https://raw.githubusercontent.com/coin-or/CoinUtils/231b801/src/CoinFactorization.hpp) · [Cbc](https://github.com/coin-or/Cbc) | In progress · T1 base skill |
| [Robert E. Bixby](robert-e-bixby/SKILL.md) | Start with a failing customer model. Measure gains and losses across real models.<br>Bixby wrote the original CPLEX simplex code and co-founded CPLEX Optimization and Gurobi. He benchmarked LP and CPLEX MIP releases and reported the Gurobi team’s release measurements. His technical work at Gurobi was testing. [Optima interview, pp. 3–5](https://mathopt.zib.de/Optima-Issues/optima101.pdf) · [Founder biography](https://www.gurobi.com/resources/webinar-events/ask-the-experts-geek-out-on-mip-with-gurobis-rd-leaders) · [LP benchmarks](https://pubsonline.informs.org/doi/10.1287/opre.50.1.3.17780) · [MIP release measurements, pp. 116, 118](https://ems.press/content/book-chapter-files/27357?nt=1) | In progress · T1 base skill |
| [Haihao Lu](haihao-lu/SKILL.md) | Find the full LP’s bottleneck and time delivery of a validated point, basis or ray. [inferred]<br>Lu supplied the initial PDLP code and, with Brendan O’Donoghue, proposed using primal-dual hybrid gradient (PDHG) as its base algorithm. He coauthored cuPDLP.jl with Jinwen Yang, cuPDLP-C with Cardinal Operations and university collaborators, and cuPDLPx with Zedong Peng and Yang. [PDLP contributions](https://arxiv.org/html/2501.07018v2) · [cuPDLP.jl](https://arxiv.org/html/2311.12180v4) · [cuPDLP-C](https://arxiv.org/html/2312.14832v2) · [cuPDLPx](https://arxiv.org/html/2507.14051v4) [haihao-lu card D041 p. 19] [haihao-lu card D032 p. 1] [haihao-lu card H015 p. 1] [haihao-lu card H009 p. 1] | T3.6 synthesized · deep reading ready |
| [Ivet Galabova](ivet-galabova/SKILL.md) | Trace a reduction or start back to the primal, dual and basis information the caller needs. Time the complete route against their usual solver.<br>Galabova developed early LP presolve and postsolve for HiGHS, analysed Forrest’s Clp crash with Julian Hall, and helped test the binaries shipped with HiGHS. [Edinburgh thesis](https://era.ed.ac.uk/items/2b1d8a95-e422-44a4-b141-2fae99f87330/full) · [Galabova–Hall crash study](https://www.research.ed.ac.uk/en/publications/the-idiot-crash-quadratic-penalty-algorithm-for-linear-programmin/) · [Binary tests](https://github.com/ERGO-Code/HiGHS/pull/3112) | In progress · T1 base skill |
| [lp-roundtable](lp-roundtable/SKILL.md) | Seats the members whose methods fit the problem and returns a plan with their sign-offs and dissents. | roundtable |

Each lens is the opening line of the member’s Roundtable Card. On 30 November 2026, `python scripts/team_status.py product/lp-team` reported notes 01–06 complete and 12/12 member checks passed for all five. Student mode is disabled for every member. [Team status script](../../scripts/team_status.py) · [Team manifest](team.json)

## Install (Claude Code)

From the repository root, install the tracked files for all five members and the roundtable as sibling skills. Both commands copy tracked files from your working tree. [Claude Code skill locations](https://code.claude.com/docs/en/skills)

```bash
(
  set -e -o pipefail
  cd product/lp-team
  git ls-files -z -- qi-huangfu john-j-h-forrest robert-e-bixby haihao-lu ivet-galabova lp-roundtable |
    while IFS= read -r -d '' file; do
      if [[ $file =~ /references/sources/private/(.*)$ && ${BASH_REMATCH[1]} != README.md ]]; then
        continue
      fi
      target="$HOME/.claude/skills/$file"
      mkdir -p "${target%/*}"
      cp "./$file" "$target"
    done
)
```

```powershell
$teamDir = (Resolve-Path -LiteralPath 'product/lp-team').Path
$skillsDir = Join-Path $HOME '.claude\skills'
$folders = 'qi-huangfu', 'john-j-h-forrest', 'robert-e-bixby', 'haihao-lu', 'ivet-galabova', 'lp-roundtable'
$files = git -C $teamDir -c core.quotepath=false ls-files -- $folders
if ($LASTEXITCODE -ne 0) { throw 'Git could not list the tracked skill files.' }
foreach ($file in $files) {
    if ($file -match '/references/sources/private/(.*)$' -and $Matches[1] -cne 'README.md') { continue }
    $target = Join-Path $skillsDir $file
    [IO.Directory]::CreateDirectory((Split-Path -Parent $target)) | Out-Null
    Copy-Item -LiteralPath (Join-Path $teamDir $file) -Destination $target -Force -ErrorAction Stop
}
```

Start a new Claude Code session to use the installed skills.

## Use

```text
> LP roundtable: Of our 600 crew-pairing LPs, 40 hit the ten-minute dual simplex limit. A GPU solver returns points in four minutes, but the next re-solve rejects two recovered bases.
  One engineer has three weeks, 16 CPU cores and one 24 GB GPU. What should we test to deliver a reusable basis in ten minutes with primal and dual infeasibilities below 1e-7 on the original LP?
```

For a member discussion, invoke `LP roundtable` directly or choose the roundtable when the Optimization Council prompts you after `LP Team: …`. If you choose the Bertsimas-led route, the lead can call on any of the five members, including Lu for first-order LP and Galabova for presolve and postsolve. [Optimization Lead routing table](../optimization-council/optimization-lead/SKILL.md)

You chair the discussion. The moderator normally seats two leads and a challenger. Each seat runs as a separate agent that reads its member skill. Budget one call per participating member per turn. The moderator announces the count before seating more than three and labels the single-model simulation when the runtime lacks subagents.

| Checkpoint | You see | You can |
|---|---|---|
| 1 · Card and seats | The Problem Card, proposed seats, reasons and controls | Correct the card, change seats, answer up to two questions or accept with `go`. |
| 2 · After openings | Each position, first experiment and risk, with any agreement and up to three numbered disagreements | Answer questions, ask a seated member or request `plan`. With one seat, no disagreement or `quick` mode, `go` drafts the plan. Otherwise it pursues disagreement 1. |
| 3 · After each round | Both replies, their deciding tests and what changed | Ask a member, choose another disagreement, add a seat, run another `round` or request `plan`. After three rounds on one point, the moderator recommends running the test. |
| 4 · Draft plan | The draft with every seated member’s sign-off or conditional dissent | `approve`, request edits or reopen with `round`. Approval is required even on `autopilot`. |

**Controls**

| Say | Effect |
|---|---|
| `go` | Accept the default |
| `@<Surname> …` | Ask that member only |
| `@all …` | Ask everyone in parallel |
| `add <Surname>` / `drop <Surname>` | Change seats |
| `pursue 2` | Choose disagreement 2 |
| `round` | Cross-examine again |
| `plan` | Draft now |
| `autopilot` | Continue to checkpoint 4 |
| `stop` | End and keep the transcript |

The moderator relays other input to all seated members on the next turn. After approval, the moderator offers to save the discussion record and full transcript as Markdown and writes the file if you agree.

**Other modes and individual lenses**

```text
> LP roundtable, quick: Which stage should we profile first under the ten-minute limit?
> LP roundtable, debate Huangfu vs Forrest: Should our simplex comparison match presolve and crash settings or use each release’s defaults?
> Use the Huangfu lens on these one-core and eight-core pivot traces. Why did the parallel run need more pivots?
> Use the Forrest lens on this MPS file and solver log. Why does switching off scaling change the solve status?
> Use the Bixby lens on our release benchmark table. Which model families account for the regressions?
> Use the Lu lens on these CPU and GPU logs. When does each solve first meet our feasibility and gap targets?
> Use the Galabova lens on this postsolve trace and basis file. Which reversal first leaves a basic variable outside its bounds?
```

`quick` seats one or two members and skips cross-examination unless requested. `debate` seats the named pair. `solo Lu` hands off to one member. Use `exit` or `end roundtable` to return to normal mode.

**Technique catalogs.** Lu’s skill links to his catalog of proof devices, design moves, experiment and evaluation protocols, and writing moves. Entries point to the paper cards and pages. Huangfu, Forrest, Bixby and Galabova are at T1 base skill, with catalogs pending deep reading. [Lu’s technique catalog](haihao-lu/references/technique-catalog.md)

```text
> Use the Lu lens and its proof-device catalog to check where this local error bound applies.
> Use the Lu lens and its experiment protocols to compare these solver runs at a common tolerance.
```

## Resources

Every member folder includes `SKILL.md`, the base research notes 01–06 in `references/research/`, and a public-source tracker at `references/sources/RESOURCES.md`.

Lu’s member folder also contains these deep-reading resources.

```text
haihao-lu/
└── references/
    ├── technique-catalog.md
    ├── research/
    │   ├── cards/
    │   │   ├── <batch>.md
    │   │   └── <batch>.digest.json
    │   ├── 07-paper-cards.md
    │   ├── 08-deep-reading-synthesis.md
    │   └── 09-evidence-ledger.md
    └── sources/
        ├── publications/
        │   ├── works.json
        │   └── scholar.md
        └── papers/
            ├── INDEX.md
            ├── abstracts.json
            ├── *.pdf                 # git-ignored
            └── txt/                  # extracted text, git-ignored
```

[Publication audit](haihao-lu/references/sources/publications/scholar.md) · [Full-text index](haihao-lu/references/sources/papers/INDEX.md) · [Card index](haihao-lu/references/research/07-paper-cards.md) · [Deep-reading synthesis](haihao-lu/references/research/08-deep-reading-synthesis.md) · [Evidence ledger](haihao-lu/references/research/09-evidence-ledger.md)

To add a public source, put it in the corresponding member folder and record where it was used in that member’s `RESOURCES.md`. If it changes a method, update the research note and `SKILL.md`. The team manifest and kit describe how to add a member or start the deep tier. [Team manifest](team.json) · [Research-team playbook](../../references/research-team-playbook.md)

## Honest Boundary

- The lenses simulate methods drawn from public work. Only the researchers can speak for their own views.
- The team began with base-tier research in October and November 2026. Lu’s indexed corpus was read in full or in part as of 2026-12-01. Huangfu, Forrest, Bixby and Galabova are in progress at T1 base skill. [Deep-reading record](DEEP-READING.md)

| Researcher | Works indexed | Read in full / in part | Abstract or metadata only (incl. unreadable) | Skipped (not the author's, or not research) |
|---|---|---|---|---|
| Huangfu | 0 | 0 / 0 | 0 | 0 |
| Forrest | 0 | 0 / 0 | 0 | 0 |
| Bixby | 0 | 0 / 0 | 0 | 0 |
| Lu | 65 | 58 / 7 | 0 | 0 |
| Galabova | 0 | 0 / 0 | 0 | 0 |

Google Scholar’s HTTP 429 robot check prevented reading Lu’s profile. Coverage reflects the audited fallback bibliography. Lu’s dissertation was carded in full, and coverage of book material is not recorded. Each skill’s Honest Boundary lists its gaps, and `RESOURCES.md` marks unverified leads. [haihao-lu card H022 pp. 17–191, 193–211] [Publication audit](haihao-lu/references/sources/publications/scholar.md)

- Treat each recommendation as a hypothesis to test on your LP.
