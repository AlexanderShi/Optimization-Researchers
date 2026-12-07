# Generic branch-and-price (GCG)
Moved verbatim from references/solver-developer-playbook.md (TB); later edits are in the git history.

<a id="branch-and-price"></a>

## 6. Generic branch-and-price (GCG)

### 6.1 Two solver instances and the pricing loop

**What and when** — *Stated*. TU Berlin diploma thesis (2010), GCG 0.7.0/SCIP 1.2.0.5. [H001 pp. 1, 8, 33, 41] *Co-signed* prototype (Lübbecke, [SEA 2010](research/09-evidence-ledger.md#card-key)). [D001 pp. 1, 4–6]

**Build it**

1. Keep two SCIP instances, original and extended [D001 p. 4]: the original drives the search and delegates its node relaxation to the extended one, which solves the master by column generation; each pricing problem is its own SCIP instance. [H001 pp. 33, 39]
2. A structure file assigns blocks (single-block rows to pricing; linking and convexity rows to the master; without it, branch-and-cut) [H001 pp. 34–35, 40]; linked branch records pair the trees' nodes. [H001 pp. 36–39]
3. Use the pricing interface Gamrath added to GCG, with SCIP as generic default and bounded subproblems (point columns only). [H001 pp. 54–55]
4. Infeasible master: Farkas pricing, visiting problems by descending convexity-row Farkas multiplier, rounds never capped; 0.7.0 adds one column, the first productive problem's optimum; adding all its successful columns tested better and was announced as the next release's default [H001 pp. 56–57, 62, 67–68, 116]. Feasible: reduced-cost pricing by descending convexity dual, a round ending at 100 improving columns, heuristic pricing off, rounds per node unlimited by default. [H001 pp. 49–53, 59–60, 63, 71]
5. Farkas pricing uses Farkas multipliers with zero costs [H001 pp. 49–54]. Within-round caps stop only after finding a column [H001 pp. 56, 59–60]. Exhaustive exact pricing yields the unit-convexity Vanderbeck–Wolsey Lagrangian bound over an optimal RMP and certifies infeasibility or optimality if it finds none [H001 pp. 49–54, 56, 59–60, 62, 122]. With integral objectives stop once the node's dual bound (parent's or best Lagrangian), rounded up, reaches the restricted master's LP value [H001 p. 63]. If the restricted master's LP stops at the incumbent cutoff, price at that dual before pruning: the full master may be better. [H001 p. 64]

**What it gained, what it cost** — *Stated*. Complete sets, defaults, 1 h, GCG vs SCIP solved: coloring 33 vs 12 of 39; p-median 124 vs 101 (derived), final gap 3.0% vs 2.8% (the higher GCG mean came from five cpmp200 runs without an incumbent, charged a 100% gap [H001 pp. 43, 128]); resource allocation 56 vs 5 of 70. [H001 pp. 43, 127–129] Root Farkas (5 min): the first productive problem's successful columns cut time 44%, rounds 25% [H001 pp. 66–67]; in full-tree tests with unaggregated convexification and original-variable pseudocost branching, the variant cut time by 5–12% on the small p-median sets and 4% on coloring, with essentially unchanged times on resource allocation and bin packing. [H001 p. 116] Knapsack pricer (small p-median sets): 220.1 → 84.3 s, time-outs 9 → 1, nodes 461.8 → 515.1 (he suggests one solution per call slows column accumulation). [H001 p. 124] Ablations on the four small CPMP sets: no early stop, time +7%, nodes −9%; no proper-column enforcement, time +1% [H001 p. 125]; all five tested accelerations off, shifted geometric mean time +124% [H001 pp. 125–126], with time-outs affecting how many nodes could be processed. [H001 pp. 125–126]

**Pitfalls and interactions** — *Co-signed*: user-supplied structure, specialised codes expected to win, stabilisation and column pool missing. [D001 pp. 8, 11] *Stated*: on the small p-median and resource-allocation sets, reduced-cost pricing generated several thousand columns per instance at the root on average; after the root, the average ranged from two to six columns per node. [H001 pp. 119–120] The below-root 10% block cap sped up resource allocation and slowed p-median, while dropping the column cap at 10% slowed resource allocation and sped up most small p-median sets. [H001 pp. 115–122]

**Test it** — *Generic inside a maintained framework* (Hh4). *Isolate first, then integrate* (Method 5) [H001 pp. 64–65, 115–116]. *Keep comparisons clean* (Hh5): tune on small sets, compare on complete ones. [H001 p. 41]

**Not in the record** — Automatic structure detection, open in 2010 [H001 p. 134]. GCG credits identify others for 3.2's basis-cut separator and column pool [H005 p. 26], 4.0's changes [H006 p. 74], and 6.0 detection, Benders interface and pricing [H008 p. 37].

### 6.2 Branching and cuts across the decomposition

**What and when** — *Stated*: diploma thesis, chapters 5–6 (2010). [H001 pp. 77–114]

**Build it**

1. Original-variable branching tightens bounds in pricing by default (set on node activation, restored on deactivation; incompatible columns fixed to zero locally); a master row keeps pricing intact but needs its dual in the pricing objective and proper-column enforcement off. [H001 pp. 79–81, 95]
2. Select by pseudocosts fed by a callback after a node's optimal master solve: the parent-to-node dual-bound change updates the branched variable's pseudocost; no strong branching, as master solves are costly. [H001 pp. 94–95]
3. Ryan–Foster when all blocks are identical, aggregated and binary, with set-partitioning master rows and no duplicate columns: two fractional columns in one row and a second row covering exactly one of them select rows i, j, whose pricing variables give SAME x_i^k = x_j^k and DIFFER x_i^k + x_j^k ≤ 1, created at first activation, toggled later, incompatible columns fixed locally. [H001 pp. 85–87, 96–97]
4. On node re-entry check only the columns created since the node's last deactivation. [H001 pp. 92, 97]
5. An extended-instance separator runs SCIP's basis-free SEPASOL callbacks on the mapped optimal master solution, retains both cut forms for future column coefficients and pricing duals, and lets SCIP select stored cuts by strength and numerical stability before repricing, with the adapter off for aggregated blocks [H001 pp. 108–110]. The SEPASOL callbacks cover clique cuts, CMIR, flow cover, multi-commodity flow cuts and lifted knapsack covers. [H001 p. 110] Gomory mixed-integer and strong Chvátal–Gomory cuts need the original basis [H001 p. 109; D001 pp. 7–8].

**What it gained, what it cost** — *Stated*: p-median, pseudocosts vs most-fractional 220.1 vs 439.7 s [H001 p. 98]; bin packing, aggregated Ryan–Foster 6.8 s vs 17.9 s for convexification with original-variable branching [H001 p. 101]; coloring, 65.9 s vs 56.0 s for unaggregated original-variable branching, though Ryan–Foster closed a loose-root instance the other left at the limit [H001 p. 102]; root bounds at least as tight as SCIP's with the same separators, mean gaps better than SCIP's with all, p-median reversals aside. [H001 p. 112]

**Pitfalls and interactions** — Ryan–Foster rows enter the pricing problem: a stable-set pricer absorbs them (an edge for DIFFER, merged nodes for SAME); a knapsack pricer merges items for SAME but may need up to 2^n solves for n active DIFFER decisions; most experiments used the generic MIP pricer. [H001 pp. 55, 87–88]

**Test it** — *State what each deduction certifies* (Hh10); *Instrument, parametrize, revert, assert, revalidate* (Hh3) for re-entry.

**Not in the record** — Strong branching of his in GCG; the later hierarchy is Gaul's. [H013 pp. 72–73, 83]

