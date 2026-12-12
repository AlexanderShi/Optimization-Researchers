# Node selection and search control
Moved verbatim from references/solver-developer-playbook.md (TB); later edits are in the git history.

<a id="node-selection-and-search-control"></a>

## 7. Node selection and search control

### 7.1 Interleave best estimate with best bound

**What and when** — *Stated.* SCIP (2007) chooses an open leaf and a preferred child separately. [D004 pp. 87–96]

**Build it**

1. Keep bounds and estimates for open leaves. Interleave best estimate with best first at bestfreq=10. The separate weighted hybrid node selector uses ω=0.1. [D004 pp. 87–94]
2. Choose a child by root-LP preference, inference information or the thesis hybrid child score. [D004 pp. 88, 95–96]

**What it gained, what it cost** — SCIP 0.90f’s ten-set study attributes 4% to node selection and 9% to child selection, using set-weighted changes in shifted geometric mean time versus default (positive change means slower). [D010 pp. 17, 21]

**Pitfalls and interactions** — Queue overhead penalized estimate-based selection. Three alternative child rules slightly beat the thesis default. [D004 pp. 94–96]

**Test it** — *Inferred.* *Instrument first*. The thesis identifies a leaf-queue bottleneck and compares child-selection rules [D004 pp. 94–96]. Time leaf-queue operations. Hold the queue rule fixed when comparing child signals across classes.

**Not in the record** — Hybrid child formula (equation 6.2 is identified only). [D004 p. 95]

