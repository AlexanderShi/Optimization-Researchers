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

- *inferred.* Compare changes to the local probing work gates against the same fixed baseline, holding root probing and the heuristic schedule constant. [D047 pp. 65–66]
- *inferred.* Record probing's share of total work, the fraction of probing calls that cut off the current LP solution, the number of nodes, solve time and time-limit hits. [D047 pp. 65–66]
- *inferred.* Against that same baseline, vary the tree heuristic's call interval with the probing gates fixed and, for RINS, hold the sub-MIP node limit fixed. [D047 p. 66; D037 p. 7]
- *inferred.* Compare incumbent quality at a common time limit, how many instances are proved optimal, and time to prove optimality on the instances solved by both configurations. [D037 pp. 8–10]
- *co-signed.* On the random job-shop instances with earliness and tardiness costs, the modified CPLEX 8.1 study called RINS every 100 nodes with a 1,000-node sub-MIP limit and ran on a 1.5 GHz Pentium IV under Linux with a 20-minute CPU limit. [D037 pp. 7–8]

**Not in the record** — CPLEX's effectiveness measure.

### 6.2 Integral-objective stopping at the root

**What and when** — *co-signed.* In a 2000 CPLEX 6.5 example, proof that the objective took only integer values let the solver certify optimality at the root. [D035 p. 24]

**Build it**

1. Establish that every feasible objective value is integral. [D035 p. 24]
2. *inferred.* For a minimization problem, stop when the ceiling of the valid global lower bound reaches the incumbent objective value. [D035 p. 24]

**What it gained, what it cost** — On the single model logged as `unnamed.lp.gz`, probing at its highest setting (2) generated root clique cuts that raised the root lower bound from 1.0 to 20.8. [D035 p. 24]
One of the five root heuristics found a feasible solution of value 21, and CPLEX proved it optimal with zero branch-and-cut nodes. [D035 p. 24]
The log showed a 0.95% gap at the root just before termination. [D035 p. 24]
The run logged 21.53 s for probing, 142.18 s for the root relaxation and 792.62 s overall. [D035 p. 24]

**Not in the record** — The rule for detecting objective integrality, the numerical tolerance for the stopping check and the hardware used for the run. [D035 pp. 23–24]

### 6.3 Dynamic choices for branching, heuristics and node LPs

**What and when** — *team, caption.* An unnamed panelist in a 2020 Gurobi R&D webinar described choices the solver adapts during a run. [T005 32:17–33:48]

**Build it**

1. The panelist cites branching pseudocosts as an example of learning during the solve. Adapt the effort spent across heuristics. [T005 32:17–33:12]
2. Adapt the pricing strategy for dual simplex when solving node LP relaxations. [T005 32:34–33:12]
3. Choose dynamically among primal simplex, dual simplex and barrier for node LPs. [T005 32:34–33:12]

**Not in the record** — The panelist gives no decision rules, thresholds, version, or measured effects for these choices. [T005 32:17–33:48]

### 6.4 Root LP solves and child-node reoptimization

**What and when** — *stated.* At Simons in 2013, Rothberg explained why the initial root LP solve is more expensive than reoptimizing a child LP after branching changes one bound. [T001 40:30–41:03]

**Build it**

1. When using root presolve, apply it before solving the root relaxation as an LP from scratch. [D047 p. 4; T001 40:40–40:53]
2. At a child reached by changing one bound, use simplex to reoptimize the LP. [T001 40:44–41:03]

**Pitfalls and interactions** — Re-solve the root LP after each round of added cuts. [T001 43:06–43:22]
Rothberg identifies simplex reoptimization as the expensive step in the root cut loop. [T001 43:28–43:34]

**Test it** — *inferred.* Use *Bound the payoff before building: phase accounting, a ceiling, then the residual* (Method 3) to time the initial root LP solve, each re-solve after adding cuts, and child-node reoptimization. [T001 40:30–41:03; T001 43:06–43:34]

**Not in the record** — This passage gives no timings, LP basis storage or restoration details, or simplex variant for child-node reoptimization. [T001 40:30–45:17]


<a id="anatomy-gap00"></a>

### MIP: Theory and Practice — Closing the Gap (IFIP/Kluwer 2000, pp. 19–49, DOI 10.1007/978-0-387-35514-6_2), with Bixby, Fenelon, Gu and Wunderling
| Dimension | Content |
|---|---|
| Origin | The CPLEX 6.0 to 6.5 rebuild under his R&D lead; by Bixby, MIP took off when Rothberg and Gu joined (OPT101 p. 4); the paper names no division of labour [D035] |
| Why then | Integer-programming theory had barely reached commercial codes [D035 p. 2] |
| Key insight | A barrage of cooperating defaults [D035 p. 3], much of the work going into turning off what does not help [D035 pp. 12–13]: node presolve switches itself off where it does not pay, the only such rule written out [D035 p. 15]; the five heuristics all run at the root and the most successful then periodically in the tree, and the six cut families keep their own defaults [D035 p. 16]; for LP, hypersparse solves [D035 p. 5] |
| Minimum evidence | LP: best-algorithm speedup from 18.0 on the 10 largest models to 5.2 over all 86 [D035 pp. 9–10]; MIP, observed: Bixby's more-than-tenfold 6.0-to-6.5 speedup (BIX12 pp. 116–117) |
| Abandoned paths | The authors' 1998 verdict that barrier was clearly best for large LPs [D035 p. 12]; a verdict re-opened: Gomory cuts, long thought ineffective, taken back [D035 pp. 17–18] |
| Reception | Followed by PROG04 and BR07 [D039; D041] |
| Methods | M6, H2, H7, H10 |

([full evidence](research/09-evidence-ledger.md#anatomy-gap00))

