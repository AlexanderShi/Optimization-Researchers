# Numerics and special constraints
Moved verbatim from references/solver-developer-playbook.md (TB); later edits are in the git history.

<a id="numerics-and-special-constraints"></a>

## 10. Numerics and special constraints

### 10.1 Recheck near-integral incumbents

**What and when** — *Team, caption.* Gurobi 9.1 (2020) addressed leakage through a near-zero binary in a big-M row. [T005 3:25–9:11]

**Build it**

1. Explicitly enable `IntegralityFocus=1`. Round all integer coordinates, recheck linear rows and branch again on near-integral variables if the candidate fails. The example uses 10⁻⁵ integrality and 10⁻⁶ linear feasibility tolerances. [T005 3:25–10:53]
2. One down branch leaves the LP point effectively unchanged. The other fixes both switches and forces zero flow. [T005 3:25–9:11]
3. Gate indicator-to-SOS1-to-big-M conversion by available bounds and `PreSOS1BigM`. Gurobi 9.5 (2021) could choose multiple-choice, incremental or logarithmic encodings with usable finite bounds, or retain native SOS handling on automatic. [T005 3:25–9:11] [T006 5:36–10:42]

**What it gained, what it cost** — On about 4,000 internal MIPs, 9.1’s rounding check cost 2% overall and 20% on 255 affected. Worst rounded violations fell from above 10 to about 0.001. [T005 9:11–10:53] On its internal SOS set the team reported 6% gain from the 9.5 encoding change and 14% above 10 s. [T006 10:23–10:42]

**Pitfalls and interactions** — Large finite bounds can still give numerical trouble. Encodings with equal relaxation values can branch differently. [T006 6:24–9:18]

**Test it** — *Inferred.* *Instrument first*. The webinar traces two down branches and checks linear-row feasibility after rounding [T005 3:25–9:11]. Record row activities before and after rounding and log fixings on each branch.

**Not in the record** — Numerical conversion cutoff. [T005 3:25–9:11]

### 10.2 Add a constraint handler

**What and when** — *Stated.* SCIP’s constraint interface (2009). [D010 pp. 7–8] Achterberg revisited the design in 2022. [H004 pp. 8, 11]

**Build it**

1. Implement the mandatory feasibility check. Record each variable’s up/down rounding locks for directions that can violate the constraint. [D010 pp. 7–8, 14]
2. Add optional presolve, propagation, separation or branching callbacks to accelerate the handler. [D010 pp. 7–8]

**Test it** — *Inferred.* *Instrument first*. SCIP requires a feasibility check and uses directional lock counts to identify moves that can violate a constraint [D010 pp. 7–8, 14]. Exercise feasibility and rounding directions before timing optional callbacks.

