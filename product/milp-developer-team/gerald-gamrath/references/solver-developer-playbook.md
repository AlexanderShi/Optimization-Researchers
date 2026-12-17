# Gerald Gamrath · Solver developer playbook

> 2026-12-06, deep-reading tier. Updated 2026-12-12 with thesis §§1.4–1.5 and Appendix B.1. Build branching rules, presolve, start heuristics and branch-and-price in a MIP solver from 22 cited works (two theses, 12 papers, eight ZIB-Reports, six of them release reports [H005 p. 1; H006 p. 1; H007 p. 1; H008 p. 1; H011 p. 1; H013 p. 1]) ([card key](research/09-evidence-ledger.md#card-key)). `[D004 p. 8]` names card D004 and file page 8. `TR` marks report versions (D002, D010, H009 omit it).
>
> *Stated* marks sole-authored work [H001 p. 1; D003 TR p. 3; D004 p. 1; H012 p. 1]. Thesis chapters 2 and 4–7 credit joint work [H012 pp. 53, 85, 129–130, 177, 195]. Other voices are *co-signed*, *team* (release, tutorial or library report, *credited* where it names him), and *inferred* (this playbook's). [SKILL.md](../SKILL.md) methods decide defaults. This playbook describes implementations and results.

## How to use this playbook

- Find a component (sections 1–6, solve order) or a [symptom](#symptoms); **Test it** names the SKILL.md method to run before a default changes (*inferred*).
- Read **Not in the record** first; *withheld* marks sealed card material; limits: section 10.
- Set-level times and nodes are shifted geometric means (source's shifts); release-report figures as reported.

| Component | What it holds |
|---|---|
| [Presolve](component-presolve.md) | Presolve effort tiers, singleton stuffing, dominated columns, clique-table implications, and his presolve results. |
| [Node processing](component-node-processing.md) | Node propagation, probing state, node selection and temporary restrictions. |
| [Branching](component-branching.md) | Fair node counting, strong branching with propagation, lookahead, multi-aggregated variables, cloud intervals and degeneracy-aware hybrid branching, and the measured effects of each. |
| [Start heuristics](component-start-heuristics.md) | Fix-and-propagate on cliques, variable bounds and locks. |
| [Partner project and numerics](component-partner-numerics.md) | The SAP supply-network project and scaling safeguards. |
| [Generic branch-and-price (GCG)](component-branch-and-price.md) | Two solver instances, the pricing loop, and branching and cuts across the decomposition in GCG. |

## 1. Presolve
Moved verbatim to [Presolve](component-presolve.md#presolve); open it before using its steps, quotations or numbers.

## 2. Node processing
Moved verbatim to [Node processing](component-node-processing.md#node-processing); open it before using its steps, quotations or numbers.

## 3. Branching
Moved verbatim to [Branching](component-branching.md#branching); open it before using its steps, quotations or numbers.

## 4. Start heuristics
Moved verbatim to [Start heuristics](component-start-heuristics.md#start-heuristics); open it before using its steps, quotations or numbers.

## 5. Numerics and the partner project
Moved verbatim to [Partner project and numerics](component-partner-numerics.md#partner-numerics); open it before using its steps, quotations or numbers.

## 6. Generic branch-and-price (GCG)
Moved verbatim to [Generic branch-and-price (GCG)](component-branch-and-price.md#branch-and-price); open it before using its steps, quotations or numbers.

<a id="symptoms"></a>

## 7. Symptom → first move

| Symptom (in a developer's words) | Likely component | First measurement | His documented move | Evidence |
|---|---|---|---|---|
| Children beat the predicted bound | Strong-branching trials | Predicted vs realised bound | Propagate in the trial | [D004 pp. 3, 6] |
| A rule cuts nodes, not time | Branching trials | ν, ξ; fair nodes, all-solved | Fair beside raw nodes | [D009 TR pp. 4–7] [H012 pp. 62–63] |
| The branch counts look right, but the aggregate is off | [Branching](component-branching.md#branching) | Apply the correction per run, then aggregate | Compare the individual rows to the shifted means | [H012 pp. 62–67, 265–269] |
| The same pseudocosts lead to a different queue order | [Node selection](component-node-processing.md#node-processing) | Check estimate age and the event that advances the counter | The thesis describes creation-time estimates and post-plunge interleaving | [H012 pp. 44–46] |
| A restricted LP or learned deletion loses a known point | [Search scope](component-node-processing.md#node-processing) | Replay without heuristic fixings or deletion | His survey separates ranking from pruning and limited restoration from complete search | [H012 pp. 47, 51] |
| Full lookahead shrinks trees at high cost | Second-level evaluations | Sandbox time, fair nodes [H012 pp. 103–114] | Shortlist, reuse, pseudocosts, 7.0 option [H012 pp. 107–114, 127]. Grandchild cache | [H011 p. 21] |
| Scores depend on which LP optimum came back | Dual degeneracy | Degenerate final root LPs; rate by depth | Skip zero-gain LPs; reweight hybrid | [H010 pp. 3–7, 23–24, 35–36] |
| Costly low-yield presolve | Presolve scheduling | Time and reductions per presolver [D006 TR pp. 23–24] | Tiers [H005 p. 6]. Less SAP probing | [H009 p. 20] |
| No incumbent before the root LP, or a heuristic that finds nothing still speeds the solve | Start heuristics; their conflicts | Time to first solution, primal integral; time where it found nothing | Clique, Locks, variable-bound fixing; a rerun without its conflicts | [D010 pp. 25–27] |
| A balance row's feasibility changes with row scaling | Feasibility tolerance | One solution before and after scaling | Row-relative check | [H009 p. 18] |
| Branch-and-price time sits in pricing | Pricing solver | Pricing share of time | Specialised pricer behind the interface | [H001 pp. 117, 124] |
| Restricted master infeasible over many Farkas rounds | Farkas pricing | Rounds to feasibility | Order by Farkas multiplier; first productive problem's columns | [H001 pp. 56–57, 66–68] |
| Pricing settings tuned at the root misrank in the tree | Column generation | Columns per round, root vs later | Separate root controls; retest on the tree | [H001 pp. 115–122] |

## 8. How the performance work is organised

- *Stated* (joint chapter): MMM (168), MMMC (496); instance–seed pairs as runs; nodes only on jointly solved runs; oneopt (solved by some variant), hard (oneopt, ≥ 100 s for one) [H012 pp. 54–58]; the immediate task first, then defaults. [H012 p. 230]
- *Team*: Release comparisons (SKILL.md Hh8) exclude inconsistent pairs and bracket slower runs when either solved [H007 pp. 6–8; H008 p. 12; H011 pp. 4–6]. SCIP 5.0 floored times at 0.5 s [H007 p. 7]. Tables measure whole releases. [H011 pp. 5–6]
- *Team*: 4.0 reported the original encoding apart from permutations [H006 pp. 70–71]; `misc/permutationseed` (3.2, credited) [H005 pp. 17, 26]; debug builds with a known optimum, settings-based regression tests. [H002 pp. 18–19, 22]
- *Team, credited*: SCIP 3.2 buffer memory (with Hendel and Pfetsch). [H005 p. 26] Allocation sizes are checked for overflow. [H005 pp. 16–17] Clear buffers start zeroed and must be returned zeroed, so callers that track modified indices can reset just the nonzero entries. [H005 pp. 16–17]
- *Team*: MIPLIB 2010, his first PhD project [H012 p. 3]: 100 permutations of 67 models, max/min time ratios up to 915 [D002 p. 14]; returned solutions checked outside the solver [D002 p. 10]; MIPLIB 2017's Table 1: 76 new instances from his submissions after cleanup. [D012 p. 8]
- *Co-signed*: faster or slower at a 10% threshold [D005 p. 10]; the cards give no numeric pass mark for a default.

## 9. What did not work

- *Stated*: a higher trial-LP iteration cap in hybrid branching (entry 3.2). [D004 p. 12]
- *Co-signed*: multi-aggregated branching on general MIPs (3.4) [D005 p. 12]; *stated* (joint chapter): allopt +5.6% with five orderings. [H012 pp. 188–189]
- *Stated* (joint chapter): full lookahead (3.3), near-tie triggers, and a candidate filter (+13.4% fair nodes versus reuse alone). [H012 pp. 104, 109–111, 114]
- *Team, credited*: variable-bound cycle detection (4.0; [catalog PD6](technique-catalog.md)): only redundant bounds on standard sets, clique arcs too costly; shipped off (`propagating/vbounds/detectcycles`). [H006 pp. 7–9, 74] The search detects cycles at DFS back edges and composes the paths by sign-aware substitution to derive bounds or infeasibility certificates. [H006 pp. 8–9]
- *Co-signed*: cloud sampling inside hybrid branching; fuller domain tightening before sampling. [H010 pp. 29, 34–35]
- *Co-signed*: the conservative, objective-free variable-bound strategy. [D010 p. 20]
- *Stated*: GCG's reused separators, no cuts on four classes [H001 pp. 110–111]; in root Farkas pricing, solving all pricing problems and adding every column that cuts off the dual ray (shifted geometric mean time to a feasible restricted master +602% against the default) [H001 pp. 65–67], unsorted one-column Farkas pricing (95 of 198 instances at the 5 min limit [H001 pp. 66, 68]), one best reduced-cost column (101 of 198 instances timed out, with a 5 min limit or 30 min for resource allocation [H001 p. 71]), one productive problem per round on p-median and resource allocation. [H001 pp. 72–74]

## 10. Limits of this playbook

- **Not in the record** means not on the cards behind the [card key](research/09-evidence-ledger.md#card-key) (his 2023–24 COPT presolve talks are uncarded abstracts); entries are SCIP and GCG code of 2010–2020, not current defaults.
- Read in part: both theses, D003, D006, D009, H013; nine papers only as reports, preprints or manuscripts (card key).
- SCIP 3.2 and 7.0 name Gamrath's contributions by component. [H005 p. 26; H011 pp. 39–40]
- Left out: 4.0's enforcement of non-LP relaxations (with Gally and Müller; [catalog DM16](technique-catalog.md)) [H006 pp. 14–15, 74] and the 3.2 bound heuristic (integers at lower or upper bounds, then an LP) [H005 pp. 8, 26], unmeasured. SoPlex 4.0's two-variable-equality presolver (with Miltenberger) helps standalone solves because SCIP already implements the reduction [H008 pp. 21, 37]. On the standalone LP sgpf5y6, total solve time went from 718 s in SoPlex 3.1 to 22 s in SoPlex 4.0. [H008 p. 21] Reoptimization (mainly Witzig's) and SCIP-Jack (mainly Rehfeldt's) [H005 p. 26].
- Credits to others: 4.0 conflict experiments and parallelization [H006 p. 74], 6.0 separation and symmetry [H008 p. 37], 7.0 clairvoyant restarts [H011 p. 40], 8.0 cut selection and UG [H013 pp. 82–83]. Gamrath's integrations: probing cuts (2.1) [H005 pp. 16, 26] and GCG's separator adapter (6.2) [H001 pp. 109–110]. Entries 5.1–5.2 record the SAP partner project. [H009 pp. 4, 18–21] SKILL.md's hand-offs apply.
- Four items of his record are sealed for a later validation; none of their points appear here, nor designs resting only on them (*withheld* marks where an entry stops).
