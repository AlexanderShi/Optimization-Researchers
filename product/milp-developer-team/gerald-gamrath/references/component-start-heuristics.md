# Start heuristics
Moved verbatim from references/solver-developer-playbook.md, SKILL.md (TB); later edits are in the git history.

<a id="start-heuristics"></a>

## 4. Start heuristics

### 4.1 Fix-and-propagate on cliques, variable bounds and locks

**What and when** — *Co-signed* with Berthold, Heinz and Winkler (2015 [H004 TR pp. 1, 3], [MPC 2019](research/09-evidence-ledger.md#card-key) [D010 pp. 3–4]). *Team, credited*. He revised both heuristics in 3.2 [H005 pp. 9, 26], added default Locks in 4.0 [H006 pp. 26, 74], and reworked both in 5.0 [H007 pp. 22, 37], which enabled all three by default. [D010 p. 27]

**Build it**

1. Choose pre-root fixings for propagation [D010 pp. 10–11] using presolve's clique table or variable-bound graph (one node per bound, arcs toward dependent bounds) [H004 TR pp. 4–6], or matrix locks. [D010 pp. 5–7]
2. Experiments called each plugin once at root start. [H004 TR p. 11; D010 pp. 11, 18, 21] Propagate after each fixing. [H007 p. 22; H006 p. 25]
3. Clique (5.0): choose the clique with most unfixed members, fix the cheapest to one and propagate, replacing upfront partitioning. [H007 p. 22] With a member already at one, fix another to zero and propagate. [H012 pp. 205–206] Partitioning alone could cost up to about half a second on some unaffected models. [H004 TR p. 14]
4. Variable bounds: break cycles for topological order and fix to the represented bound or its opposite, propagating further with the latter. [H004 TR pp. 9, 11–12] SCIP 5.0 added clique arcs and objective-restricted variants. [H007 p. 22] DFS visits each implicit clique at most twice (peer arcs, then one return arc, after Achterberg and Wunderling). [D010 pp. 15–16] Skip disconnected, continuous or fixed nodes, or nodes reaching only continuous variables. [D010 pp. 16–17] Five variants run by default. [D010 p. 20]
5. Locks: 4.0 sorts binaries by total locks. [H006 p. 25] The later algorithm picks the unfixed binary with most locks in still-violable rows, fixes toward fewer locks and chooses one on 67% of ties. [D010 pp. 21–22]
6. Run clique, Locks, then variable bounds, so an earlier incumbent gives the costliest call a cutoff. [D010 p. 25]
7. *Withheld* (sealed): post-choice steps and effort limits [D010 pp. 8–10] and the variable-bound activation gate. [D010 p. 20]

**What it gained, what it cost** — *Co-signed*. 2015, SCIP 3.1.1, 495 MMMC, 3,600 s. [H004 TR p. 11] Isolated, solutions on 176/309 affected models, 5.80% of presolve-plus-root time vs 0.30% on 186 others. [H004 TR p. 13] Defaults, 305 vs 300 solved (six gained, one lost). With both structure-based heuristics added to the defaults, shifted solve time went from 340.4 to 328.9 s and time to first solution from 11.3 to 10.6 s. [H004 TR p. 14] 2019 report [D010 p. 1], root-only SCIP 4.0 [D010 p. 11]. Locks found 240 solutions at about 0.5% of root time and variable bounds 172 at about 2.2%. [D010 pp. 20–21, 24] Six seeds, 2,967 pairs, all on vs off: the heuristics found a solution on 58.3%, 1,880 vs 1,863 solved, first-solution time −16.4%, primal integral −10.7%, time −2.4%; 874 hard pairs (some setting solved, one over 100 s) −21.2%, −13.8%, −8.3%. [D010 pp. 25–27] *Team*, 5.0 development test [H007 p. 9]. MIP test set (2 h), time flat, four more solved, first solution −11%, primal integral −3%. [H007 p. 22]

**Pitfalls and interactions** — Calls that find nothing still change the search: on hard pairs without a heuristic solution time fell 3.1%; a rerun without their conflict generation lost about a third of their solve-time gain (set not named). [D010 p. 27; H012 pp. 227–228] *Team*: lock updates through LP rows can miscount a general constraint with several rows, affecting fixing decisions, not correctness. [H006 p. 25]

**Test it** — *Isolate first, then integrate* (Method 5): root-only, one-node runs without shared incumbents [D010 pp. 11, 18], then seeded defaults with primal measures, a hard subset and a conflict ablation. [D010 pp. 25–27]

**Not in the record** — The follow-up mentions the 67% tie experiment without reporting results. [D010 p. 21]



<a id="anatomy-fixprop"></a>

### Structure-driven fix-and-propagate heuristics (SBPH15, DOI 10.1007/978-4-431-55420-2_3; MPC 2019, DOI 10.1007/s12532-019-00159-1; PHD20 ch. 7), with Berthold, Heinz and Winkler *(new)*

| Dimension | Content |
|---|---|
| Origin | Early incumbents let branch-and-bound prune, yet a general solver sees little of the application's structure [H004 TR pp. 4–5]; structure-based start heuristics are among the SCIP 2.1 changes of the SAP account [H009 p. 20] |
| Why then | *Inferred*: presolve already kept the clique table and the variable-bound graph [H004 TR pp. 4, 6] |
| Key insight | "Thereby, fixings are determined based on the predicted impact they have on the subsequent domain propagation." [H004] (abstract): clique table, variable-bound graph and locks choose fixing order and direction [D010 pp. 5–6, 16–17, 21] (DM5) |
| Minimum evidence | All three heuristics on against all off (SCIP 4.0, otherwise default; MMMC, six seeds), on the 874 hard of 2,967 instance–seed pairs: 21.2 % less time to the first solution, 13.8 % lower primal integral and 8.3 % less time [D010 pp. 11, 24–27]; a separate rerun without their conflict generation lost about a third of the time gain, on an instance set the paper does not name [D010 p. 27] |
| Abandoned paths | The conservative, objective-free variable-bound variant, last on every criterion but solution count, left out of the default [D010 p. 20] |
| Reception | Default from SCIP 5.0 [D010 p. 27]; the 5.0 rework of the clique and variable-bound heuristics with mean time flat, four more solves and 11 % less time to the first solution [H007 p. 22]; one of the three thesis methods default in 7.0 [H012 p. 231]; code credited to him: bound, clique and variable-bound heuristics in 3.2, Locks in 4.0, the clique and variable-bound rework in 5.0 [H005 p. 26; H006 p. 74; H007 pp. 22, 37] |
| Methods | M6, M5, M4, Hh2 |

([full evidence](research/09-evidence-ledger.md#anatomy-fixprop))

Decomposition is milp-team's field: the anatomy of Generic Branch-Cut-and-Price (diploma thesis 2010; SEA 2010 with Lübbecke) is in the [ledger](research/09-evidence-ledger.md#anatomy-gcg).

