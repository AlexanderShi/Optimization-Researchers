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

