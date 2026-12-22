# product/ · Per-researcher skills (team-kit products)

English | [中文](README.md)

This folder holds the **per-researcher skills** of the repository's optimization teams (seven teams, listed below). They
are produced and maintained with the team-kit at the repository root (`scripts/` + `references/`; see
[TEAM-KIT.md](../TEAM-KIT.md)). They sit beside `teams/<team>/SKILL.md` (team-level skills distilled from the closed
corpus by DISTILL.md); the two pipelines do not reference each other.

| Folder | Team | Contents | Tier |
|------|------|------|------|
| `dfo-team/` | DFO Team (derivative-free optimization) | Powell, Conn, Scheinberg, Vicente and Audet + `dfo-roundtable` | Deep tier (356 works read in full, 59 in part, 1139 quotes checked verbatim; see `DEEP-READING.md`) |
| `nonlinear-team/` | **NLP Team** (nonlinear programming; the source folder name nonlinear-team is kept) | Curtis, Nocedal, Wright, Ye, Wächter, Gill, Toint, Gould, Fletcher, Nesterov and Robinson (eleven) + `nonlinear-roundtable` (convened by the Nocedal lens) | Mixed tier: Curtis deep (2026-10-10), Nocedal deep (2026-10-17); the other nine at base tier (public-source research, no full-text deep reading) |
| [`lp-team/`](lp-team/README.md) | **LP Team** (linear programming engines) | Qi Huangfu, John J. H. Forrest, Robert E. Bixby, Haihao Lu and Ivet Galabova + `lp-roundtable` | Mixed tier: Haihao Lu deep (2026-12-01); the other four at base tier (public-source research, no full-text deep reading) |
| [`milp-team/`](milp-team/README.md) | **MILP Team** (mixed-integer linear programming: branch-and-cut inside solvers, decomposition, MIP benchmarking) | Ambros M. Gleixner, Marco E. Lübbecke, Tobias Achterberg and Matteo Fischetti, with Forrest and Bixby of the LP Team as guests + `milp-roundtable` | Deep tier (2026-11-28: 343 works read in full, 8 in part, 827 quotes checked verbatim; after Achterberg's increment of 2026-12-04, 349 read in full, 8 in part, 9 recorded talks read, 854 quotes; see `DEEP-READING.md`; the sealed-question validation ran at T1, before the deep reading, and has not been rerun); Achterberg also has a [solver developer playbook](milp-team/tobias-achterberg/references/solver-developer-playbook.md) (2026-12-04); the guests Forrest and Bixby are at the LP Team's base tier · 2026-12-12 added [playbooks and 49 diagnostic entries](milp-team/README.md#use) for Gleixner, Lübbecke and Fischetti, plus a [replay guide and pricing example](milp-team/milp-roundtable/references/replay.md) |
| [`milp-developer-team/`](milp-developer-team/README.md) | **MILP Developer Team** (MIP solver development: what to build into a production solver, how, and how to know it pays) | Edward Rothberg, Gerald Gamrath, Michael Perregaard and Timo Berthold, with Achterberg of the MILP Team as a guest + `milp-developer-roundtable` | Rothberg at the deep tier (2026-12-05: 30 works read in full, 2 in part, 7 talks read, 114 quotes checked verbatim; see `DEEP-READING.md`; T1's sealed-item validation tested the base skill, before the synthesis (T3.6), and was not rerun), with a [solver developer playbook](milp-developer-team/edward-rothberg/references/solver-developer-playbook.md) and a pre-registered blind test that passed all three criteria (mean rubric score on the C and X tasks: 1.61 with the playbook, 1.41 before it, 1.09 without a skill); Gamrath at the deep tier (2026-12-06: 19 works read in full, 7 in part, 62 quotes checked verbatim, his 19 talk records skipped; T1's sealed-item validation tested the base skill and was not rerun), with a [solver developer playbook](milp-developer-team/gerald-gamrath/references/solver-developer-playbook.md) and a pre-registered blind test that passed all three criteria with both judges (mean rubric score on the C and X tasks: 1.19 with the playbook, 1.12 before it, 0.89 without a skill; answerers and judges were Codex gpt-6.2-sol after the Opus quota ran out; judge 2 alone fails the unsupported-specifics criterion). On 2026-12-12 Perregaard and Berthold joined with targeted playbooks covering split cuts, parallel search, primal heuristics and their evaluation. All four members and guest Achterberg are available. The [engineering skill](milp-developer-team/milp-solver-developer/SKILL.md) also works on its own. |
| [`minlp-team/`](minlp-team/README.md) | **MINLP Team** (mixed-integer nonlinear and global optimization) | Grossmann, Leyffer, Sahinidis, Misener, Burer and Dey + `minlp-roundtable` | Mixed tier: Leyffer, Sahinidis, Misener, Burer and Dey deep; Grossmann's deep reading stops at T3.2 (full texts fetched, no cards yet), so he is checked at base tier |
| [`optimization-council/`](optimization-council/README.md) | **Optimization Council** (Bertsimas convenes and leads cross-team discussion among the LP, MILP, NLP, DFO and MINLP teams; the MILP Team was seated on 2026-11-29) | Dimitris Bertsimas (convener; his skill is split into nine domain files: LO, IO, RO, CP, SD, ML, DA, HS, AP) + [`optimization-lead`](optimization-council/optimization-lead/SKILL.md) (front door: he frames a question by domain and stage gate, routes it to the team that owns it, then reviews each team's answer) + `council-roundtable` (cross-team discussion); members of the five teams sit as guest delegations and must be installed together with their teams | Deep tier: Bertsimas (deep reading and nine domain files on 2026-10-29, domain map on 2026-10-31; 413 works read in full, 59 in part, 1125 quotes checked verbatim, plus the public parts of 21 books; see `DEEP-READING.md`); the guest teams keep their own tiers (DFO deep; NLP mixed; MINLP mixed, five deep; MILP deep; LP base). First session record: [`first-session-2026-10-31.md`](optimization-council/first-session-2026-10-31.md) (topic "the price of exactness", ten delegates from four teams; plan v2 awaits your approval at checkpoint 4) |

Each team folder's `README.md`, `DEEP-READING.md` and `team.json` describe the team and list its members;
`python3 scripts/team_status.py product/<team>` recomputes progress and the coverage tables at any time.

**Addressing a team.** When you name a team ("LP Team: …", "MILP Team: …", "NLP team: …", "DFO team: …", "MINLP Team: …"),
the front door `optimization-lead` first asks one question: should Bertsimas lead it (he routes the question, reviews the
answer and writes one answer), or should that team's roundtable take it (the members discuss it and you decide at every
round)? Say "LP roundtable: …" or "nonlinear roundtable: …" to skip the question. The nonlinear roundtable is convened by
the Nocedal lens: it opens the discussion, answers challenges and drafts the plan, and the other members sign off or dissent.

**For solver implementers.** Use [`milp-solver-developer`](milp-developer-team/milp-solver-developer/SKILL.md) for a direct code or run-table review. For example, “This separator improves the root bound but loses a known incumbent. Trace the first bad row and add a regression test.” The [Chinese quick start](milp-developer-team/milp-solver-developer/references/quickstart-zh.md) includes prompts and a measured comparison. See the [developer team guide](milp-developer-team/README.md#use) for commands. Use `milp-developer-roundtable` for a joint design review.

## Sources and provenance

- **Source**: the `product/dfo-team` and `product/nonlinear-team` folders of the AlexanderShi/nvwa-skill repository,
  synced from commit `eb012fa` (same content as `ff2ef35`, 2026-09-28) on 2026-10-09, byte for byte (539 files).
  The folder names match nvwa's, so the `product/...` paths inside the team docs work unchanged in this repository.
  Later changes made here with the team-kit are recorded in `teams/DISTILLATION_LOG.md`: Curtis's deep reading
  (entry (10)), Daniel P. Robinson joining nonlinear-team at base tier (entry (11), 2026-10-17, not from the nvwa sync),
  Nocedal's deep reading (entry (12), 2026-10-17).
- **Distillation method**: team-kit (web research + one paper card per work + an evidence ledger), dated
  `researched: 2026-09-27`. Each researcher's evidence chain is in their
  `references/research/09-evidence-ledger.md`, the paper cards in `references/research/cards/`.
- **Relation to this repository's corpus**: these skills were **not** distilled under the closed-corpus protocol of
  `DISTILL.md`; their factual claims carry no `[DFO-S*]` / `[NLP-R*]` corpus IDs, and their sources are in their own
  ledgers. The team-level skills (`teams/<team>/SKILL.md`) still rest only on the corpus in their folders.
  To bring a researcher into the corpus, write `teams/<team>/researchers/<name>.md` separately under
  `standards/researcher-extraction.md` (so far for Scheinberg and Duchi).

## Installation

Inside this checkout, use the project skill `optimization-researchers`. [Codex](https://developers.openai.com/codex/skills/) reads `.agents/skills/` and [Claude Code](https://code.claude.com/docs/en/skills) reads `.claude/skills/`. To use the research skills in another project, run these commands from the repository root with Python 3.10+ and Git.

```sh
python -X utf8 scripts/skills.py LP GPU
python -X utf8 scripts/skills.py --pack milp-developer-roundtable
python -X utf8 scripts/skills.py --pack milp-developer-roundtable --out ../solver-skills
```

The first command matches both search terms. The second previews the selection. Only the third writes files. Place the exported skill folders side by side in the target project's `.agents/skills/` or `.claude/skills/`, e.g. `.agents/skills/gerald-gamrath/SKILL.md`. You can use the target directory directly as `--out` if it does not exist. The exporter refuses existing directories and leaves global settings alone.

| Pass to `--pack` | Included |
|---|---|
| `michael-powell` or `dfo-team` | One researcher with references, or one closed-corpus skill |
| `milp-solver-developer` | Direct engineering skill, scripts and fixtures |
| `milp-developer-roundtable` | The panel, Rothberg, Gamrath, Perregaard, Berthold and guest Achterberg |
| `optimization-lead` | Lead, council, five delegations with their roundtables and both corpus skills. Append `milp-developer-roundtable` to include the developer panel |
| `all` | All existing research skills, excluding the repository maintenance entry |

Export moves `type` and `researched` into `metadata`, adjusts cross-team links and preserves corpus skills byte for byte. It reads Git-tracked material, scripts and fixtures from the working tree, omitting holdouts, fidelity evaluations, audit records and private folders. Both MILP teams use the same evidence filters as the dedicated ZIP exporter. Shared guests appear once. Unselected handoffs retain repository paths. Run `python -X utf8 tests/test_skills.py` to test packaging and links.

**MILP skills for Codex.** From the repository root run `python scripts/export_milp_skills.py milp-skills.zip` with a new output filename. The script exports both teams, two LP guests and the engineering entry point from the local committed HEAD as 13 sibling folders. Unzip into an empty directory, then copy the desired folders to `~/.agents/skills/`. Preserve local customizations before updating. For direct code and experiment reviews, `milp-solver-developer` also works alone. The exporter adapts metadata and internal links and omits paper full texts, raw transcripts, private directories and evaluation files. Follow repository references for material outside the bundle.

### One command for this machine

```sh
python -X utf8 scripts/skills.py --install all              # or only the names to update
```

It writes to `~/.claude/skills/` (`--to` for another folder). Unlike the bundle above this is the complete copy: paper cards, notes and talk transcripts are all there, only sealed test material and audit records are left out. Links between teams become links between neighbouring folders. Older copies are moved whole to `~/.claude/skills-replaced/<time>/`, never deleted. `python -X utf8 scripts/flywheel.py status` says how many are not the newest.

### Manual installation for Claude Code

Copy a researcher's folder as a whole to `~/.claude/skills/<name>/` (for example
`product/dfo-team/michael-powell/` → `~/.claude/skills/michael-powell/`).

A roundtable skill resolves its members as **sibling folders** (`../<member>/SKILL.md`) first, and only then under
`~/.claude/skills/<name>/`. So either install the whole team folder together, or install the roundtable and its members
side by side under `~/.claude/skills/`. The link from `nonlinear-roundtable` to `dfo-roundtable` is
`../../dfo-team/dfo-roundtable/SKILL.md` and works only inside this repository's layout.

Teams with guests (`guests` in `team.json`: members of another team who sit at this team's roundtable; their skill exists
only once, in their home team, and this team's folder has no folder for them): in this repository the roundtable finds a
guest at `../../<home>/<slug>/SKILL.md`, where the guest's research notes and cards also live. When installing to
`~/.claude/skills/`, copy each guest's folder from the same checkout as well, besides this team's folders
(bash: `cp -r product/<home>/<slug> ~/.claude/skills/`;
PowerShell: `Copy-Item -Recurse product\<home>\<slug> "$HOME\.claude\skills\"`).
If the checkout holds git-ignored full-text PDFs and `txt/`, copy only the files `git ls-files -- <folder>` lists.
Both install blocks of a team README (bash and PowerShell) contain these lines: above each home team's copy line, a
separate comment line `# guest(s) from the <home team title>: …, see product/README.md` points back here; the copy lines
themselves carry no comment. If someone is missing, the roundtable says who and carries on without them.

## Copyrighted material stays out of the repository

Following the kit's rules, the root `.gitignore` ignores PDF/PS/DjVu/EPUB files under `product/**/references/sources/`,
`papers/txt/` and `private/` (except its README). After running download scripts such as
`scripts/acquire_fulltexts.py`, do not `git add -f`.
