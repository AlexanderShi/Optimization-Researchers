# Node processing
Moved verbatim from references/solver-developer-playbook.md (TB); later edits are in the git history.

<a id="node-processing"></a>

## 2. Node processing

### 2.1 Propagation loop and probing state

**What and when** — *Team, credited*: with Benjamin Müller, SCIP 4.0 (2017) [H006 pp. 13–14, 74]; probing extensions, 3.2. [H005 pp. 16, 26]

**Build it**

1. Schedule constraint propagation with solver-level marks (`SCIPmarkConsPropagate`/`SCIPunmarkConsPropagate`), not plugin-internal flags; buffer the marks when probing starts, restore them when it ends. [H006 p. 13]
2. Propagate before each node's first heuristic. [H006 p. 13] DURINGLPLOOP success retriggers BEFORELP, and AFTERLPLOOP reruns before BEFORELP if the LP solution changed since its last call. [H006 p. 13] On jumps, coalesce bound events through the new focus node's parent, at most one per bound and none for identical fixings, then emit every change at the new focus. [H006 p. 13]
3. In probing (3.2) allow cut separation, attach objective changes to the probing node for rollback, and propagate against the original objective, as conflict analysis can make probing deductions global. [H005 p. 16]

**What it gained, what it cost** — *Team*, MMM, five seeds, 2 h, a model solved only if all seeds finish, times averaged per model: two more solved, time −2%, nodes −5% on common solves, fastest-to-slowest seed spread 7.6% → 5.5%. [H006 p. 14]

**Pitfalls and interactions** — A pre-root heuristic could change the later search without finding a solution. [H006 pp. 12–13]

**Test it** — *Instrument, parametrize, revert, assert, revalidate* (Hh3): compare pending propagation marks after an unsuccessful probing heuristic call with a run without the call (*inferred* from [H006 pp. 12–13]); seed spread as an outcome (*Control variability*, Hh1).

**Not in the record** — How the gain splits among the changes; the probing extensions' effect.

### 2.2 Replaying a node selector

**What and when** — *Thesis setup and survey.* In a minimization tree with deferred LP evaluation, a newly queued child may have only an inherited or strong-branching lower bound. Its estimate predicts the quality of a reachable integer solution. Selecting successive children can save basis and factorization work [H012 pp. 42–44].

**Build the trace** — *Inferred.* At node creation save the parent, depth, bound and provenance, estimate, pseudocost state and tie key. At selection distinguish three events.

| Event | Thesis setup | Replay question |
|---|---|---|
| Return to the open queue | Best estimate, with best bound every tenth post-plunge selection [H012 p. 45] | Does the counter advance only on such selections? Record it before and after each event. |
| Continue or end a plunge | The survey describes limits on length and a gap test in Achterberg’s approach [H012 p. 45] | Which eligibility or stopping test fired? Keep the same child order while changing this test. |
| Pick a child | The reported rule combines movement relative to the root with inference history by product [H012 p. 46] | Does changing child preference alone alter the start of the next plunge? |

**Regression** — *Inferred.* Queue A and B with certified bounds 3 and 4 and estimates 9 and 6. Best bound selects A. Best estimate selects B. Change the pseudocosts so A would now score 5. Under the thesis’s creation-time convention [H012 p. 45], the stored 9 persists. A live rescore implements a different policy. Snapshot both scores, keep the bound separate, and compare the first divergent selection before comparing whole trees.

**What to measure** — *Inferred.* Hold branch generation and ties fixed for that replay. Then compare the full policies by time to first incumbent, bound trajectory, open-node peak, parent-to-child transitions, LP iterations and refactorizations. A smaller tree can cost more per node. The thesis describes these controls in a survey and uses a hybrid. It provides no isolated speedup for refreshing estimates in this setup [H012 pp. 43–46]. Verify the event counter and update policy in the target revision.

### 2.3 When a heuristic search would close a real node

**Scope** — *Survey.* A learned deletion rule can discard the branch containing an optimum, even if its ranking works well [H012 p. 47]. In the restrict-and-relax search of Guzelsoy and collaborators, extra binary fixings speed up LPs. They can also make the LP value invalid as a bound on the entire node. Branching restrictions stay in force. Limiting the work to undo extra fixings can turn the procedure into a heuristic [H012 p. 51]. These are examples reviewed by Gamrath.

**Counterexample** — *Local construction.* Minimize `x + 2y` with binary variables. A genuine branch sets `y = 0`. The incumbent `(1,0)` costs 1. Temporarily fix `x = 1`. The restricted minimum equals the cutoff, yet restoring `x` admits `(0,0)` with value 0. For the infeasible variant add `x ≤ y` and take the feasible incumbent `(0,1)`. The restricted node is infeasible and the restored node still contains the optimum.

**Test it** — *Inferred.* Give every bound change an owner and lifetime. On a proposed cutoff, require a bound or infeasibility proof for the whole real node. Without one, roll back the heuristic restrictions and dependent inferences, retain valid branch bounds and re-solve. On interruption keep the real node open under its last valid bound. A feasible point can still be submitted after original-space checks. Test a learned ranker first with deletion disabled. Log how many of its proposed deletions would have removed the known witness.
