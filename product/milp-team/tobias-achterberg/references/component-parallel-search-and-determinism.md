# Parallel search and determinism
Moved verbatim from references/solver-developer-playbook.md (TB); later edits are in the git history.

<a id="parallel-search-and-determinism"></a>

## 9. Parallel search and determinism

### 9.1 Order publication by logical work

**What and when** — *Patent.* Achterberg, Junglas and Wunderling’s 2013 IBM grant arbitrates publication by logical work. [D032 pp. 1, 7–9, 11–13]

**Build it**

1. Give each worker a stable ID and work clock. Count attempted reads and writes, using loop iterations times accesses per iteration. [D032 pp. 3, 7–8, 12]
2. When the lock is free, select the smallest queued logical time, breaking ties by worker ID. *Inferred.* Readiness is unresolved if a smaller request arrives later. [D032 pp. 7–9] *Patent.* The LP winner publishes and aborts competitors, excluding later writers. [D032 pp. 8–9, 11–13]
3. Start-heuristic workers lock to fetch jobs, compute unlocked and lock to publish feasible solutions. Abort and collect at initial-LP completion. [D032 pp. 5, 9]
4. After the initial relaxation, run cuts-off branch-and-bound beside the main root cut loop. Synchronize before the main re-solve and on helper incumbents or significant dual-bound improvements. Exchange incumbents, the better global dual bound and globally valid variable bounds. At root-loop completion abort the helper, wait and collect incumbents and the global dual bound. [D032 pp. 9–10]

**What it gained, what it cost** — To reduce main-task waits during root separation the grant proposes advancing the helper clock faster. It supplies neither a scale factor nor a timing study. [D032 pp. 9–10]

**Pitfalls and interactions** — *Team, caption.* Gurobi 9.5 (2021) exposed a whole-solve fixed-work stopping interface. [T006 24:46–29:03] The 6.5 presolve in §1.2 instead orders application after parallel discovery. [R021 pp. 51–53]

**Test it** — *Inferred.* *Instrument first*. The patent orders publication by logical time and describes advancing the helper clock faster to limit main-task waits [D032 pp. 7–10]. Repeat fixed configurations and log publisher, result, logical time and main-task waiting.

**Not in the record** — Late-request protocol and shipment. [D032 pp. 7–13]

### 9.2 Feed idle workers during ramp-up

**What and when** — *Co-signed.* ParaSCIP distributed subproblems (2010) and raced ramp-up searches (2014). [R014 pp. 5–6] [D017 TR pp. 7–11]

**Build it**

1. Broadcast the presolved instance once. Race settings and row/column permutations, restricting random branching to the top two levels. Select the largest dual bound among workers above the open-node threshold (4,000 on ds, 500 on stp3d). [R014 pp. 5–6] [D017 TR pp. 7, 10–11]
2. Redistribute the winner’s open nodes. Receivers reconstruct each subproblem by applying its bound changes to the broadcast model. Fall back to ordinary ramp-up if too few nodes are available. [R014 pp. 5–6] [D017 TR pp. 7–11]
3. Enter collection below p good nodes and exit above 1.5p (default p is half the workers). Poll after bound changes, LP solves, LP changes and incumbent updates. [D017 TR pp. 7–11]

**What it gained, what it cost** — Single-run stp3d comparisons put ramp-down at 77,490 s versus 5,193 s with racing, and speedup from 4,096 to 7,168 cores at 1.34×. [D017 TR pp. 13–14]

**Pitfalls and interactions** — Primitive-only checkpointing saves I/O but may preserve just the root. [D017 TR pp. 8–9]

**Test it** — *Inferred.* *Instrument first*. The report tabulates racing, ramp-up and ramp-down times and reports worker idle ratios [D017 TR pp. 13–15]. Measure those phases and worker idle time separately.

**Not in the record** — Run-to-run variability. [D017 TR pp. 10–18]

