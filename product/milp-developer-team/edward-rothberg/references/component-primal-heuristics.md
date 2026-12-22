# Primal heuristics
Moved verbatim from references/solver-developer-playbook.md, SKILL.md (TB); later edits are in the git history.

<a id="primal-heuristics"></a>

## 5. Primal heuristics

### 5.1 RINS

**What and when** — *Co-signed* with Danna and Le Pape (ILOG, 2003–05) [D037 pp. 5–6] [D040]; Bixby, a co-panelist, credits him with a major role (*team, caption*). [T005 37:11–37:34]

**Build it**

1. Fix the integer variables on which incumbent and node LP agree; solve the rest as a sub-MIP under a 1,000-node limit. [D037 pp. 5–7]
2. Call it every 100 nodes rather than at every node, so that consecutive sub-MIPs differ. [D037 pp. 6–7]
3. Remove the fixed variables so the sub-MIP shrinks. [D037 p. 12] [D047 p. 21]

*Patent*, the 2019 application US 2019/0286993 A1 describes an enhanced RINS for security-constrained unit commitment. [D057 pp. 28–29]

1. Run each RINS sub-MIP in a separate process while the main branch-and-bound tree continues, with multiple sub-MIP processes able to run in parallel. [D057 pp. 28–31] The main process sends a feasible solution and the current relaxation solution to an idle worker, and workers return new incumbents to the main process. [D057 pp. 30–31]
2. Make a security constraint lazy when the relative slack at the feasible solution used to construct the sub-MIP reaches a configurable threshold, typically 20% in the application. [D057 p. 30] Bring the constraint into the sub-MIP if a candidate incumbent violates it. [D057 p. 30]
3. In the relaxed subproblem, fix a generator’s commitment binary at time t only when the feasible solution and the relaxation agree with each other at all three times t−1, t and t+1 for that generator. [D057 p. 30] This can let a generator’s startup or shutdown move by one time period. [D057 p. 30]
4. Use the feasible solution that defines the neighborhood as the sub-MIP’s MIP start and set time, node and thread limits. [D057 pp. 30–31] The application gives typical limits of 180 seconds, one node and four threads. [D057 p. 30]
5. The minor subproblems reuse those limits. [D057 p. 30] Start the first from the feasible solution that defines the neighborhood and each subsequent one from the preceding subproblem’s incumbent. [D057 pp. 30–31] At level 1, fix every discrete or continuous variable on which the minor subproblem’s MIP start and the current relaxation agree. [D057 p. 30] At level 2, fix discrete variables and virtual or dispatchable demand bid energy variables whose values agree between the minor subproblem’s MIP start and the original neighborhood-defining feasible solution. [D057 p. 30] At level 3, compare the minor subproblem’s MIP start with the original neighborhood-defining feasible solution. Fix agreeing discrete variables and agreeing virtual or dispatchable demand bid energy variables whose bound widths are at most the configured tolerance. [D057 p. 30] At level 4, fix all discrete variables. [D057 p. 30] The application gives 1.0 as a typical bound-width tolerance and lets the user choose the sequence of minor subproblems. [D057 p. 30] It reports that the sequence 1, 2, 3, 4 worked best in certain example subproblems. [D057 p. 30]
6. When a worker becomes idle, choose the next feasible solution to pair with the current relaxation by objective value, by a diversity score based on distance to previously searched solutions, or by combining ranks on the two criteria. [D057 pp. 30–31]

**What it gained, what it cost** — Modified CPLEX 8.1 on job-shop models: ratio of the upper bound reached to the best known, 1.110 against 1.304 for default CPLEX on 12 instances; best on 49 of 58 makespan instances. [D037 pp. 10–11, 13] In 2026 he calls RINS by far Gurobi 13's most effective heuristic. [D055 p. 9]

**Pitfalls and interactions** — The sub-MIP's expense does not pay off when solutions are easy to find; it runs at a fixed frequency with no per-model switch-off. [D037 pp. 7, 9]

**Test it** — *The baseline is what the user can already run* (Method 1): the rival at its best, as local branching was re-implemented [D037 p. 6]; score best solution in a time limit, improvement of a given solution and time to diversify. [D040]

*Co-signed*, the random earliness/tardiness tests ran the MIP variants in modified ILOG CPLEX 8.1 on a 1.5 GHz Pentium IV running Linux, with a 20-minute CPU limit and 30 instances at each due-date looseness. [D037 pp. 7–8] At looseness 1.5, RINS took longer on average than default CPLEX on the 13 easiest instances proved optimal by all four MIP variants, with mean proof times of 8.26 s for RINS, 4.83 s for default CPLEX, 4.28 s for guided dives and 275.77 s for the authors’ local branching implementation. [D037 pp. 6, 8–9] On the larger common set of 26 proofs by default CPLEX, RINS and guided dives at looseness 1.5, the means were 65.32 s, 22.45 s and 14.33 s, respectively. [D037 pp. 8–9]

At looseness 1.3, RINS proved 24 of 30 optimal, compared with 7 for the authors’ local branching implementation. [D037 pp. 6, 8] On the seven instances at that looseness proved by all four MIP variants, mean proof time was 28.36 s for RINS, 134.93 s for default CPLEX, 112.79 s for guided dives and 456.86 s for local branching. [D037 pp. 8–10] On the 23 still-open instances at looseness 1.0, the geometric mean of attained cost divided by best known upper bound was 1.374 for RINS, 2.106 for default CPLEX, 1.437 for guided dives, 4.115 for local branching and 3.579 for CRS-All. [D037 pp. 8–9]

For an unfamiliar job-shop instance with earliness and tardiness costs, the authors propose running CRS-All, a hybrid of constraint programming and MIP, briefly at the root to see whether it can solve the cost-relevant subproblem and extend that solution to a full feasible schedule. [D037 pp. 7, 13] If optimality remains unproved, they propose running RINS on the job-shop MIP. [D037 p. 13] In the 20-minute random-set runs, CRS-All proved optimality on 7 of 30 instances at looseness 1.0, where the other tested proof-capable methods proved none, and on all 30 instances at each of looseness 1.3 and 1.5. [D037 pp. 7–8] Every CRS-All proof finished at the root. [D037 p. 9]

**Not in the record** — The 2005 paper's protocol (abstract only). [D040]

### 5.2 Solution polishing

**What and when** — *Patent*, sole inventor, filed at ILOG in 2006 [D058 p. 1]; a 2007 paper, read by abstract. [D042]

**Build it**

1. Pool the best distinct solutions (15, say), optionally only those differing in at least k integer variables. [D058 pp. 9–10]
2. Mutation: fix a random fraction f of a seed's integer variables; solve the sub-MIP under a node limit L. [D058 p. 10]
   Draw a mutation seed at random, or draw two or more candidates at random and use the one with the best objective. [D058 p. 10]
3. Adapt f from 50%: nothing or worse, raise it; only the seed's value, lower it; better, keep it; carry f across calls. [D058 pp. 10–11]
4. Combination: fix what two parents agree on, the second drawn among better solutions. [D058 pp. 10–11]
   Draw the first parent at random from the pool. [D058 pp. 10–11]
5. Admitted solutions join at once. Call about every 100 nodes, mutation first, so one incumbent suffices. [D058 pp. 10–12]
   In the preferred embodiment, the user sets M mutation steps and C combination steps per pass. [D058 pp. 10–12]
6. Reject an offspring already in the pool. [D058 pp. 10–11] If the pool is full, admit a distinct offspring with a better objective than the worst member and normally replace that member. [D058 pp. 10–11] If the pool is full and a distinct offspring ties the worst objective, either replace a pool member or discard the offspring. [D058 p. 11]

*Patent*, the 2019 security-constrained unit commitment application generates neighboring security-constrained economic dispatch problems by changing one out-of-money generator at a time to its profit-maximizing commitment while keeping the other commitments fixed. [D057 p. 35] Take the union of the original and neighboring out-of-money sets to identify which generators may change commitment in the reduced MIP. [D057 pp. 35–36] Take the intersection of the original and neighboring lazy transmission-constraint sets, so a row stays lazy only if every dispatch in the neighborhood marks it lazy. [D057 pp. 35–36]

**What it gained, what it cost** — The solution-polishing patent US 8,924,341 B2 reports no runs. [D058 pp. 7–14] The abstract of the 2007 polishing paper says that the heuristic often finds significantly better solutions on very difficult MIPs. [D042]

**Pitfalls and interactions** — With too few fixed, the sub-MIP may be no easier than the original; it needs a feasible solution. [D058 pp. 7, 10]

Infrequent calls give the tree time to perform substantial search between polishing passes and let the two work together. [D058 p. 10] Frequent calls make polishing operate increasingly independently of standard MIP tree search. [D058 pp. 10, 12]

**Test it** — *Score an optional heuristic by the quality-time frontier* (Heuristic 3).

*Inferred* from the polishing choices in the patent, compare call intervals and mutation and combination counts on the same instances under the same runtime limit, using incumbent objective versus elapsed time. [D058 pp. 10–12] Record the source and time of each new incumbent, following the logging described for the unit commitment optimizer, so the curves can show when the main tree or a polishing pass supplied an improvement. [D057 p. 26]

<a id="fixing-test"></a>

**When an agreement fixing blocks a better point**

*Stated.* Rothberg recalls a CPLEX run on t1717. Of 92 variables equal to one in the reference solution, 31 were zero in every one of the first 100,000 node relaxations. He describes two reasons to seek alternatives to LP guidance, its cost and its ability to suggest useful neighborhoods. Polishing helped certain hard classes but seldom paid across the board in his account. [X001 p. 3]

*Inferred regression test.* Freeze each launch point before building the sub-MIP.

1. Log LP time, incumbent and relaxation, comparison tolerance, original-to-transformed map, node bounds, objective cutoff, actual fixed indices and values, and the sub-MIP stop reason. Use a known better feasible point only for offline diagnosis. Check first whether it satisfies the base subproblem and objective cutoff before adding neighborhood fixings.
2. For a binary point, count how many of its ones never appear above the chosen tolerance in the sampled LPs. Separately count which launched masks exclude the point. A persistent LP zero causes a RINS agreement fixing only when the incumbent agrees and the implementation fixes that variable [D037 pp. 5–6]. A zero LP value with an incumbent one makes a useful negative control. For general integers and aggregated columns, replay actual equalities in the correct space.
3. If one fixing excludes the point, drop just that fixing and check the remaining restrictions again. This tests membership even if a budgeted solver fails to find the point. Excluding one better point does not exclude all improvements. Never use this diagnostic as a pruning rule.
4. With the reference hidden, compare the original rule, mutation from the same incumbent and a no-call control at matched horizons. Match neighborhood work limits, record realized work, accepted improvements and time lost to failed calls. Keep a separate proof-time column. A trial with no incumbent cannot test either improvement operator.


**Not in the record** — The 2007 polishing paper’s computational evaluation [D042], which CPLEX release first shipped polishing and whether it kept the patent’s settings. That it shipped is *observed*: later papers use polishing as a CPLEX switch ([05 §1.2](research/05-peer-critique.md)), and IBM's CPLEX 22.1.1 parameter reference lists a polishing time, now deprecated, whose default was zero, no polishing ([IBM](https://www.ibm.com/docs/en/icos/22.1.1?topic=parameters-time-spent-polishing-solution-deprecated)).

### 5.3 A PDHG root under the existing heuristics

**What and when** — *Stated*, a modified Gurobi 13 (2026): PDHG without crossover through the end of the root cut loop, under nearly all 52 heuristics. [D055 pp. 5, 7, 9]

**Build it**

1. Keep sub-MIP heuristics on the default LP; their models are much smaller. [D055 p. 13]
2. Disable what PDHG cannot serve: degenerate moves, Gomory cuts (no basis) and parallel root threads (PDHG takes the cores). [D055 p. 12]
3. Rescale the matrix after each cut round; keep εrel = 1e-6, since at 1e-4 the 2-norm test absorbs new cuts' violations. [D055 p. 13]
4. Noisy duals give valid, possibly weaker bounds when every variable is boxed. [D055 pp. 10–11]
5. Discard heuristic solutions that violate constraints. [D055 p. 13]

**What it gained, what it cost** — Showcases: 64-core EPYC against RTX PRO 6000. [D055 pp. 6, 16–18] On 87 MIPLIB 2017 models with 100–10,000 s roots, no aggregate advantage, about 20 improved. [D055 p. 15] Cumulative switch-offs on the baseline: mean gap 1.1% → 3.5% (root threads off) → 3.6% (degenerate moves) → 3.8% (Gomory), 82–87 models with incumbents, inclusion conditioned on a baseline incumbent. [D055 p. 14] Over 68 models, PDHG at 50,000 s: baseline 0.8%, degraded baseline 3.3%, PDHG 4.9%. [D055 p. 14]

**Pitfalls and interactions** — Heuristic mode only: reduced-cost fixing from noisy duals can be invalid, tolerated as step 5 discards violating solutions; default-LP sub-MIPs may not suit enormous MIPs; most MIPLIB roots are many easy LPs, where PDHG has little to gain; a PDHG solution can ignore many pairwise rows x1 + x2 ≤ 1 within its tolerance. [D055 pp. 3, 13, 15]

**Test it** — *Accuracy is part of the result* (Method 5): the degraded baseline isolates accuracy. [D055 p. 14]

*Stated*, several Gurobi heuristics found solutions in the integrated PDHG approach, and a heuristic Rothberg describes as obscure found the best solution on the customer model. [D055 p. 15] Rothberg took that spread of sources as evidence that a monolithic PDHG heuristic would likely miss many of the incumbents. [D055 p. 15] *Inferred* from that attribution, log the heuristic that finds each incumbent and tabulate the sources to see how broadly the integrated approach draws on its heuristics. [D055 p. 15]

**Not in the record** — How many models PDHG speeds up at the root. [D055 p. 15]

### 5.4 Guided dives

**What and when** — *Co-signed*, Danna, Rothberg and Le Pape studied guided dives with ILOG CPLEX on job-shop scheduling in 2003 and described the method in their 2005 RINS paper. [D037 pp. 1, 6–7] [D040]

**Build it**

1. After selecting the branching variable and creating its two children, visit the child whose bounds allow that variable to take its incumbent value. [D037 p. 6]
2. Apply the rule within the existing MIP tree, without constructing or recursively solving a sub-MIP. [D037 p. 6] [D040]

**What it gained, what it cost** — In the 2003 job-shop study, guided dives ran with otherwise-default settings in modified ILOG CPLEX 8.1 on a 1.5 GHz Pentium IV running Linux. [D037 pp. 6–7] On the 30 random earliness/tardiness instances at looseness 1.0, after 20 minutes of CPU time the geometric mean of the ratio of attained cost to best known upper bound was 2.543 with guided dives and 4.503 with default CPLEX. [D037 pp. 7–9]

On the 12 job-shop instances from the genetic algorithms literature, the geometric mean of the attained upper bound divided by the best known upper bound was 1.182 with guided dives under a two-hour limit, between the values for RINS and default CPLEX. [D037 pp. 7, 10–11] On 58 OR-Library job-shop makespan instances under a 20-minute limit, the geometric mean of the upper bound divided by the best known lower bound was 1.058 with guided dives, 1.078 with default CPLEX and 1.045 with RINS. [D037 pp. 7, 13] Across the job-shop benchmarks, the authors concluded that guided dives and RINS improved on pure MIP and local branching, with RINS the strongest MIP strategy overall. [D037 p. 14]

The 2005 journal abstract reports that both guided dives and RINS outperform default CPLEX MIP and local branching across several metrics on very difficult MIPs, and identifies RINS as the more effective of the two. [D040]

**Pitfalls and interactions** — Changing the order of node exploration can reduce the number of proofs. [D037 p. 10] At looseness 1.3, guided dives proved 13 of 30 optimal within the 20-minute CPU limit, compared with 14 for default CPLEX. [D037 pp. 7–8, 10]

*Patent*, the background to Rothberg’s polishing patent identifies guided dives, RINS and local branching as methods that often yield pools with limited diversity because they explore around a given feasible solution. [D058 p. 8]

**Test it** — *The baseline is what the user can already run* (Method 1). Against default CPLEX MIP and local branching, measure the best integer solution quality within a time limit, the ability to improve a given integer solution of either good or poor quality, and the time to diversify to a new solution. [D040]

**Not in the record** — The journal abstract gives no per-metric figures, instance list, hardware or benchmark protocol. [D040]



<a id="anatomy-miph26"></a>

### Using a MIP Solver as a PDHG-Based MIP Heuristic (arXiv:2607.14483, v1 July, v2 September 2026), sole author
| Dimension | Content |
|---|---|
| Origin | What happens if a state-of-the-art MIP solver's LP solver is replaced by PDHG? [D055 p. 2] |
| Why then | PDHG ships in Gurobi 13 |
| Key insight | PDHG under nearly all existing heuristics, not a monolith; sub-MIPs keep the default LP [D055 pp. 1, 13, 15] |
| Minimum evidence | Phase test on 1,065 models [D055 pp. 6–7]; degraded-baseline control [D055 p. 14] |
| Abandoned paths | The monolith [D055 p. 15]. v1 disabled LP-heavy heuristics as about ten times costlier; v2 calls the costs comparable and re-enables them, **no reason given** (v1 compared on arXiv; only v2 carded) |
| Reception | Gurobi 14.0 lists a PDHG-based MIP heuristic (G14); no overall advantage on 87 models, about 20 improved [D055 p. 15] |
| Methods | M3, M4, M5, M2, H3, H9 |

([full evidence](research/09-evidence-ledger.md#anatomy-miph26))



<a id="anatomy-rins-polishing"></a>

### RINS (Math. Program. 102(1):71–90, 2005, DOI 10.1007/s10107-004-0518-7), with Danna and Le Pape, and polishing (INFORMS J. Comput. 19(4):534–541, 2007, DOI 10.1287/ijoc.1060.0189; US 8,924,341 B2)
| Dimension | Content |
|---|---|
| Origin | RINS: ILOG work with Danna [D037 pp. 1, 15]; Bixby says he played a major role [T005 37:11] (observed). Polishing: unproven final solutions, pools short of diversity, genetic algorithms losing linear feasibility [D058 pp. 7–9]. In his account, RINS suggested cheap subproblems, Shaw’s talk suggested searching without a relaxation, and evolutionary methods suggested diversification [X001 p. 3] |
| Why then | *Inferred*: the solver had become fast enough to be its own search engine; hybrids said to beat MIP re-tested on improved solvers [D037 p. 3] |
| Key insight | Fix where incumbent and relaxation agree and solve the rest [D037 pp. 5–6]; mutation and combination as sub-MIPs with an adaptive fixing fraction and a steady-state pool [D058 pp. 10–12] |
| Minimum evidence | RINS companion: every 100 nodes, node limit 1,000, default CPLEX and a stronger local branching as baselines, losses on easy instances printed [D037 pp. 6–10]; RINS05's own evaluation unread [D040]; the patent reports no runs [D058] |
| Abandoned paths | Polishing sets itself against others' approaches, domain-dependent fixing and bit-string genetic algorithms [D058 pp. 8–9]; he reports that trying to diversify RINS more aggressively did not work out [X001 p. 3]. He gives no implementation for that attempt |
| Reception | RINS in CPLEX 9 (co-author's summary); critiques under Method 4. Polishing: INFORMS Test of Time Paper Award (PR26); shipped in CPLEX, where later papers use it as a switch (*observed*, [05 §1.2](research/05-peer-critique.md)), its first release not in the record |
| Methods | M4, M1, H7 |

([full evidence](research/09-evidence-ledger.md#anatomy-rins-polishing))

