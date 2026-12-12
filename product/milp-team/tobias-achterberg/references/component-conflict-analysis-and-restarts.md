# Conflict analysis and restarts
Moved verbatim from references/solver-developer-playbook.md, SKILL.md (TB); later edits are in the git history.

<a id="conflict-analysis-and-restarts"></a>

## 5. Conflict analysis and restarts

### 5.1 Preserve conflict validity across leaves

**What and when** — *Stated.* SCIP 0.79a (2005) learned clauses. [R004 pp. 11–16] *Co-signed.* Gurobi 6.5 retained the whole Farkas row. [R021 pp. 63–64]

**Build it**

1. *Stated.* In SCIP, remove local cuts from the proof LP to learn globally, or restrict the conflict to the subtree rooted at the deepest retained local cut. Reuse at another leaf only inside that scope. [R004 p. 10]
2. Hold the infeasibility ray fixed. Relax local bounds toward global bounds while the proof stays negative. Trace the remaining reasons into first/all first-unique-implication-point clauses and age out unhelpful clauses, longer ones earlier. [R004 pp. 11–16]
3. *Co-signed.* Gurobi 6.5 kept the aggregated Farkas inequality for propagation. [R021 pp. 63–64] *Team, caption.* Distinguish source-row validity from contradiction under local bounds. Workers keep private pools and consult them at later leaves. For propagation conflicts, cancel the latest implied variable with its reason row and try MIR. [T001 18:53–24:01] [T001 25:43–34:40]

**What it gained, what it cost** — *Stated.* On 29 feasible SCIP instances, geometric mean nodes fell from 29,633 to 15,441 but time rose from 257.2 to 297.8 s. Continuing cutoff LPs to optimality was expensive. On 21 ALU instances left after presolve exclusions, geometric mean time fell from 143.1 to 58.6 s. [R004 pp. 15–19]

**Pitfalls and interactions** — *Team, caption.* Gurobi omitted objective-cutoff conflicts because their rows often became dense. [T001 30:15–34:40]

**Test it** — *Inferred.* *A proxy is not a payoff — split the time, then budget*. Table 2 splits feasible-MIP time into basic processing, node switching and conflict analysis [R004 pp. 16–19]. Measure that split by instance class.

### 5.2 Match the restart trigger to the state it discards

**What and when** — *Team, caption.* Gurobi’s 2026 seminar distinguishes presolve, root and tree restarts. [T001 40:24–43:35]

**Build it**

1. After substantial presolve reductions, compact deleted indices and recompute work limits at the new size. [T001 40:24–41:18]
2. At the root, accumulate fixings from reduced costs, strong branching and probing before repeating presolve and the initial LP. [T001 41:29–42:13]
3. On rare sustained frontier growth, discard open leaves and ancestor bases. Incumbents and cuts may carry over. Verify a cut’s original validity scope before reuse. [T001 30:15–34:40] [T001 37:38–43:35]

**What it gained, what it cost** — All restarts off more than doubled geometric mean time in the Gurobi 13 test in §12. Per-site effects unspecified. [T001 43:47–44:58]

**Pitfalls and interactions** — *Stated.* Early SCIP tree restarts failed to help. The thesis root trigger was 5% of integer variables fixed. [H004 pp. 13–14] [D004 p. 174]

**Test it** — *Inferred.* *Knock-out from the default, read in brackets*. The seminar distinguishes three restart sites and reports a knock-out with all restarts off [T001 40:24–44:58]. Disable each site separately and count discarded LP and tree work.

**Not in the record** — Mechanism preserving local-cut validity across a Gurobi restart. [T001 37:38–43:35]



<a id="anatomy-2"></a>

### Conflict analysis in mixed integer programming (Discrete Optim. 4(1):4–20, 2007, DOI 10.1016/j.disopt.2006.10.006)

| Dimension | Finding |
|---|---|
| Origin | *Stated*: a conversation with Novikov during the chip-verification project (THESIS p. x); first code 13 Aug 2003 |
| Why then | *Inferred*: SAT learning was mature (DOI 10.1109/12.769433; DOI 10.1109/date.2002.998262, cited in ZR 05-19); infeasible chip instances; SCIP gave access to duals |
| Key insight | An infeasible or bound-exceeding LP is explained by a few local bound changes found from dual information, which seed a SAT-style conflict graph; bound disjunctions for general integers (THESIS pp. 165–166) [R004 pp. 9–14] |
| Minimum evidence | Infeasible chip instances: nodes −90 %, time −60 %; feasible MIPs: nodes −50 %, time +15 % (ZR 05-19 abstract), on different subsets (card recount): the ALU pair on the 21 instances presolve does not solve, the feasible pair on all 29 [R004 pp. 17, 19]; quote a headline with its subset |
| Abandoned paths | Conflicts as LP cuts; analysing bound-exceeding and strong-branching LPs; the aggressive setting (THESIS pp. 178–181); a Farkas-based IIS heuristic, too slow [R004 p. 11] |
| Reception | Sole author. The 2005 → 2007 reversal (slower, then > 10 % faster) is explained only as implementation details (p. 181), and the thesis gain is against no conflict analysis [D004 pp. 193, 386] |
| Methods shown | Method 6, Method 2, H10 |

([full evidence](research/09-evidence-ledger.md#anatomy-conflict))

