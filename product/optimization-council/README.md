# Optimization Council · Personal Research Advisors

A research-craft skill distilled from the public work of Dimitris Bertsimas, who convenes and leads the repository's five optimization teams (LP, NLP, DFO, MINLP and MILP) as guest delegations. With it come a lead skill, through which he heads those five teams on any question put to them, and a roundtable skill that seats the five delegations on your problem.

Field: cross-team optimization council convened and led by Dimitris Bertsimas (MIT): operations research and optimization across linear, integer and mixed-integer, robust and adaptive, convex/conic/moment, stochastic and dynamic, and data-driven optimization, machine learning and statistics under a modern optimization lens, and analytics applications. His research-craft skill is partitioned by optimization domain (the codes in team.json "domains": LO, IO, RO, CP, SD, ML, DA, HS, AP), each domain mapped to the repository teams it engages; research notes and paper cards tag findings with these codes. The council seats the members of the repository's five teams as guest delegations (team.json "guest_teams": LP Team product/lp-team, NLP Team product/nonlinear-team, DFO Team product/dfo-team, MINLP Team product/minlp-team, MILP Team product/milp-team), and Bertsimas convenes and leads their cross-team discussion. Not represented as voices of their own: stochastic programming as a separate tradition, approximate dynamic programming and reinforcement learning, statistical learning theory, and constraint programming.

This council follows Bertsimas's modern-optimization tradition as its lead (exact LP, conic and mixed-integer models kept in the solver class, robust and data-driven optimization, a bound for every policy, decisions scored against the owner's current rule), with the repository's five teams seated as delegations; stochastic programming as a separate tradition, approximate dynamic programming and reinforcement learning, statistical learning theory and constraint programming are not represented, nor are the neighbours that the delegations' own team files exclude, such as first-order splitting for QP or conic problems, Bayesian or evolutionary blackbox optimization, and polyhedral theory and machine learning for MIP.

## The Team

| Member | Lens · known for | Status |
|--------|------------------|--------|
| [Dimitris Bertsimas](dimitris-bertsimas/SKILL.md) · council lead and convener | **Lens:** start from a decision someone owns and the data held; write it exactly as LP, conic or MIO that stays in the solver class; bound every policy before trusting one; price what matters with one knob; judge decisions against the current rule; re-measure every *intractable*.<br>**Known for:** [*The price of robustness*](https://doi.org/10.1287/opre.1030.0065) with Sim (2004) and the [robust-optimization survey in *SIAM Review*](https://doi.org/10.1137/080734510) with Brown and Caramanis (2011); the [achievable-region method](https://doi.org/10.1007/BF01149167) for queueing control (1995) and [conservation laws and extended polymatroids](https://doi.org/10.1287/moor.21.2.257) with Niño-Mora (1996); [optimal probability inequalities by convex optimization](https://doi.org/10.1137/S1052623401399903) with Popescu (2005); [stochastic and dynamic vehicle routing](https://doi.org/10.1287/opre.39.4.601) with van Ryzin (1991); [best subset selection via a modern optimization lens](https://doi.org/10.1214/15-AOS1388) with King and Mazumder (2016) and [optimal classification trees](https://doi.org/10.1007/s10994-017-5633-9) with Dunn (2017); [from predictive to prescriptive analytics](https://doi.org/10.1287/mnsc.2018.3253) with Kallus (2020); the books *Introduction to Linear Optimization* (with Tsitsiklis, 1997), *Optimization over Integers* (with Weismantel, 2005), *Machine Learning under a Modern Optimization Lens* (with Dunn, 2019) and *Robust and Adaptive Optimization* (with den Hertog, 2022). Boeing Professor of Operations Research at MIT; MIT Vice Provost for Open Learning since 2024. | T3 deep tier ([DEEP-READING.md](DEEP-READING.md)): T3.6 synthesized, T3.7 tightened, one T4 increment, nine domain files. `team_status.py` (2026-10-31): `T3.6 synthesized (12904 words)`; the Domain Map had taken `SKILL.md` to 13,153 words, and a status trim the same day moved the corrections list and two Honest Boundary lists verbatim into the evidence ledger, bringing it back under the 13,000-word budget (12,881); the hand-over lines for `optimization-lead` then added 23 words. On 2026-11-20, by the budget's count, which from that day leaves out the Answer Standard section (`answer_standard.py --words`), `SKILL.md` is 13,000 words: at the limit, not over it |
| [LP Team](../lp-team/README.md) · guest delegation | **Brings:** dual revised simplex engineering inside production LP solvers (hsol, the origin of HiGHS's simplex; parallel dual simplex; LU updates; Xpress, COPT): a technique counts only by its net gain inside a state-of-the-art sparse solver, with its ceiling computed before it is built (Huangfu); simplex and branch-and-cut engineering in COIN-OR Clp and Cbc, devices chosen by model statistics, shipped as guarded defaults and debugged from the instance up (Forrest); production LP and MIP solver measurement and decisions, a gain counted only as dated per-model ratios on screened real models, losses counted (Bixby). Lu times first-order LP on CPUs and GPUs (PDLP, cuPDLP) to the point, basis or ray the caller needs. Galabova checks that LP presolve reductions recover valid primal values, duals and basis statuses in postsolve, times crash to a usable basis and tests shipped HiGHS builds.<br>**Members:** Huangfu, Forrest, Bixby, Lu and Galabova. | All five are at base tier (T1). The T2 roundtable from 2026-11-19 was updated on 2026-11-30. |
| [NLP Team](../nonlinear-team/README.md) · guest delegation (folder `nonlinear-team`) | **Brings:** smooth NLP solver design and theory: interior-point and SQP codes (Ipopt, KNITRO, SNOPT, PCx), quasi-Newton updates (BFGS, L-BFGS), trust-region and regularization methods with their evaluation complexity (LANCELOT, ARC) and the CUTEst test collection, penalty and filter globalization, the homogeneous self-dual IPM and complexity lower bounds; every safeguard tested against a twin without it, on whole collections.<br>**Members:** Curtis, Nocedal, Wright, Ye, Wächter, Gill, Toint, Gould, Fletcher, Nesterov, Robinson. | mixed tier: Curtis and Nocedal deep tier (T3.6 synthesized); the other nine T1 base skill |
| [DFO Team](../dfo-team/README.md) · guest delegation | **Brings:** derivative-free and blackbox optimization, budgets counted in function evaluations: interpolation models in a trust region (COBYLA, NEWUOA, BOBYQA), certified fully linear models, probabilistic models and STORM, direct search with worst-case complexity, MADS, the progressive barrier and NOMAD for unreliable simulators.<br>**Members:** Powell, Conn, Scheinberg, Vicente, Audet. | deep tier: all five T3.6 synthesized |
| [MINLP Team](../minlp-team/README.md) · guest delegation | **Brings:** mixed-integer nonlinear and global optimization: outer approximation, DICOPT and generalized disjunctive programming; NLP-based branch and bound (FilMINT, Minotaur); branch-and-reduce in BARON, judged at defaults on public libraries; GloMIQO and ANTIGONE and formulations of trained models (OMLT); copositive, SDP and SOC relaxations; cut and branch-and-bound theory measured against exact ground truth.<br>**Members:** Grossmann, Leyffer, Sahinidis, Misener, Burer, Dey. | mixed tier: Leyffer, Sahinidis, Misener, Burer and Dey T3.6 synthesized (Leyffer, Sahinidis and Misener also T3.7 tightened; Burer and Dey within the 13,000-word budget, which from 2026-11-20 leaves out the Answer Standard section); Grossmann T3.2 full texts, no cards yet; team layer (T2) run on 2026-11-19, deep reading integrated (T3.8) on 2026-11-20, then again the same day with Sahinidis's cards, and on 2026-11-28 after his second pass (T4 increment, 36 more cards) |
| [MILP Team](../milp-team/README.md) · guest delegation | **Brings:** MILP solver engineering and measurement: exact and certified LP and MILP in the SCIP Optimization Suite (SoPlex, PaPILO, VIPR certificates), like-for-like baselines and MIPLIB 2017, a library built by written rules (Gleixner); column generation, Dantzig–Wolfe reformulation and branch-and-price in GCG, decomposition as a measured bet against the compact model (Lübbecke); the original SCIP, reliability branching, conflict analysis, presolve and the Mcf-separator, with a component kept on by default only where it pays in total time on a broad library (Achterberg); local branching, the feasibility pump, the Benders redesign with in-out root stabilisation, and performance variability read against seeds and a placebo arm (Fischetti). Forrest and Bixby, guests of the MILP Team's own roundtable, sit in the council as LP delegates.<br>**Members:** Gleixner, Lübbecke, Achterberg, Fischetti. | deep tier: all four T3.6 synthesized (`team_status.py`, 2026-11-29); team layer (T2) run on 2026-11-19, deep reading integrated (T3.8) on 2026-11-28; seated in the council on 2026-11-29. Their card index and card batch files hold passages sealed for a later validation, so the council reads their cards through each member's card key |
| [`optimization-lead`](optimization-lead/SKILL.md) | The front door: Bertsimas heads the five teams (LP, MILP, NLP, DFO, MINLP) on any question put to them. He frames it by domain and stage, routes it to the team that settles it (that team's own skill, its roundtable, or a council session), reviews each team's answer against his sign-off rule and writes one answer from theirs | lead |
| [`council-roundtable`](council-roundtable/SKILL.md) | Convenes the council: Bertsimas leads, the guest members your problem needs are seated from the five delegations, and the discussion ends in a plan with each member's sign-off or dissent | roundtable |

Bertsimas's lens is the "Lens (one line)" of his `## Roundtable Card`; "known for" is taken from his `SKILL.md` (Signature Work Anatomy, Sources), with the DOIs of his audited `works.json`. Each delegation's line condenses its members' lenses and known-for lines; each member's own lens is the "Lens (one line)" of the `## Roundtable Card` in that member's `SKILL.md`. Status from `python3 scripts/team_status.py product/<team>` on 2026-10-31, the LP row on 2026-11-30, the MINLP row on 2026-11-21 and the MILP row on 2026-11-29. Guests with paper cards (the five DFO members; Curtis and Nocedal; Leyffer, Sahinidis, Misener, Burer and Dey; Gleixner, Lübbecke, Achterberg and Fischetti) are cited in the roundtable by their cards, with pages where a card rests on a full or partial reading, the MILP Team's read through their card keys; the others are cited through their skills and research notes. No member of the council has a **student mode**; in the DFO delegation, Scheinberg's skill has one (proof playbook, open problems, reading path, pre-meeting review).

## Install (Claude Code)

The council needs its five guest teams installed alongside it. The roundtable seats guest members from the LP, NLP, DFO, MINLP and MILP teams and finds every member, Bertsimas included, as a sibling folder, where it also reads that member's cards and notes (for the MILP Team, only the files each member's skill leaves open). So copy the skill folders of `product/optimization-council`, `product/lp-team`, `product/nonlinear-team`, `product/dfo-team`, `product/minlp-team` and `product/milp-team` into the same skills directory: 37 folders on 2026-11-19, namely the council's three (`optimization-lead`, `dimitris-bertsimas` and `council-roundtable`), the 29 guest members of the five teams, and the five team roundtables. For a team's one-voice answer the lead also uses the NLP and DFO corpus team skills, `nlp-team` and `dfo-team` (folders `teams/nlp-team` and `teams/dfo-team`, each installed on its own; see the corpus note at the top of each). Without them, the lead offers a member view or `discuss <team>` (that team's roundtable).

```bash
# macOS / Linux — global install of the council and its five guest teams
mkdir -p ~/.claude/skills
for t in optimization-council lp-team nonlinear-team dfo-team minlp-team milp-team; do
  for d in product/$t/*/; do
    cp -R "${d%/}" ~/.claude/skills/
  done
done
```
```powershell
# Windows PowerShell
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
foreach ($t in "optimization-council", "lp-team", "nonlinear-team", "dfo-team", "minlp-team", "milp-team") {
  Get-ChildItem "product\$t" -Directory |
    ForEach-Object { Copy-Item -Recurse $_.FullName "$HOME\.claude\skills\" }
}
```

In a checkout that also holds the git-ignored full texts (Bertsimas's `papers/*.pdf` and `txt/`, about 600 MB), the loop copies those too. The skills never need them, since the evidence is on the cards, so copy only the tracked files instead: for each folder, the files `git ls-files -- <folder>` lists. The installs of 2026-11-20 and 2026-11-21 did this, recopying only the folders that had changed (18 on 2026-11-20, the LP, MILP and MINLP roundtables for the first time, then Scheinberg's; 4 on 2026-11-21, after Sahinidis's deep reading): 37 folders installed, 59 MB of tracked files.

Run either from the repository root. `${d%/}` drops the trailing slash, so that macOS `cp` copies each folder and not just its contents; the skills directory is created first, so that the first copy does not become the directory itself. Restart Claude Code so it picks up the new skills. The deep-reading records (`DEEP-READING.md`) and the team READMEs stay in the repository, so links to them from an installed skill work only in a checkout.

The NLP and DFO roundtables share generic triggers ("ask the team", "convene the roundtable", "what would the team do") with each other and with any other team skill you may have installed, so name the one you want ("Optimization Council", "DFO roundtable", "nonlinear-roundtable"); another installed skill that answers to the same team name, such as "DFO team", may take the request first. A guest that is not installed is named and left out, never improvised; Bertsimas's skill without the roundtable says so and gives only the agenda.

## Use

**Ask the teams through their lead** (the front door):

```
> Optimization Lead: our simulator takes two hours per run and has 30 design parameters, which our engineers
  set by hand today. What should we try, and how would we know it beats them?
```

Start with `Optimization Lead:` or `/optimization-lead`: with many skills installed, Claude Code may list a rarely used skill by name only, so its other triggers can go unseen. Bertsimas leads every question put to the teams through `optimization-lead`, in four steps:

1. **Frame and route.** He codes the question by optimization domain and finds the first open stage of his gate: owner and current rule, formulation class, measured tractability, certificate or bound, decision metric. He then routes it by his convener rule (LP engines → LP; continuous, conic, robust nonlinear → NLP; black-box → DFO; global, mixed-integer → MINLP, with mixed-integer linear solver and decomposition questions split off to the MILP Team, which postdates the rule; stochastic and dynamic: no team, marked open).
2. **Team answers.** Each routed team answers as its own agent from its own skill; the answers are kept verbatim, and `show answers` prints them:
   - NLP and DFO answer through their corpus team skills (`nlp-team`, `dfo-team`), and through member views where those corpora have no entry (robust or conic questions, discrete blackboxes); their roundtables run on `discuss <team>`;
   - LP, MILP and MINLP, with no corpus team skill yet, answer through their best-fit members, labelled member views; their roundtables, filled on 2026-11-19, run on `discuss <team>`.
3. **Review.** He signs off ✅ only if the answer names each field asked of it (the current rule or incumbent, a class with a solve-time test, a certificate, gap or bound valid for every policy, the decision metric) or shows that none exists or that only you can supply it; otherwise ⚠️ he names what is missing. A ✅ checks those fields, not the answer's claims.
4. **One answer.** He writes the answer you receive from the teams' answers and his review, as one specialist's memo: the recommendation first, then the model, the protocol sized to your limits, the risk and your open decisions, with each choice between the teams' options stated with the test that decides. The moderator checks it against the team answers before delivering it, and a short Basis says what was checked in the run. Which teams answered, and their full answers, are yours on request (`show answers`, `save`). With timed runs on a synthetic instance and follow-ups, an answer can take an hour or more.

When two or more teams contest the question, he convenes the council (below). A question you address to one team by name ("MILP Team: …", "DFO team: …") first gets one question: should he lead it, or should that team's roundtable take it (the nonlinear one convened by Nocedal); naming a roundtable ("LP roundtable: …") skips the question. Modes: `quick` (no routing checkpoint), `lead only`, `discuss <team>`, `council`, `agenda`.

**Convene the council on a problem:**

```
> Optimization Council: day-ahead commitment of 300 units under wind uncertainty, today a fixed reserve margin. Our robust MIO
  stalls at a 2% gap within the 1-hour limit, and AC feasibility comes only from the operator's black-box power-flow tool.
```

Bertsimas convenes and leads. In full mode (the default) the moderator codes your problem by optimization domain and seats the members named in the rows of the roundtable's seating table that it matches; Bertsimas frames the problem by domain in his opening, and if his codes differ from the moderator's, the moderator offers to add that delegation at checkpoint 2. In agenda mode his skill proposes the items and their seats from the same table, and the moderator checks them. In the challenges he concedes his recorded corrections and blind spots but holds to class preservation, measured solve times and the decision metric, and he signs off only on a plan that names the current rule or incumbent, a class with a solve-time test, a certificate, gap or bound valid for every policy, and the decision metric (otherwise he dissents and names what is missing). Each seated member runs as **its own agent** that reads its own skill file; the main session moderates. You chair the discussion — it pauses at four checkpoints:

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
| `@Bertsimas …` / `@all …` | Ask one member, or every seated member |
| `@LP …` / `@NLP …` (or `@Nonlinear …`) / `@DFO …` / `@MINLP …` / `@MILP …` | Ask a delegation: its best-fit member for the question answers, without being seated |
| `add Audet` / `drop Nesterov` | Change who is seated (Bertsimas always sits) |
| `add DFO` (any team) | Seat that delegation's best-fit member not yet seated |
| `agenda` / `next` | Switch to agenda mode / close the current agenda item and open the next |
| `pursue 2` / `round` | Pick the disagreement / run another round |
| `plan` / `plan item` / `autopilot` | Go to the plan now (in agenda mode, one programme plan) / the current agenda item's plan only / run to the draft plan without stopping |
| `stop` | End the council; keep the transcript |

Anything else you type is passed to the seated members as new information. At the end the moderator offers to save the transcript as a markdown file.

Cost: one agent call per seated member per turn, so a round costs as many calls as there are seats; the moderator says how many agents a step will launch before launching more than 4, and in agenda mode estimates the whole agenda's count at checkpoint 1. Runtimes without subagents fall back to a single-model simulation, and the moderator says so.

**Agenda mode** (Bertsimas as convener, before anyone argues):

```
> Optimization Council, agenda: replace our greedy operating-room scheduler with an exact model; 30 rooms,
  surgery durations learned from 4 years of logs, a hospital simulator that scores schedules, weekly re-planning.
```

Bertsimas drafts the convener's agenda before any delegation argues: 3–5 items across domains. For each item it gives the stages still open, from owner, data and current rule through the impact gate, the formulation class, measured tractability, the knob and its price, and a certificate, gap or bound valid for every policy, to the decision metric and deployment. It also names the delegations that settle each item (LP engines → LP Team; continuous, conic and robust nonlinear → NLP Team; black-box → DFO Team; global and mixed-integer → MINLP Team; and, from the seating table's MILP rows, a MIP solver's components, numerics, decomposition and benchmarks → MILP Team), with the seats taken from the roundtable's seating table, the documented fault line the item touches, and the test that decides it. An item stops at its first failed stage, with the fix. Stochastic and dynamic items engage no delegation and stay open: Bertsimas frames them and names the deciding test, without cross-examination, and they go to the plan's open questions. Approve, edit or drop items at checkpoint 1; each approved item is then argued with its own seats (`next` moves on to the next item), and the plan keeps each item's deciding test.

**Other modes:**

```
> Optimization Council, quick: …                                    # Bertsimas plus 1–2 delegates, straight to plan
> Optimization Council, debate Bertsimas vs Sahinidis: exact MIO or a global solver for our sparse regression?   # two lenses argue one decision
> Use the Bertsimas lens on my robust counterpart and its solve-time table
> How would Bertsimas bound the policy our dispatch heuristic computes?   # a single member directly
```

Say "exit" or "end council" to return to normal mode.

**Technique catalogs.** Each deep-read skill has a `references/technique-catalog.md`. It lists the transferable devices found by reading that researcher's papers in full; [Bertsimas's](dimitris-bertsimas/references/technique-catalog.md) has proof devices (duality and exact reformulation, relaxations and bounds, probabilistic analysis, rounding and tight instances, complexity and counterexamples, dynamic programming with structure kept), design moves, experiment and evaluation protocols, writing moves, domain-specific engineering kept out of `SKILL.md`, and teaching and book design from the open parts of his books. Each entry has a one-line "how to use it" and the paper cards, with pages, that it rests on. Bertsimas's `SKILL.md` points to catalog sections, not entry ids (Method 7 step 1 to §1.2, relaxations and bounds; the "bound does not move" routing row to §1.1). The guests' catalogs sit in their own teams' folders: the five DFO members, Curtis and Nocedal in the NLP Team, Leyffer, Sahinidis, Misener, Burer and Dey in the MINLP Team, and all four MILP Team members. You can also ask for the catalog directly:

```
> Which of Bertsimas's relaxation-and-bound devices fit the routing policy I need to grade?
> Bertsimas lens: which evaluation protocol from his catalog should I use to duel my MIO against the incumbent heuristic?
```

**Domain files.** Bertsimas's skill is partitioned by optimization domain into nine standalone files under [`dimitris-bertsimas/references/domains/`](dimitris-bertsimas/references/domains/), one per code in `team.json`, each mapped to the delegations it engages: [LO](dimitris-bertsimas/references/domains/01-LO-linear-optimization.md) (LP, NLP), [IO](dimitris-bertsimas/references/domains/02-IO-integer-mixed-integer.md) (MINLP, LP, MILP), [RO](dimitris-bertsimas/references/domains/03-RO-robust-adaptive.md) (NLP, MINLP, DFO), [CP](dimitris-bertsimas/references/domains/04-CP-convex-conic-moment.md) (NLP, MINLP), [SD](dimitris-bertsimas/references/domains/05-SD-stochastic-dynamic-queueing.md) (none), [ML](dimitris-bertsimas/references/domains/06-ML-machine-learning-statistics.md) (MINLP, NLP, DFO), [DA](dimitris-bertsimas/references/domains/07-DA-prescriptive-analytics.md) (all five), [HS](dimitris-bertsimas/references/domains/08-HS-heuristic-simulation.md) (DFO) and [AP](dimitris-bertsimas/references/domains/09-AP-applications.md) (all five). Each has the same nine sections, from §1 footprint and timeline to §9 coverage and gaps; §6, the cross-team interfaces, gives for each meeting point with a guest member his position, theirs, how the two relate (an exchange in print, or a contrast of published methods), what is still contested and the deciding test. The MILP Team, seated on 2026-11-29, is in `team.json`'s IO, DA and AP lists but has no §6 meeting point in the files yet, so the roundtable seats it from its own seating rows. The Domain Map in his `SKILL.md` routes a question to its file:

```
> Bertsimas lens, RO domain file: does our budgeted uncertainty set keep the unit-commitment MIO in its class, and which delegation would contest it?
```

**Sessions.** [first-session-2026-10-31.md](first-session-2026-10-31.md) records the council's first session (agenda mode, autopilot to checkpoint 4; about 53,000 words). Bertsimas chose the topic, *the price of exactness*, and set four items, one per delegation then seated, each on a documented fault line:

- what a "why now" speed-up may rest on (LP, FL1);
- what proof time buys a statistical estimator (NLP, FL2);
- what a stopped robust search on a simulator may claim (DFO, FL4);
- where heavier conic rungs stop paying (MINLP, FL5).

Ten delegates sat: Huangfu; Gould, Nocedal and Wright; Vicente, Audet and Conn; Sahinidis, Burer and Dey.

The first run left out the challengers' turns (Sahinidis on items 1 and 2, Conn on item 3, Dey on item 4), so they were run afterwards. The programme plan was then revised (v2) and signed again. Six members signed, two of them on conditions v2 does not yet meet; five dissented, each stating the condition under which they would sign.

Three checks are recorded, and every flagged claim is annotated where it stands:

- a first verification;
- a second verification of the challengers' round and v2;
- a census of all 271 card citations of the first run.

The plan only designs its deciding tests: none was run, and approving it at checkpoint 4 is yours.

## Resources

The council's own member has a folder that keeps track of the resources behind that skill; each guest's folder lives in its own team, with the same layout at that member's tier.

```
dimitris-bertsimas/
├── SKILL.md                             # Parts Map, method steps, Domain Map, Roundtable Card and decision rules
├── layout.json                          # rebuild the original text with scripts/skill_layout.py assemble
└── references/
    ├── method-records.md                # evidence and qualifications for all seven methods
    ├── anatomies.md                     # cases SW3–SW6 (SW1 and SW2 remain in SKILL.md)
    ├── profile.md                       # trajectory, academic lineage and mentor voice
    ├── sources.md                       # sources appendix
    ├── technique-catalog.md             # transferable devices from the papers, each with card pages
    ├── domains/
    │   ├── 01-LO- … 09-AP-*.md          # nine domain files, one per team.json code, nine sections each
    │   └── work-domains.json            # the domain tags of every indexed work and book item
    ├── research/
    │   ├── 01- … 06-*.md                # six research notes (publications, stated method, process
    │   │                                #   evidence, mentorship, critique, trajectory)
    │   ├── cards/<batch>.md             # paper cards: D1–D8, method links, verified quotes, page refs
    │   ├── cards/<batch>.digest.json    # the same cards, machine-readable
    │   ├── 07-paper-cards.md            # card index: one row per work, read level, methods linked
    │   ├── 08-deep-reading-synthesis.md # patterns, promotions and corrections drawn from all cards
    │   ├── 09-evidence-ledger.md        # full evidence behind each SKILL.md item
    │   └── 10-claim-audit.md            # sampled claim-to-card audits and their fixes
    └── sources/
        ├── RESOURCES.md                 # tracker: every source, verified ✅ or lead ⚠️, where it was used
        ├── publications/
        │   ├── works.json               # complete publication list, cross-checked (DBLP, Crossref, arXiv)
        │   └── scholar.md               # the same list, readable, with audit notes
        ├── papers/
        │   ├── INDEX.md                 # every work: full-text status, role, read level
        │   ├── abstracts.json           # abstracts (arXiv / Crossref / chased)
        │   ├── abstract-sources.json    # where each chased abstract came from
        │   ├── book-leads.json          # links to the open parts of his books (T4)
        │   ├── *.pdf                    # open full texts (git-ignored)
        │   └── txt/                     # extracted text with [[page N]] markers (git-ignored)
        ├── talks/                       # the 2014 MIT Sloan oral history transcript
        ├── essays/                      # methodology writings, surveys (none yet)
        ├── software/                    # notes on the researcher's software and code (none yet)
        └── private/                     # git-ignored; only its README is tracked
```

The technique catalog, `domains/`, `cards/`, 07–10, `publications/` and `papers/` come from the deep reading and the council's domain layer (see [DEEP-READING.md](DEEP-READING.md)); a base-tier skill, as several guests have, has only `SKILL.md`, the notes 01–06 and `RESOURCES.md`. A member with a student mode also has `proof-playbook.md`, `open-problems.md` and `reading-path.md` under `references/`. No `private/` folder is ever published.

To add a resource later, add a row to that researcher's `RESOURCES.md` and drop the file into the matching folder. If the resource changes a method, update the research note and `SKILL.md`. To add a paper's full text, follow "How to extend" in [DEEP-READING.md](DEEP-READING.md).

This council is configured by [team.json](team.json): its `guest_teams`, its `domains` (the nine codes, each with the teams it engages) and its `chase_hints`. To build another team like it, or to update this one, use the generic kit in this repository (`scripts/new_team.py`, the saved workflows in `scripts/workflows/`): see the [research-team playbook](../../references/research-team-playbook.md).

## Honest Boundary

- These are simulated lenses built from public work, not the researchers' own views.
- The research started from web search results in October 2026 (research notes of 2026-10-28). On 2026-10-29 it was deepened by reading Bertsimas's publications in full or in part wherever an open copy exists; the nine domain files followed the same day, claim audits on 2026-10-29 and 2026-10-31, and the Domain Map on 2026-10-31. Coverage, from his `papers/INDEX.md` (details in [DEEP-READING.md](DEEP-READING.md)):

  | Researcher | Works indexed | Read in full / in part | Abstract or metadata only (incl. unreadable) | Skipped (not the author's, or not research) |
  |---|---|---|---|---|
  | Bertsimas | 751 | 413 / 59 | 119 | 160 |

  Works without an open full text are known from their abstract or metadata only. These include the bodies of all eight of his books (*Introduction to Linear Optimization*, *Data, Models, and Decisions*, *Optimization over Integers*, *The Analytics Edge*, *Machine Learning under a Modern Optimization Lens*, *Robust and Adaptive Optimization*, *Queueing Theory: Classical and Modern Methods* and *The Analytics Edge in Healthcare*), the 2026 robust-optimization retrospective with den Hertog and part of the 1990s achievable-region series. What is openly available of the books was read in a T4 increment and carded apart from the table (21 items): the 1997 preface as the publisher serves it, publisher pages, four printed contents lists, the 1997 textbook's errata sheet (last updated 2021), four reviews, his own books pages, the 1992 printing of the simulated-annealing review and the 2009 syllabus of his course 15.093J. The 2014 MIT Sloan oral history, read in full for the research notes, is not an indexed work and is not counted. The table covers the council's own member only; each delegation's coverage is in its own team's `DEEP-READING.md`. Each skill's Honest Boundary lists its gaps, and `RESOURCES.md` marks unverified leads ⚠️.
- Bertsimas as convener and chair is a construct of this council (his skill's Honest Boundary), designed from his methods and marked [inferred] in its Activation Rules; his role as head of the five teams (`optimization-lead`) extends that construct [inferred]; in 2014 he said he meets each student one on one and holds no whole-group meetings (his note 02, O10). His lens transfers to models and bounds (class, knob, bound, baseline, decision metric), not to the internals of commercial solvers (his skill's How to Use, "Domain fit"), and the inside of commercial solvers (presolve, cut selection) is one of his Roundtable Card's blind spots.
- Guests speak only through their own skills, at their own team's tier: the lead never voices a guest member. Stochastic and dynamic optimization (SD), his thesis domain, engages no delegation in `team.json`, so its agenda items stay open.
- The LP, MINLP and MILP teams' roundtables were filled on 2026-11-19 (the MILP one integrated with its members' paper cards on 2026-11-28), after the council's six fault lines were drawn: FL1–FL6 do not cite those teams' fault lines. Questions inside those solvers go to those roundtables or to the member skills (Huangfu, Forrest, Bixby, Lu and Galabova; Sahinidis, Dey and Leyffer; Grossmann and Leyffer; Achterberg, Gleixner, Lübbecke and Fischetti).
- The MILP Team was seated on 2026-11-29 as the fifth delegation, with four seating rows of its own, seats in three earlier rows and a side of FL1 (Gleixner, Fischetti). Its members' skills close their card index, card batch files and some research notes, which hold passages sealed for a later validation, so the roundtable reads their cards only through each member's card key and the pages their open files cite. Forrest and Bixby, guests of the MILP Team's own roundtable, sit in the council as LP delegates.
- The roundtable's six numbered fault lines are not the whole carded record: three carded critiques of his work in guest members' papers (Scheinberg's co-authored paper on optimal trees for categorical data; Burer's on the budget model for the interval TSP and on moment-based sets) are kept in his domain files' §6, and the roundtable's Honest Boundary lists them. A fourth carded exchange runs the other way: his co-authored 2016 study of robust reformulation against cutting planes answers Fischetti and Monaci's 2012 one; it is in the roundtable only (Step 3 and Honest Boundary), in none of his domain files.
- Powell (d. 2015), Conn (d. 2019) and Fletcher (d. 2016), in the DFO and NLP delegations, are historical lenses; their skills reflect work up to then.
- The first session ([first-session-2026-10-31.md](first-session-2026-10-31.md)) designs its deciding tests and runs none. Its numbers come from the cards, notes and documentation it cites, and the claims its checks could not confirm are annotated in place.
- Treat every recommendation as a hypothesis to test on your problem.
