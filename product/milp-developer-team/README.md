<!-- Team README from references/team-templates/team-README.md: scaffold by scripts/new_team.py (T0), 2026-12-04; team layer by
     scripts/workflows/team-layer.js (T2, deep tier planned), 2026-12-04: lens and status column for Rothberg and the guest
     Achterberg, the scope line, the Use examples and the install sentence for the guest's folder; deep reading integrated by
     scripts/workflows/team-integrate.js (T3.8), 2026-12-05, with Rothberg the only member ready: status column, the
     technique-catalog paragraph, Resources and the Honest Boundary with the five-column coverage summary (plus Talks carded,
     since there are recordings), pasted unchanged from python3 scripts/team_status.py product/milp-developer-team --coverage
     --short (the script sums it from the same full --coverage table that goes unchanged into DEEP-READING.md, so the two
     always agree); fixes after two read-only reviews the same day. Team layer (T2) rerun 2026-12-05, after Gamrath's base
     skill (53b513b) and paper cards (12799c9): his lens, known-for and status cells, the roundtable row, the seating and
     cost lines and the examples under Use, his folder under Resources and his lines in the Honest Boundary; the coverage
     summary and the catalog paragraph kept as T3.8 pasted them (his row there still zeros, as the Honest Boundary says),
     only his stage label in the catalog paragraph corrected; every identifier in this file resolved again. Perregaard and
     Berthold are in progress at T0 scaffold: their lens cells wait for team-base-skills.js (T1) and a rerun of
     team-layer.js (T2); rerun team-integrate.js after Gamrath's synthesis (T3.6) and theirs. After two read-only reviews the
     same day, the Honest Boundary also says that DEEP-READING.md still lists Gamrath at T0 scaffold; the coverage summary
     stays as T3.8 pasted it. A rerun updates this file in place. Team integration (T3.8) 2026-12-06: Gamrath's synthesis, claim audits,
     card key, coverage, technique catalog and solver developer playbook integrated. -->

# MILP Developer Team · Personal Research Advisors

Research-craft skills distilled from the public work of Edward Rothberg, Gerald Gamrath, Michael Perregaard, Timo Berthold, with guest Tobias Achterberg from the MILP Team (the skill lives in that team's folder), plus a roundtable skill that convenes them on your problem.

Field: industrial MILP solver development: how the commercial and open MIP solvers that ship today (Gurobi, CPLEX, FICO Xpress, COPT, SCIP) are engineered and made faster release by release: presolve and probing, cutting planes and cut selection, branching, primal heuristics, conflict analysis, symmetry handling, parallel and deterministic search, LP re-solves, warm starts and numerics inside the tree, and the performance testing on customer and public model sets that decides what ships as a default. The team's question is what to build into a MIP solver, how to build it, and how to know it pays. Research craft about MILP solver research (benchmark design for papers, exact rational solving, decomposition and branch-and-price) is the MILP Team's (milp-team); LP engine internals belong to lp-team; mixed-integer nonlinear and global optimization to minlp-team.

This selection follows the industrial solver-development tradition, the developers who build, measure and ship components inside general-purpose MIP solvers and decide their defaults on customer and public model sets, while exact rational MIP and certificates, decomposition and branch-and-price, and benchmark design for research papers (the [MILP Team](../milp-team/README.md), the guest's home team), LP engine internals (the [LP Team](../lp-team/README.md)), mixed-integer nonlinear and global optimization (the [MINLP Team](../minlp-team/README.md)) and machine learning for MIP have no voice of their own here; the roundtable's ["Outside the Team"](milp-developer-roundtable/SKILL.md#outside-the-team) section says where to go instead and which seats partly cover these gaps.

## The Team

| Member | Lens · known for | Status |
|--------|------------------|--------|
| [Edward Rothberg](edward-rothberg/SKILL.md) | **Lens:** Bound the payoff before building; then beat what the user can already run, at equal accuracy on current hardware, on a set chosen for the question, inside the general solver.<br>**Known for:** co-founder of [Gurobi](https://www.gurobi.com/) (2008), its CEO 2015–2022 and, since January 2023, Chairman of the Board and Chief Scientist ([press release](https://www.gurobi.com/company/newsroom/gurobi-appoints-duke-perrucci-as-chief-executive-officer)); at CPLEX from 1997 and senior director of CPLEX R&D 1998–2005 (by his INFORMS profile; other accounts differ), with the CPLEX 6.5 MIP rebuild under his R&D lead, described in [*MIP: Theory and Practice — Closing the Gap*](https://doi.org/10.1007/978-0-387-35514-6_2) (2000, with Bixby, Fenelon, Gu and Wunderling); [RINS](https://doi.org/10.1007/s10107-004-0518-7) (with Danna and Le Pape, 2005) and [solution polishing](https://doi.org/10.1287/ijoc.1060.0189) (2007; [US 8,924,341 B2](https://patents.google.com/patent/US8924341B2/en); [INFORMS Test of Time Paper Award](https://www.gurobi.com/company/newsroom/gurobi-s-research-leadership-recognized-across-leading-scientific-organizations), 2026), both using the MIP solver as its own subroutine; the NoRel heuristic, by Achterberg's account his idea and first implementation [tobias-achterberg card T002 57:09–59:42]; co-author of the five-author [presolve study](https://doi.org/10.1287/ijoc.2018.0857) (2020); earlier, sparse Cholesky factorization for caches and multiprocessors ([Stanford PhD 1992](https://www.osti.gov/biblio/6363278), Anoop Gupta's group). Since 2025, five sole-author papers on PDHG in LP and MIP (arXiv [2510.24429](https://arxiv.org/abs/2510.24429), [2511.13894](https://arxiv.org/abs/2511.13894), [2603.03150](https://arxiv.org/abs/2603.03150), [2604.16192](https://arxiv.org/abs/2604.16192), [2607.14483](https://arxiv.org/abs/2607.14483)); Gurobi 14.0 lists a concurrent crossover and a PDHG-based MIP heuristic, the subjects of two of them ([release](https://www.gurobi.com/company/newsroom/gurobi-releases-version-14.0-with-major-performance-advances-to-expand-what%E2%80%99s-possible-with-optimization)). | T3.6 synthesized (12254 words) · deep-read |
| [Gerald Gamrath](gerald-gamrath/SKILL.md) | **Lens:** Account for a gain before shipping it: isolate the component, split decisions from side-effects, then judge it under defaults on hard instances; default where it pays broadly, documented option where it pays on a class.<br>**Known for:** the first concept and code of the [GCG](https://github.com/scipopt/gcg) decomposition solver (diploma, TU Berlin 2010, with Lübbecke; [SEA 2010](https://doi.org/10.1007/978-3-642-13193-6_21)) [gerald-gamrath card D001 pp. 1, 4–6] [gerald-gamrath card H001 pp. 1, 36–39], handed on to Lübbecke's Aachen group (2011–2014); SAP-funded [SCIP](https://github.com/scipopt/scip) developer at Zuse Institute Berlin 2010–2019, first author of the SCIP [3.2](https://optimization-online.org/2016/03/5360/) and [7.0](https://optimization-online.org/2020/03/7705/) release reports [gerald-gamrath card H005 pp. 1, 26] [gerald-gamrath card H011 pp. 1, 39–40] and, at I²DAMO from October 2019, head of SCIP 7.0 development; PhD, TU Berlin 2020 ([*Enhanced predictions and structure exploitation in branch-and-bound*](https://doi.org/10.14279/depositonce-10710)). Strong branching with domain propagation (sole author: [CPAIOR 2013](https://doi.org/10.1007/978-3-642-38171-3_25); [*EURO J. Comput. Optim.* 2014](https://doi.org/10.1007/s13675-014-0021-8); default since SCIP 3.1) [gerald-gamrath card D004 pp. 1, 14]; the fair node number, which splits a branching rule's smaller tree into better decisions and strong-branching side-effects ([OR 2017](https://doi.org/10.1007/978-3-319-89920-6_23), with Schubert) [gerald-gamrath card D009 TR pp. 1, 4–6]; lookahead branching (thesis ch. 4, with Schubert; in SCIP 6.0 and 7.0, not default); branching on multi-aggregated variables ([CPAIOR 2015](https://doi.org/10.1007/978-3-319-18008-3_10), with Melchiori et al.), shipped since SCIP 3.2 as an option for the classes where it pays, though it did not pay off on average [gerald-gamrath card D005 pp. 10–13] [gerald-gamrath card H005 p. 10] [gerald-gamrath card H012 pp. 193–194]; presolve reductions developed on SAP supply-chain models first and then checked on general sets (team papers: [*Math. Program. Comput.* 2015](https://doi.org/10.1007/s12532-015-0083-5); [*J. Comput. Math.* 2019](https://doi.org/10.4208/jcm.1905-m2019-0055)) [gerald-gamrath card D006 TR pp. 16–18, 23–24] [gerald-gamrath card H009 pp. 18–21]; structure-driven fix-and-propagate start heuristics ([*Math. Program. Comput.* 2019](https://doi.org/10.1007/s12532-019-00159-1), with Berthold et al.) [gerald-gamrath card D010 pp. 1, 18, 25–27]; an exploratory analysis of dual degeneracy ([*EURO J. Comput. Optim.* 2020](https://doi.org/10.1007/s13675-020-00130-z), with Berthold and Salvagnin) and a degeneracy signal in SCIP 7.0's default branching rule [gerald-gamrath card D011 pp. 1, 3–4, 8] [gerald-gamrath card H011 pp. 18, 40]; co-author of [MIPLIB 2010](https://doi.org/10.1007/s12532-011-0025-9) and [MIPLIB 2017](https://doi.org/10.1007/s12532-020-00194-3), team efforts [gerald-gamrath card D002 p. 1] [gerald-gamrath card D012 p. 1]. Since February 2020 he develops the closed COPT solver with Cardinal Operations ([homepage](https://www.zib.de/userpage/gamrath/)), an era public only in four talk abstracts, eight MIPLIB 2017 solutions found with COPT 6.5 and committee seats. | T3.6 synthesized (12981 words) · deep-read · T3.8 integrated |
| [Michael Perregaard](michael-perregaard/SKILL.md) | lens: in progress (no skill yet: team-base-skills.js (T1) builds it, then a rerun of team-layer.js (T2) fills this cell) | in progress · T0 scaffold, no skill yet |
| [Timo Berthold](timo-berthold/SKILL.md) | lens: in progress (no skill yet: team-base-skills.js (T1) builds it, then a rerun of team-layer.js (T2) fills this cell) | in progress · T0 scaffold, no skill yet |
| [Tobias Achterberg](../milp-team/tobias-achterberg/SKILL.md) | **Lens (for solver development):** Does the component make the full default faster in total time on a broad, rule-selected library, and stay silent and cheap outside its class?<br>**Known for:** the original author of SCIP, which he wrote alone from October 2002 as his doctoral work at ZIB ([*Math. Program. Comput.* 2009](https://doi.org/10.1007/s12532-008-0001-1); thesis [*Constraint Integer Programming*](https://doi.org/10.14279/depositonce-1634), TU Berlin 2007); reliability branching ([*Branching rules revisited*](https://doi.org/10.1016/j.orl.2004.04.002), with Koch and Martin, 2005) and [hybrid branching](https://doi.org/10.1007/978-3-642-01929-6_23) (with Berthold, 2009); [conflict analysis in MIP](https://doi.org/10.1016/j.disopt.2006.10.006) (2007); the [Mcf-separator](https://doi.org/10.1007/s12532-010-0015-3) with Raack (2010); the five-author [presolve study](https://doi.org/10.1287/ijoc.2018.0857) (2020), co-signed with Rothberg; co-author of [MIPLIB 2010](https://doi.org/10.1007/s12532-011-0025-9) and [MIPLIB 2017](https://doi.org/10.1007/s12532-020-00194-3). He joined ILOG CPLEX in 2006 (two IBM patents: [US 8,463,729 B2](https://patents.google.com/patent/US8463729B2/en) on cut selection, [US 8,601,486 B2](https://patents.google.com/patent/US8601486B2/en) on deterministic parallelization) and [Gurobi](https://www.gurobi.com/) in March 2014, VP of R&D since 22 April 2020 (as of November 2025). His skill carries a [solver developer playbook](../milp-team/tobias-achterberg/references/solver-developer-playbook.md) built from his documented designs (presolve, root LP, cuts, branching, conflicts and restarts, heuristics, node selection, symmetry, parallel search, numerics) with a [symptom table](../milp-team/tobias-achterberg/references/solver-developer-playbook.md#symptoms). | guest from [MILP Team](../milp-team/README.md) · cards present, read in [../milp-team/DEEP-READING.md](../milp-team/DEEP-READING.md) |
| [`milp-developer-roundtable`](milp-developer-roundtable/SKILL.md) | Convenes the members and the guest to discuss your problem and produce a plan; seats Rothberg, Gamrath and Achterberg until Perregaard and Berthold have skills | roundtable |

Each lens is the "Lens (one line)" of the member's `## Roundtable Card`. The guest's card was written for the MILP Team, so its lens is restated here for this team's field, as in the roundtable's Team table and Guest seat note. "Known for" is taken from each `SKILL.md` (How to Use, Signature Work Anatomy, Research Trajectory, Academic Lineage, Sources; for Gamrath also Core Research Methods, Common Misreadings and Honest Boundary), NoRel from Rothberg's research note [04](edward-rothberg/references/research/04-mentorship.md) (E21, Achterberg's account in a 2023 podcast) and the guest's patent numbers from his [card key](../milp-team/tobias-achterberg/references/research/09-evidence-ledger.md#card-key); every DOI, arXiv id and link then in this file was checked again on 2026-12-05 (doi.org with Crossref or DataCite, the arXiv API, the pages themselves). Those identifier checks were not repeated on 2026-12-06. A work named here counts as the member's only as far as the skill says: most are co-authored, and several of Gamrath's ZIB first authorships are alphabetical, as his skill notes. Status from `python3 scripts/team_status.py product/milp-developer-team` (2026-12-06): Rothberg is deep-read (paper cards, deep-reading synthesis, evidence ledger, technique catalog). His synthesis (team-synthesize.js, T3.6) ran on 2026-12-05 and was claim-audited; his `SKILL.md` passes the quality check (12/12) at 12254 words, within the 13,000-word budget that `team_status.py` checks (the Answer Standard section not counted), so no tightening (T3.7) was needed; and the team-level integration (team-integrate.js, T3.8) brought his deep reading into this README, [DEEP-READING.md](DEEP-READING.md) and the roundtable on 2026-12-05. The full texts kept his six core methods and ten heuristics, adding steps and evidence (see the skills table in [DEEP-READING.md](DEEP-READING.md#status-2026-12-06)), so his lens line is unchanged; since 2026-12-05 his skill also carries a [solver developer playbook](edward-rothberg/references/solver-developer-playbook.md) with a [symptom table](edward-rothberg/references/solver-developer-playbook.md#symptoms). Gerald Gamrath is at T3.6 synthesized: his base skill was built and validated on 2026-12-05 and passes the quality check (12/12), and his paper cards are complete (26 of his 45 indexed works read in full or in part, 62 quotes verified). His synthesis (team-synthesize.js, T3.6) kept his six core methods and added the card index, evidence ledger and technique catalog. The roundtable, which seats him since the team-layer rerun of 2026-12-05, now cites card pages through his [card key](gerald-gamrath/references/research/09-evidence-ledger.md#card-key). Follow-up claim audits and the solver developer playbook, with its own reviews and audits, ran through 2026-12-06. `team_status.py` reports 12981 budget words, within 13,000, so T3.7 was not needed. The 2026-12-06 integration (T3.8) records his deep reading here, in [DEEP-READING.md](DEEP-READING.md) and in the roundtable. Michael Perregaard and Timo Berthold are in progress at T0 scaffold, with no research notes and no `SKILL.md` yet: their lens cells stay open until team-base-skills.js (T1) builds their skills and team-layer.js (T2) runs again, and the roundtable does not seat them until then. A guest's status is its stage in its home team: Achterberg has paper cards there. No member or guest has a **student mode** (proof playbook, open problems, reading path, pre-meeting review).

## Install (Claude Code)

Copy every skill folder into your skills directory; the snippets below install the guest's folder from the MILP Team (`product/milp-team/tobias-achterberg`) with the team. The roundtable finds its members and its guest as sibling folders, so install all of them together. The recursive snippets below are for a clean checkout without git-ignored local materials. If this checkout holds git-ignored full texts (PDFs or `txt/` folders under the members' `references/sources/papers/`) or other local materials, copy only the files `git ls-files` lists, as [product/README.md](../README.md) says.

```bash
# macOS / Linux — global install
mkdir -p "$HOME/.claude/skills"
for d in product/milp-developer-team/*/; do cp -r "${d%/}" ~/.claude/skills/; done
# guest from the MILP Team (clean checkout; otherwise copy only git-tracked files, see product/README.md)
cp -r product/milp-team/tobias-achterberg ~/.claude/skills/
```
```powershell
# Windows PowerShell
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Get-ChildItem product\milp-developer-team -Directory | ForEach-Object { Copy-Item -Recurse $_.FullName "$HOME\.claude\skills\" }
# guest from the MILP Team (clean checkout; otherwise copy only git-tracked files, see product/README.md)
Copy-Item -Recurse product\milp-team\tobias-achterberg "$HOME\.claude\skills\"
```

Restart Claude Code so it picks up the new skills.

## Use

**Convene the whole team on a problem:**

```
> MILP Developer Team: a new root heuristic finds a first incumbent sooner on 40 of our 600 customer models, but switched on by default
  it costs 3% total time on the rest and its wins move with the seed. Two developers, ten weeks to code freeze, runs must stay deterministic: default, option or drop?
```

Until Michael Perregaard and Timo Berthold have skills, the roundtable seats three lenses: Rothberg, Gamrath and the guest Achterberg. On the problem above all three sit: it touches the seating table's rows for a heuristic, a component proposed as default and wins that move with the seed, and with them fault lines 4 (how an optional heuristic is scored), 1 (how a default steps aside) and 2 (using seed repeats to measure performance variability and seed races to exploit it). When a problem reaches a topic the seated skills hand to a member not yet distilled, the moderator says so at checkpoint 1: Rothberg's and Gamrath's skills hand cut strength and Xpress parallel search to Perregaard and heuristic measures to Berthold, so cut design and cut selection rest on Achterberg's playbook, with Rothberg's co-signed records beside it, while heuristic measures and Xpress parallel scaling wait for their own seats. Rothberg's skill hands branching, new presolve reductions and restarts to Gamrath, whose skill keeps branching and presolve, gives two restart facts and passes restarts, conflict analysis, symmetry and numerics in the tree on to Achterberg (partner-model scaling stays with Gamrath). Rothberg's solver developer playbook adds co-signed records of what CPLEX and Gurobi built for presolve, cut families, in-tree conflicts and symmetry [edward-rothberg card D047 pp. 4, 67] [edward-rothberg card D035 pp. 16–18] [edward-rothberg card D047 pp. 62–64] and a co-invented patent on conflict refinement for infeasible models [edward-rothberg card D059 pp. 10–13], with no design method of his own for cuts, branching rules, conflict analysis or symmetry (his `SKILL.md`, Roundtable Card), and Gamrath's skill names no method of his own on cuts, conflicts, symmetry or restarts (his Roundtable Card, Blind spots).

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

Cost: one agent call per seated member per turn — about 3 per round with default seating, which until Perregaard and Berthold have skills means Rothberg, Gamrath and Achterberg; `quick` uses 1–2. Runtimes without subagents fall back to a single-model simulation, and the moderator says so.

**Other modes:**

```
> MILP Developer Team, quick: …                          # best-fit 1–2 members, straight to plan
> MILP Developer Team, debate Rothberg vs Achterberg: a matrix detector before the solve or a trial window during it, for our heuristic's default?   # two lenses argue one decision
> MILP Developer Team, debate Gamrath vs Achterberg: rank our new branching variants by fair nodes in a sandbox first, or by total time knocked out of the full default?
> Use the Rothberg lens on my scoping note: is a GPU first-order LP path worth building into our MIP solver's root?
> Use the Gamrath lens on my branching-rule results: 12% fewer nodes, total time flat; how much is better decisions, how much strong-branching side-effects?
> Use the Achterberg lens on my release benchmark: test-set rule, seeds and the bracketed knock-out table
> How would Rothberg audit a speedup claim for a GPU LP solver against our CPU default?   # a single member directly
> How would Gamrath turn a customer's slow supply-chain models into a presolve reduction that leaves the rest of the library untouched?
> How would Achterberg find where the time goes when a new cut family closes more root gap but total time stays flat?
```

Say "exit" or "end roundtable" to return to normal mode.

**Technique catalogs.** Rothberg's deep-read skill has a `references/technique-catalog.md` ([his catalog](edward-rothberg/references/technique-catalog.md)), and so does the guest's, kept by the MILP Team ([Achterberg's catalog](../milp-team/tobias-achterberg/references/technique-catalog.md)); Gamrath's [catalog](gerald-gamrath/references/technique-catalog.md) came from his synthesis (team-synthesize.js, T3.6), the step after his paper cards, and Perregaard and Berthold theirs from their own deep reading (in progress, T0 scaffold). Each lists the transferable devices found by reading that researcher's papers in full, in four groups: proof devices (PD; for Rothberg, proof and analysis devices, since he writes few theorems), design moves (DM), experiment and evaluation protocols (EP) and writing moves (WM). Each entry has a one-line "how to use it" and the paper cards, with pages, that it rests on. Rothberg's `SKILL.md` cites catalog entries by id in all six methods (e.g. EP1 and EP2 in Method 1, PD2 and PD3 in Method 3, DM9 in Method 5's new step 5) and in Workflows A–D (e.g. EP8, DM18, EP10, EP13); his catalog's header lists every place, as Achterberg's does for his skill. Gamrath's catalog maps entries to all six methods and Workflows A–E, including PD1 on fair counting [gerald-gamrath card D009 TR pp. 4–5] [gerald-gamrath card H012 pp. 61–63, 96–97] and PD2 on when a trial LP value is a prediction or a valid bound [gerald-gamrath card D004 pp. 2, 4, 12]. For how a presolve, LP-engine, crossover, heuristic or parallel component was built, gained and failed, Rothberg's skill also carries a [solver developer playbook](edward-rothberg/references/solver-developer-playbook.md), by component or by [symptom](edward-rothberg/references/solver-developer-playbook.md#symptoms), beside the guest's [playbook](../milp-team/tobias-achterberg/references/solver-developer-playbook.md). Gamrath's [solver developer playbook](gerald-gamrath/references/solver-developer-playbook.md) covers presolve, node processing and probing, branching, structure-driven start heuristics, generic branch-and-price, and partner-model numerics. Its [symptom table](gerald-gamrath/references/solver-developer-playbook.md#symptoms) points to the relevant component entry. You can also ask for the catalog directly:

```
> Rothberg lens: which experiment and evaluation protocols (EP) from his technique catalog fit a speedup table for our GPU PDHG root against the CPU default?
> Achterberg lens: which design moves (DM) from his technique catalog fit a detector that keeps our new cut family silent on models outside its class?
> Gamrath lens: which proof and analysis devices (PD) and experiment protocols (EP) fit a branching rule whose raw node count falls while total solve time rises?
```

## Resources

Each researcher has a folder that keeps track of the resources behind that skill:

```
<researcher>/
├── SKILL.md                             # the research skill (links into the evidence ledger)
├── layout.json                          # reconstruction manifest (members with a Parts Map)
└── references/
    ├── technique-catalog.md             # transferable devices from the papers, each with card pages
    ├── solver-developer-playbook.md     # Rothberg and Gamrath: components as built, gains, costs, pitfalls, tests
    ├── component-presolve.md            # layout members: presolve playbook and work anatomies
    ├── component-node-processing.md
    ├── component-branching.md
    ├── component-start-heuristics.md
    ├── component-partner-numerics.md
    ├── component-branch-and-price.md
    ├── component-lp-engines.md
    ├── component-root-cuts.md
    ├── component-conflicts.md
    ├── component-primal-heuristics.md
    ├── component-search-control.md
    ├── component-symmetry.md
    ├── component-parallelism.md
    ├── component-numerics.md
    ├── method-records.md                # evidence for each method
    ├── profile.md                       # research trajectory, lineage and mentor voice
    ├── sources.md                       # sources appendix
    ├── research/
    │   ├── 01- … 06-*.md                # six research notes (publications, stated method, process
    │   │                                #   evidence, mentorship, critique, trajectory)
    │   ├── cards/<batch>.md             # paper cards: D1–D8, method links, verified quotes, page refs
    │   ├── cards/<batch>.digest.json    # the same cards, machine-readable
    │   ├── 07-paper-cards.md            # card index: one row per work, read level, methods linked
    │   ├── 08-deep-reading-synthesis.md # patterns, promotions and corrections drawn from all cards
    │   ├── 09-evidence-ledger.md        # full evidence behind each SKILL.md item, and the card key
    │   └── 10-claim-audit.md            # claim-to-card audits and their follow-ups (Rothberg sampled; Gamrath full and follow-up)
    └── sources/
        ├── RESOURCES.md                 # tracker: every source, verified ✅ or lead ⚠️, where it was used
        ├── publications/
        │   ├── works.json               # complete publication list, cross-checked (DBLP, Crossref, arXiv)
        │   └── scholar.md               # the same list, readable, with audit notes
        ├── papers/
        │   ├── INDEX.md                 # every work and recording: full-text status, role, read level
        │   ├── abstracts.json           # abstracts (arXiv / Crossref)
        │   ├── abstract-sources.json    # where each chased abstract came from
        │   ├── *.pdf                    # open full texts (git-ignored)
        │   └── txt/                     # extracted text with [[page N]] markers, talk transcripts
        │                                #   with [[t M:SS]] markers (git-ignored)
        ├── talks/                       # transcripts, slides, lecture notes (raw caption files git-ignored; in this team every .txt and .md here too)
        ├── essays/                      # methodology writings, surveys
        ├── software/                    # notes on the researcher's software and code
        └── private/                     # git-ignored; only its README is tracked
```

The technique catalog, `cards/`, 07–10, `publications/` and `papers/` come from the deep reading (see [DEEP-READING.md](DEEP-READING.md)), and the solver developer playbook from a pilot written after it and adopted for Gamrath; a base-tier skill has only `SKILL.md`, the notes 01–06 and `RESOURCES.md`. A member with a student mode also has `proof-playbook.md`, `open-problems.md` and `reading-path.md` under `references/`; none has one. No `private/` folder is ever published.

Edward Rothberg's folder holds the whole deep-reading set: the publication list (`works.json`, `scholar.md`), the full-text index with `abstracts.json` and `abstract-sources.json` (his PDFs, extracted texts and the timestamped caption transcripts under `papers/txt/` stay local, and so do the talk transcripts and excerpts under `talks/`, see [Privacy and integrity](DEEP-READING.md#privacy-and-integrity)), the paper cards, 07–10, his [technique catalog](edward-rothberg/references/technique-catalog.md) and his [solver developer playbook](edward-rothberg/references/solver-developer-playbook.md); his `SKILL.md` links his [deep-reading synthesis](edward-rothberg/references/research/08-deep-reading-synthesis.md) and [evidence ledger](edward-rothberg/references/research/09-evidence-ledger.md) instead of citing only the research notes. It also holds `FIDELITY.md` (the validation record: the base skill's tests of 2026-12-04, from before the synthesis (T3.6) and not rerun since, and the pre-registered solver-developer blind test of 2026-12-05) and, under `references/research/`, `00-prior.md` (a snapshot written before the research, which his skill's increment tags compare with) and `holdout.md` (primary items held out to test the skill). Some of his files restate sealed holdout items: the Sources appendix of his `SKILL.md` names those not to open while the skill is used or validated (the research notes 01, 02, 03 and 06, `holdout.md`, `07-paper-cards.md`, the card batch files, a talk excerpt and `FIDELITY.md`) and allows his local full texts and caption files only at the pages and times it cites; his 08, ledger and catalog hold none of that material. Gerald Gamrath's folder holds his `SKILL.md`, `FIDELITY.md` (the validation record of 2026-12-05), the notes 00–06 with `holdout.md`, the publication list (`works.json`, `scholar.md`), the full-text index with `abstracts.json` and `abstract-sources.json` (his PDFs and extracted texts stay local) and his paper cards. The card index, [deep-reading synthesis](gerald-gamrath/references/research/08-deep-reading-synthesis.md), [evidence ledger](gerald-gamrath/references/research/09-evidence-ledger.md) and [technique catalog](gerald-gamrath/references/technique-catalog.md) came with his synthesis (team-synthesize.js, T3.6), and 10 with the claim audit after it. His [solver developer playbook](gerald-gamrath/references/solver-developer-playbook.md) followed on 2026-12-06. His `SKILL.md` lets only the notes [00](gerald-gamrath/references/research/00-prior.md) and [04](gerald-gamrath/references/research/04-mentorship.md) be opened: 01, 02, 03, 05, 06, `holdout.md`, `FIDELITY.md`, `07-paper-cards.md` and the card batch files hold sealed validation material, and some of his full texts and code hold sealed items too, so only a page or commit his skill cites may be opened there, and none while testing; the roundtable keeps his card batch files closed as well. The folders of Michael Perregaard and Timo Berthold hold only the scaffold so far (in progress, T0 scaffold): no research notes and no skill yet. Guests' files live in their home teams' folders: Achterberg's skill, cards, 07–10, technique catalog and solver developer playbook are kept by the [MILP Team](../milp-team/README.md) in `../milp-team/tobias-achterberg/`.

To add a resource later, add a row to that researcher's `RESOURCES.md` and drop the file into the matching folder. If the resource changes a method, update the research note and `SKILL.md`. To add a paper's full text, follow "How to extend" in [DEEP-READING.md](DEEP-READING.md).

This team is configured by [team.json](team.json). To build another team like it, or to update this one, use the generic kit in this repository (`scripts/new_team.py`, the saved workflows in `scripts/workflows/`): see the [research-team playbook](../../references/research-team-playbook.md).

## Honest Boundary

- These are simulated lenses built from public work, not the researchers' own views.
- The research started from web search results in December 2026: Edward Rothberg's research notes 00–06 date from 2026-12-04, and his base skill was built and validated that day. On 2026-12-04 and 2026-12-05 it was deepened by reading his publications in full or in part wherever an open copy exists: the publication list, open full texts, chased copies and paper cards on 2026-12-04, the synthesis into his skill and a claim audit on 2026-12-05, followed the same day by his solver developer playbook and its claim audit. Gerald Gamrath's research notes 00–06 and base skill date from 2026-12-05; his skill cites his open full texts by printed page (his 2020 thesis quoted from its CC BY 4.0 text), and his paper cards were written the same day (T3.5, read by Codex gpt-6.2-sol and checked by Claude Opus, as the stage commit records). His synthesis (T3.6) followed on 2026-12-05, with claim audits, fixes and a solver developer playbook reviewed and audited through 2026-12-06. `python3 scripts/team_status.py product/milp-developer-team --coverage` (2026-12-06) counts 45 works indexed, 26 with an open full text, 19 read in full and 7 in part, and 62 quotes verified for him. This integration (T3.8) brings his row into this summary and [DEEP-READING.md](DEEP-READING.md). Michael Perregaard and Timo Berthold have not been researched yet (in progress, T0 scaffold), so their rows are zeros. Coverage, from each `papers/INDEX.md` (details in [DEEP-READING.md](DEEP-READING.md)):

  | Researcher | Works indexed | Read in full / in part | Abstract or metadata only (incl. unreadable) | Skipped (not the author's, or not research) | Talks carded |
  |---|---|---|---|---|---|
  | Rothberg | 57 | 30 / 2 | 24 | 1 | 7 / 7 |
  | Gamrath | 45 | 19 / 7 | 0 | 19 | 0 / 0 |
  | Perregaard | 0 | 0 / 0 | 0 | 0 | 0 / 0 |
  | Berthold | 0 | 0 / 0 | 0 | 0 | 0 / 0 |

  Works without an open copy are known from an abstract or metadata only. For Rothberg they include the RINS (2005) and polishing (2007) journal papers, the CPLEX progress reports of 2004 and 2007 and the 2020 journal version of the presolve study, whose 2016 report was read [edward-rothberg card D040] [edward-rothberg card D042] [edward-rothberg card D039] [edward-rothberg card D041] [edward-rothberg card D048]; no work of his dated 2005–2009 has an open text (the two ILOG patents of 2006–07 count under their grant years and were read). No book of his is on the list, so no book bodies or openly available book parts were read, and no book-material increment (T4) has run; his longest text, the 1992 thesis, was read in book mode, at chapter level [edward-rothberg card D009]. Special items counted among his works, each read in the voice it is written in: four patent documents, read as claims (the polishing patent his as sole inventor, the other three co-invented), two slide decks (his own 2013 Simons Institute slides and 2014 crossover slides presented by a colleague) and an unfinished draft. Seven of his eight known recordings (T001–T007: talks, two interviews and a 2020 panel with one attributable turn of his) are indexed and counted under Talks carded, six of them automatic captions not checked against the audio; the eighth, a 2019 clip (CLIP19), is used in his `SKILL.md` without a card and is not on his work list. He has no Google Scholar profile, so his publication list comes from DBLP, Crossref and the other databases that [DEEP-READING.md](DEEP-READING.md) names. Each skill's Honest Boundary lists its gaps, and `RESOURCES.md` marks unverified leads ⚠️. For Gamrath, every indexed research work has a full or partial card. The 19 skipped rows are talks without transcripts, with the 2024 COPT presolve talk represented by an abstract. Both theses were read at chapter level, with omissions listed in his synthesis and card key [gerald-gamrath card H001 pp. 1, 5] [gerald-gamrath card H012 pp. 1, 5–8]. His publication list draws on DBLP, his ZIB pages and an OpenAlex/HAL addition. No Scholar profile or book material was recorded. His book chapter was read in its ZIB-Report version [gerald-gamrath card H004 TR p. 3]. The [open gaps in his synthesis](gerald-gamrath/references/research/08-deep-reading-synthesis.md#11-open-gaps) list the published versions, appendices and COPT-era evidence outside his cards.
- Tobias Achterberg sits as a guest from the [MILP Team](../milp-team/README.md); his skill, Roundtable Card, paper cards and deep reading are kept by that team ([../milp-team/DEEP-READING.md](../milp-team/DEEP-READING.md)), and his numbers are not counted here.
- Within the field, cut design and selection, conflict analysis, restarts and symmetry have no seat from this team yet. Rothberg's record holds co-signed descriptions or talk remarks on cuts, conflicts and symmetry and no design method of his own [edward-rothberg card D035 pp. 16–18] [edward-rothberg card D047 pp. 62–64] [edward-rothberg card D059 pp. 10–13]; Gamrath's skill names no method of his own on cuts, conflicts, symmetry, restarts, parallel search, LP engines or numerics in the tree, and passes restarts, which reach him by Rothberg's hand-off, on to Achterberg. Branching and presolve now have Gamrath's methods beside Achterberg's playbook. Until Perregaard and Berthold are distilled, Achterberg's playbook covers the other components from his documented designs, Rothberg's playbook adds the co-signed and team records of what Gurobi and CPLEX built, and heuristic measures (Berthold's) and Xpress parallel scaling (Perregaard's) have no seat.
- Gurobi, CPLEX and COPT code is closed: the seated skills give only what a public source shows and never guess current defaults; Gamrath's COPT years since 2020 are known only from four talk abstracts and eight MIPLIB solution records without settings or logs. Figures from vendor talks and webinars are vendor measurements, and most talk evidence rests on automatic captions not checked against the audio.
- Treat every recommendation as a hypothesis to test on your problem.
