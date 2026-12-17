# Branching
Moved verbatim from references/solver-developer-playbook.md, SKILL.md (TB); later edits are in the git history.

<a id="branching"></a>

## 4. Branching

### 4.1 Budget reliability and hybrid branching

**What and when** — *Co-signed,* SIP (2004) tested directional reliability. [R002 pp. 6–7] *Stated,* SCIP (2007) budgeted trials. [D004 pp. 78–80] *Team, caption,* Gurobi 10.0 (2022) retuned probes. [T007 12:51–15:28]

**Build it**

1. *Co-signed.* In SIP, scan by descending pseudocost score. Probe when min(down count, up count) falls below threshold, updating histories and score. Count score updates without improvement, reset on a new best and stop at the look-ahead limit. [R002 pp. 4, 6–7, 12]
2. *Stated.* Thesis SCIP capped candidates at 100, look-ahead at eight and trial iterations at twice the running mean LP iterations, clipped to [10,500]. Budget half the LP iterations plus 100,000. Reduce reliability linearly from eight to one, then to zero on budget exhaustion. [D004 pp. 78–80]
3. For weak objective signals, score directional gains by max(q⁻,10⁻⁶)·max(q⁺,10⁻⁶). For the hybrid, divide each signal by its running average and map x to x/(1+x) before weighting. Zero inference, conflict and cutoff weights recover reliability branching. [D004 pp. 76, 81–84]
4. *Team, caption.* In 10.0 skip symmetric candidates already tried. Equal gains follow for completed symmetric trials, while pivot-limited probes may truncate. Propagate bounds, cliques and SOS before each child LP and retune frequency. [T007 12:51–15:28]

**What it gained, what it cost** — *Co-signed.* On 24 SIP instances, geometric mean times were 283.4 s (pseudocost), 504.4 s (full strong), 170.5 s (reliability eight, look-ahead four). [R002 pp. 17, 19] *Stated.* SCIP’s hybrid beat strong-initialized pseudocost by 8% overall but lost 5% on fc and gained 55% on alu. [D010 pp. 17–18]

**Pitfalls and interactions** — *Stated, caption.* The 2023 interview mentions implication counts, observed LP-value history and Mark Turner’s tableau-row Gomory violation as a late choice. [T002 53:43–56:55]

**Test it** — *Inferred.* *Nest the incumbents in one parameter family and sweep it*. The thesis nests rules at reliability 0, 1 and ∞ and recovers reliability branching with zero secondary weights [D004 pp. 78–84]. The SIP study compares nodes and time across rule settings [R002 pp. 11–14]. Include zero secondary weights and both trial endpoints. Count pivots and nodes, and measure time.

**Not in the record** — Gurobi’s production weights, full ordering and retuned trial limits. [T002 53:43–56:55] [T007 13:31–15:28]



<a id="anatomy-1"></a>

### Branching rules revisited (Oper. Res. Lett. 33(1):42–54, 2005, DOI 10.1016/j.orl.2004.04.002), with Branching on History Information (ZIB-Report 02-32, 2002)

| Dimension | Finding |
|---|---|
| Origin | *Stated*: the CS diploma project's learners inside SIP (2000–2001) pointed to one history feature (H1); the 2002 report shows no learning experiment [R001 p. 2]. Diploma thesis not found |
| Why then | *Inferred*: strong branching was available through SIP's CPLEX API; baseline Linderoth and Savelsbergh (DOI 10.1287/ijoc.11.2.173; ZR 02-32 p. 5) |
| Key insight | Pseudocosts are unreliable until both directions are observed a set number of times; strong branching only on unreliable candidates; the reliability threshold spans the old rules, with the look-ahead at ∞ for full strong branching [R002 pp. 7–8] |
| Minimum evidence | 2002: 16 MIPLIB 3.0 instances plus 6 randomly generated instances of the arborescence-flow problem of his 2000 diploma thesis (as Pfender); 3,533.5 s in total against 12,966.7 s (hybrid pseudocost) and 12,342.1 s (CPLEX 7.5) [R001 pp. 11, 16]. 2004: the full grid and its knee [R002 pp. 11, 13, 17] |
| Abandoned paths | The ML route; the 2002 machinery (classes by model names, scaling factors) [R001 pp. 8–10] |
| Reception | 382 Crossref citations (Nov 2026); SCIP's default basis; refined by Gamrath 2020 |
| Methods shown | Method 3, Method 2, H1, H2. Joint with Koch and Martin; implemented in SIP |

([full evidence](research/09-evidence-ledger.md#anatomy-branching))

