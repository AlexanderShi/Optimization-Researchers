<!-- Team README from references/team-templates/team-README.md: scaffold by scripts/new_team.py (T0), 2026-12-04; team layer by
     scripts/workflows/team-layer.js (T2, deep tier planned), 2026-12-04: lens and status column for Rothberg and the guest
     Achterberg, the scope line, the Use examples, the install sentence for the guest's folder, and the research basis while
     Rothberg's deep reading is in progress. Gamrath, Perregaard and Berthold have no SKILL.md yet: their lens cells wait for
     team-base-skills.js (T1) and a rerun of team-layer.js (T2).
     T3.8: scripts/workflows/team-integrate.js adds the technique-catalog paragraph and the five-column coverage summary,
           pasted unchanged from python3 scripts/team_status.py <team dir> --coverage --short. The script sums it from
           the full --coverage table, which goes unchanged into DEEP-READING.md, so the two always agree.
     No TODO item may remain after T3.8 (deep tier). Open work: grep -n "TODO" README.md. See product/dfo-team for a worked example (README.md). -->

# MILP Developer Team · Personal Research Advisors

Research-craft skills distilled from the public work of Edward Rothberg, Gerald Gamrath, Michael Perregaard, Timo Berthold, with guest Tobias Achterberg from the MILP Team (the skill lives in that team's folder), plus a roundtable skill that convenes them on your problem.

Field: industrial MILP solver development: how the commercial and open MIP solvers that ship today (Gurobi, CPLEX, FICO Xpress, COPT, SCIP) are engineered and made faster release by release: presolve and probing, cutting planes and cut selection, branching, primal heuristics, conflict analysis, symmetry handling, parallel and deterministic search, LP re-solves, warm starts and numerics inside the tree, and the performance testing on customer and public model sets that decides what ships as a default. The team's question is what to build into a MIP solver, how to build it, and how to know it pays. Research craft about MILP solver research (benchmark design for papers, exact rational solving, decomposition and branch-and-price) is the MILP Team's (milp-team); LP engine internals belong to lp-team; mixed-integer nonlinear and global optimization to minlp-team.

This selection follows the industrial solver-development tradition, the developers who build, measure and ship components inside general-purpose MIP solvers and decide their defaults on customer and public model sets, while exact rational MIP and certificates, decomposition and branch-and-price, and benchmark design for research papers (the [MILP Team](../milp-team/README.md), the guest's home team), LP engine internals (the [LP Team](../lp-team/README.md)), mixed-integer nonlinear and global optimization (the [MINLP Team](../minlp-team/README.md)) and machine learning for MIP have no voice of their own here; the roundtable's "Outside the Team" section says where to go instead and which seats partly cover these gaps.

## The Team

| Member | Lens · known for | Status |
|--------|------------------|--------|
| [Edward Rothberg](edward-rothberg/SKILL.md) | **Lens:** Bound the payoff before building; then beat what the user can already run, at equal accuracy on current hardware, on a set chosen for the question, inside the general solver.<br>**Known for:** co-founder of [Gurobi](https://www.gurobi.com/) (2008), its CEO 2015–2022 and, since January 2023, Chairman of the Board and Chief Scientist ([press release](https://www.gurobi.com/company/newsroom/gurobi-appoints-duke-perrucci-as-chief-executive-officer)); at CPLEX from 1997 and senior director of CPLEX R&D 1998–2005 (by his INFORMS profile; other accounts differ), with the CPLEX 6.5 MIP rebuild under his R&D lead, described in [*MIP: Theory and Practice — Closing the Gap*](https://doi.org/10.1007/978-0-387-35514-6_2) (2000, with Bixby, Fenelon, Gu and Wunderling); [RINS](https://doi.org/10.1007/s10107-004-0518-7) (with Danna and Le Pape, 2005) and [solution polishing](https://doi.org/10.1287/ijoc.1060.0189) (2007; [US 8,924,341 B2](https://patents.google.com/patent/US8924341B2/en); [INFORMS Test of Time Paper Award](https://www.gurobi.com/company/newsroom/gurobi-s-research-leadership-recognized-across-leading-scientific-organizations), 2026), both using the MIP solver as its own subroutine; the NoRel heuristic, by Achterberg's account his idea and first implementation; co-author of the five-author [presolve study](https://doi.org/10.1287/ijoc.2018.0857) (2020); earlier, sparse Cholesky factorization for caches and multiprocessors ([Stanford PhD 1992](https://www.osti.gov/biblio/6363278), Anoop Gupta's group). Since 2025, five sole-author papers on PDHG in LP and MIP (arXiv [2510.24429](https://arxiv.org/abs/2510.24429), [2511.13894](https://arxiv.org/abs/2511.13894), [2603.03150](https://arxiv.org/abs/2603.03150), [2604.16192](https://arxiv.org/abs/2604.16192), [2607.14483](https://arxiv.org/abs/2607.14483)); Gurobi 14.0 lists a concurrent crossover and a PDHG-based MIP heuristic, the subjects of two of them ([release](https://www.gurobi.com/company/newsroom/gurobi-releases-version-14.0-with-major-performance-advances-to-expand-what%E2%80%99s-possible-with-optimization)). | T3.5 carded (base skill 12/12) · deep reading in progress, synthesis (T3.6) next |
| [Gerald Gamrath](gerald-gamrath/SKILL.md) | lens: [TODO: team-base-skills.js (T1), then a rerun of team-layer.js (T2)] | T0 scaffold · no skill yet |
| [Michael Perregaard](michael-perregaard/SKILL.md) | lens: [TODO: team-base-skills.js (T1), then a rerun of team-layer.js (T2)] | T0 scaffold · no skill yet |
| [Timo Berthold](timo-berthold/SKILL.md) | lens: [TODO: team-base-skills.js (T1), then a rerun of team-layer.js (T2)] | T0 scaffold · no skill yet |
| [Tobias Achterberg](../milp-team/tobias-achterberg/SKILL.md) | **Lens (for solver development):** Does the component make the full default faster in total time on a broad, rule-selected library, and stay silent and cheap outside its class?<br>**Known for:** the original author of SCIP, which he wrote alone from October 2002 as his doctoral work at ZIB ([*Math. Program. Comput.* 2009](https://doi.org/10.1007/s12532-008-0001-1); thesis [*Constraint Integer Programming*](https://doi.org/10.14279/depositonce-1634), TU Berlin 2007); reliability branching ([*Branching rules revisited*](https://doi.org/10.1016/j.orl.2004.04.002), with Koch and Martin, 2005) and [hybrid branching](https://doi.org/10.1007/978-3-642-01929-6_23) (with Berthold, 2009); [conflict analysis in MIP](https://doi.org/10.1016/j.disopt.2006.10.006) (2007); the [Mcf-separator](https://doi.org/10.1007/s12532-010-0015-3) with Raack (2010); the five-author [presolve study](https://doi.org/10.1287/ijoc.2018.0857) (2020), co-signed with Rothberg; co-author of [MIPLIB 2010](https://doi.org/10.1007/s12532-011-0025-9) and [MIPLIB 2017](https://doi.org/10.1007/s12532-020-00194-3). He joined ILOG CPLEX in 2006 (two IBM patents: [US 8,463,729 B2](https://patents.google.com/patent/US8463729B2/en) on cut selection, [US 8,601,486 B2](https://patents.google.com/patent/US8601486B2/en) on deterministic parallelization) and [Gurobi](https://www.gurobi.com/) in March 2014, VP of R&D since 22 April 2020 (as of November 2025). His skill carries a [solver developer playbook](../milp-team/tobias-achterberg/references/solver-developer-playbook.md) built from his documented designs (presolve, root LP, cuts, branching, conflicts and restarts, heuristics, node selection, symmetry, parallel search, numerics) with a [symptom table](../milp-team/tobias-achterberg/references/solver-developer-playbook.md#symptoms). | guest from [MILP Team](../milp-team/README.md) · cards present, read in [../milp-team/DEEP-READING.md](../milp-team/DEEP-READING.md) |
| [`milp-developer-roundtable`](milp-developer-roundtable/SKILL.md) | Convenes the members and the guest to discuss your problem and produce a plan; seats Rothberg and Achterberg until the other three members have skills | roundtable |

Each lens is the "Lens (one line)" of the member's `## Roundtable Card`. The guest's card was written for the MILP Team, so its lens is restated here for this team's field, as in the roundtable's Team table and Guest seat note. "Known for" is taken from each `SKILL.md` (How to Use, Signature Work Anatomy, Research Trajectory, Academic Lineage, Sources), NoRel from Rothberg's research note [04](edward-rothberg/references/research/04-mentorship.md) (E21, Achterberg's account in a 2023 podcast) and the guest's patent numbers from his [card key](../milp-team/tobias-achterberg/references/research/09-evidence-ledger.md#card-key); every DOI, arXiv id and link was checked on 2026-12-04 (doi.org with Crossref or DataCite, the arXiv API, the pages themselves). A work named here counts as the member's only as far as the skill says: most are co-authored. Status from `python3 scripts/team_status.py product/milp-developer-team` (2026-12-04): Rothberg's base skill passes the quality check (12/12) and his deep reading has reached the paper cards (T3.5: 57 works indexed, 32 of them read in full or in part, 63 cards, 114 quotes verified); his synthesis (team-synthesize.js, T3.6) is next. Gerald Gamrath, Michael Perregaard and Timo Berthold have no `SKILL.md` yet (T0 scaffold): their lens cells stay open until team-base-skills.js (T1) builds their skills and team-layer.js (T2) runs again, and the roundtable does not seat them until then. A guest's status is its stage in its home team: Achterberg has paper cards there. No member or guest has a **student mode** (proof playbook, open problems, reading path, pre-meeting review).

## Install (Claude Code)

Copy every skill folder into your skills directory; the snippets below install the guest's folder from the MILP Team (`product/milp-team/tobias-achterberg`) with the team. The roundtable finds its members and its guest as sibling folders, so install all of them together. If this checkout holds git-ignored full texts (PDFs or `txt/` folders under the members' `references/sources/papers/`), copy only the files `git ls-files` lists, as [product/README.md](../README.md) says.

```bash
# macOS / Linux — global install
for d in product/milp-developer-team/*/; do cp -r "${d%/}" ~/.claude/skills/; done
# guest from the MILP Team: if this checkout holds git-ignored full texts, copy only git-tracked files, see product/README.md
cp -r product/milp-team/tobias-achterberg ~/.claude/skills/
```
```powershell
# Windows PowerShell
Get-ChildItem product\milp-developer-team -Directory | ForEach-Object { Copy-Item -Recurse $_.FullName "$HOME\.claude\skills\" }
# guest from the MILP Team: if this checkout holds git-ignored full texts, copy only git-tracked files, see product/README.md
Copy-Item -Recurse product\milp-team\tobias-achterberg "$HOME\.claude\skills\"
```

Restart Claude Code so it picks up the new skills.

## Use

**Convene the whole team on a problem:**

```
> MILP Developer Team: a new root heuristic finds a first incumbent sooner on 40 of our 600 customer models, but switched on by default
  it costs 3% total time on the rest and its wins move with the seed. Two developers, ten weeks to code freeze, runs must stay deterministic: default, option or drop?
```

Until Gerald Gamrath, Michael Perregaard and Timo Berthold have skills, the roundtable seats two lenses, Rothberg and the guest Achterberg. Where Rothberg's skill hands a topic to one of the three (branching, new presolve reductions and restarts; cut strength and Xpress parallel search; heuristic measures), the moderator says so at checkpoint 1: the design of new reductions, branching rules, restarts and cuts rests on Achterberg's playbook alone, and heuristic measures and Xpress parallel scaling wait for their own seats.

Each seated member runs as **its own agent** that reads its own skill file; the main session moderates. You chair the discussion — it pauses at four checkpoints:

| Checkpoint | You see | You can |
|-----------|---------|---------|
| 1 · Card and seats | Problem Card, who sits and why | Correct the card, change seats, answer ≤2 questions |
| 2 · After openings | Each member's position, first experiment, risk; agreements and splits | Answer members' questions, ask anyone, pick the disagreement to argue |
| 3 · After each round | Both sides' replies and the test that would settle the point | Another round, bring someone in, or move to the plan |
| 4 · Draft plan | Plan with each member's sign-off or dissent | Approve, change, or reopen a point (never skipped) |

**Controls** (any time):

| Say | Effect |
|-----|--------|
| `go` | Accept the default and continue |
| `@<Surname> …` / `@all …` | Ask one member, or every seated member |
| `add <Surname>` / `drop <Surname>` | Change who is seated |
| `pursue 2` / `round` | Pick the disagreement / run another round |
| `plan` / `autopilot` | Go to the plan now / run to the draft plan without stopping |
| `stop` | End the roundtable |

Anything else you type is passed to the seated members as new information. At the end the moderator offers to save the transcript as a markdown file.

Cost: one agent call per seated member per turn — 2 per round while only Rothberg and Achterberg are seated, about 3 with default seating once more members have skills. Runtimes without subagents fall back to a single-model simulation, and the moderator says so.

**Other modes:**

```
> MILP Developer Team, quick: …                          # best-fit 1–2 members, straight to plan
> MILP Developer Team, debate Rothberg vs Achterberg: a matrix detector before the solve or a trial window during it, for our heuristic's default?   # two lenses argue one decision
> Use the Rothberg lens on my scoping note: is a GPU first-order LP path worth building into our MIP solver's root?
> Use the Achterberg lens on my release benchmark: test-set rule, seeds and the bracketed knock-out table
> How would Rothberg audit a speedup claim for a GPU LP solver against our CPU default?   # a single member directly
> How would Achterberg find where the time goes when a new cut family closes more root gap but total time stays flat?
```

Say "exit" or "end roundtable" to return to normal mode.

**Technique catalogs.** [TODO: keep this paragraph only once the deep tier (T3) is done; team-integrate.js (T3.8).] Each skill has a `references/technique-catalog.md`. It lists the transferable devices found by reading that researcher's papers in full ([TODO: the catalog's groups, e.g. proof devices, design moves, experiment protocols, writing moves]). Each entry has a one-line "how to use it" and the paper cards, with pages, that it rests on. [TODO: which members' `SKILL.md` steps cite catalog entries by id and which point to catalog sections.] You can also ask for the catalog directly:

```
> [TODO: two example requests, each naming a member lens and a catalog group; team-integrate.js (T3.8)]
```

## Resources

Each researcher has a folder that keeps track of the resources behind that skill:

```
<researcher>/
├── SKILL.md                             # the research skill (links into the evidence ledger)
└── references/
    ├── technique-catalog.md             # transferable devices from the papers, each with card pages
    ├── research/
    │   ├── 01- … 06-*.md                # six research notes (publications, stated method, process
    │   │                                #   evidence, mentorship, critique, trajectory)
    │   ├── cards/<batch>.md             # paper cards: D1–D8, method links, verified quotes, page refs
    │   ├── cards/<batch>.digest.json    # the same cards, machine-readable
    │   ├── 07-paper-cards.md            # card index: one row per work, read level, methods linked
    │   ├── 08-deep-reading-synthesis.md # patterns, promotions and corrections drawn from all cards
    │   └── 09-evidence-ledger.md        # full evidence behind each SKILL.md item
    └── sources/
        ├── RESOURCES.md                 # tracker: every source, verified ✅ or lead ⚠️, where it was used
        ├── publications/
        │   ├── works.json               # complete publication list, cross-checked (DBLP, Crossref, arXiv)
        │   └── scholar.md               # the same list, readable, with audit notes
        ├── papers/
        │   ├── INDEX.md                 # every work: full-text status, role, read level
        │   ├── abstracts.json           # abstracts (arXiv / Crossref)
        │   ├── *.pdf                    # open full texts (git-ignored)
        │   └── txt/                     # extracted text with [[page N]] markers (git-ignored)
        ├── talks/                       # transcripts, slides, lecture notes
        ├── essays/                      # methodology writings, surveys
        ├── software/                    # notes on the researcher's software and code
        └── private/                     # git-ignored; only its README is tracked
```

The technique catalog, `cards/`, 07–09, `publications/` and `papers/` come from the deep reading (see [DEEP-READING.md](DEEP-READING.md)); a base-tier skill has only `SKILL.md`, the notes 01–06 and `RESOURCES.md`. A member with a student mode also has `proof-playbook.md`, `open-problems.md` and `reading-path.md` under `references/`. No `private/` folder is ever published.

So far only Edward Rothberg's folder has deep-reading files: the publication list, the full-text index with `abstracts.json` and `abstract-sources.json`, talk transcripts and the paper cards (T3.5); 07–09 and his technique catalog come with his synthesis (T3.6). His folder also holds `FIDELITY.md` (the validation record of 2026-12-04) and, under `references/research/`, `00-prior.md` (a snapshot written before the research, which his skill's increment tags compare with) and `holdout.md` (primary items held out to test the skill). Some of his files restate or summarize sealed holdout items: the Sources appendix of his `SKILL.md` names the files not to open while the skill is used or validated (four research notes, `holdout.md` and a talk excerpt) and limits three full texts to the pages it cites; his card batch files (`references/research/cards/`) also summarize sealed pages, so keep them closed, and his other local full texts and transcripts to the pages and times his skill cites, until his synthesis (T3.6) closes them in his `SKILL.md`. The folders of Gerald Gamrath, Michael Perregaard and Timo Berthold hold only the scaffold so far: no research notes and no skill yet. The guest's folder, with its cards, technique catalog and solver developer playbook, is kept by the [MILP Team](../milp-team/README.md).

To add a resource later, add a row to that researcher's `RESOURCES.md` and drop the file into the matching folder. If the resource changes a method, update the research note and `SKILL.md`. To add a paper's full text, follow "How to extend" in [DEEP-READING.md](DEEP-READING.md).

This team is configured by [team.json](team.json). To build another team like it, or to update this one, use the generic kit in this repository (`scripts/new_team.py`, the saved workflows in `scripts/workflows/`): see the [research-team playbook](../../references/research-team-playbook.md).

## Honest Boundary

- These are simulated lenses built from public work, not the researchers' own views.
- The research started from web search results in December 2026: Edward Rothberg's research notes 00–06 date from 2026-12-04, and his base skill was built and validated that day, with his five 2025–26 arXiv papers and three earlier papers read in full and the 2016 presolve report in part (the first-activation line of his skill lists what was read). His deep reading is in progress: his publication list was audited, his open full texts indexed and chased, and his works carded on 2026-12-04 (T3.1–T3.5), but his synthesis (T3.6) has not run, so his skill still rests on its research notes and the papers it lists as read, and [DEEP-READING.md](DEEP-READING.md) records no coverage yet. Gerald Gamrath, Michael Perregaard and Timo Berthold have not been researched yet (T0 scaffold). These statements cover this team's members only: the card-cited sides of the guest Tobias Achterberg in the roundtable rest on paper cards read in the home team milp-team ([../milp-team/DEEP-READING.md](../milp-team/DEEP-READING.md)). `python3 scripts/team_status.py product/milp-developer-team` gives the current counts. Each skill's Honest Boundary lists its gaps and `RESOURCES.md` marks unverified leads ⚠️. [TODO: once every member is deep-read, replace this bullet with the deep-tier research basis, "The research started from web search results in <month year>. On <date> it was deepened by reading each researcher's publications in full or in part wherever an open copy exists. Coverage, from each `papers/INDEX.md` (details in [DEEP-READING.md](DEEP-READING.md)):", followed by the table below; team-integrate.js (T3.8).]

  | Researcher | Works indexed | Read in full / in part | Abstract or metadata only (incl. unreadable) | Skipped (not the author's, or not research) |
  |---|---|---|---|---|
  | [TODO: replace this header, its separator and this row with the output of `python3 scripts/team_status.py product/milp-developer-team --coverage --short`, pasted unchanged (the same five columns, one row per member by surname; the script sums Distinct works indexed, Read in full / in part, Abstract only + Metadata only, and Skipped from the full --coverage table). Never type a number. team-integrate.js (T3.8); team-layer.js (T2) deletes the table at the base tier.] | | | | |

  [TODO: after the table: what is not openly available (book bodies, early papers), which openly available parts of books were read (T4 increments), and any special items counted among the full reads (interviews, memoirs). End with: "Each skill's Honest Boundary lists its gaps, and `RESOURCES.md` marks unverified leads ⚠️." team-integrate.js (T3.8); deleted with the table at the base tier.]
- Tobias Achterberg sits as a guest from the [MILP Team](../milp-team/README.md); his skill, Roundtable Card, paper cards and deep reading are kept by that team ([../milp-team/DEEP-READING.md](../milp-team/DEEP-READING.md)), and his numbers are not counted here.
- Within the field, cut design and selection, branching, conflict analysis, restarts and symmetry have no seat from this team yet: Rothberg's skill hands them on (it calls his record silent on all but restarts, which it hands to Gamrath), and until Gamrath, Perregaard and Berthold are distilled only Achterberg's playbook covers them, from his documented designs.
- Gurobi and CPLEX code is closed: both seated skills give only what a public source shows and never guess current defaults. Figures from vendor talks and webinars are vendor measurements, and most talk evidence rests on automatic captions not checked against the audio.
- Treat every recommendation as a hypothesis to test on your problem.
