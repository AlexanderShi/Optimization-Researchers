# Search control
Moved verbatim from references/solver-developer-playbook.md, SKILL.md (TB); later edits are in the git history.

<a id="search-control"></a>

## 6. Search control

### 6.1 Trial windows and root races

**What and when** — *Co-signed.* CPLEX 6.5 (2000) [D035 pp. 13–16]; Gurobi 6.5 (2016). [D047 pp. 60–67]

**Build it**

1. Node presolve: incremental bound strengthening with no matrix changes and capped passes [D035 pp. 13–15]; in 6.5, local bounds only, at most 5 rounds. [D047 p. 60]
2. Skip it on 0-1 matrices, where the LP already implies every deduced bound. [D035 p. 14]
3. Trial window: run it on the first 100 nodes, keep or drop it by effect, re-check every 100 nodes. [D035 p. 15]
4. Race the five node heuristics (list-fixing dives, at most five LP solves each, reduced-cost fixing) at the root; keep the most successful for the tree. [D035 pp. 15–16]
5. Gate local probing by its work share w and success rate s: fractional variables if s ≥ 2w, all if w < 0.005 or s ≥ 10w. [D047 p. 66]

**What it gained, what it cost** — Gurobi 6.5, ≥ 10 s: the whole node-presolve class off ×1.51, 84 more time-outs; node bound strengthening alone ×1.13. [D047 pp. 60–61]

**Pitfalls and interactions** — Local probing is very sensitive to its dynamic work limits; node probing does not lift, which would mean updating the open nodes' warm-start bases. [D047 pp. 65, 67]

**Test it** — *Defaults that measure themselves and step aside* (Method 6), with deterministic decisions.

**Not in the record** — CPLEX's effectiveness measure.



<a id="anatomy-gap00"></a>

### MIP: Theory and Practice — Closing the Gap (IFIP/Kluwer 2000, pp. 19–49, DOI 10.1007/978-0-387-35514-6_2), with Bixby, Fenelon, Gu and Wunderling
| Dimension | Content |
|---|---|
| Origin | The CPLEX 6.0 to 6.5 rebuild under his R&D lead; by Bixby, MIP took off when Rothberg and Gu joined (OPT101 p. 4); the paper names no division of labour [D035] |
| Why then | Integer-programming theory had barely reached commercial codes [D035 p. 2] |
| Key insight | A barrage of cooperating defaults [D035 p. 3]: node presolve and the heuristics switch themselves off where they do not pay, the six cut families keep their own defaults [D035 pp. 12–16]; for LP, hypersparse solves [D035 p. 5] |
| Minimum evidence | LP: best-algorithm speedup from 18.0 on the 10 largest models to 5.2 over all 86 [D035 pp. 9–10]; MIP, observed: Bixby's more-than-tenfold 6.0-to-6.5 speedup (BIX12 pp. 116–117) |
| Abandoned paths | The authors' 1998 verdict that barrier was clearly best for large LPs [D035 p. 12]; a verdict re-opened: Gomory cuts, long thought ineffective, taken back [D035 pp. 17–18] |
| Reception | Followed by PROG04 and BR07 [D039; D041] |
| Methods | M6, H2, H7, H10 |

([full evidence](research/09-evidence-ledger.md#anatomy-gap00))

