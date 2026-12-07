# Presolve
Moved verbatim from references/solver-developer-playbook.md, SKILL.md (TB); later edits are in the git history.

<a id="presolve"></a>

## 1. Presolve

### 1.1 Effort tiers

**What and when** — *Team, credited*: SCIP 3.2 tiers (2015–16) [H005 pp. 2, 6, 26]. FINAL in 4.0 (2017). [H006 pp. 3, 20, 74]

**Build it**

1. Tier presolve callbacks FAST, MEDIUM or EXHAUSTIVE; a constraint handler may join several (linear rows: activity and coefficient tightening fast, pairwise redundancy exhaustive). [H005 p. 6]
2. Start each round fast; run costlier tiers only while reductions so far would not trigger another round, testing the reduction rate against `presolving/abortfac` after the fast and medium tiers and each exhaustive callback: reaching it restarts at FAST, exhausting all tiers ends presolving. [H005 p. 6]
3. Run FINAL's terminal reductions once after earlier tiers stop. [H006 p. 20] Log printed rounds' highest tiers and total rounds per tier. [H005 pp. 6–7]

**Pitfalls and interactions** — A FINAL presolver cannot assume it reduces last: cleanup after later reductions stays in PRESOLEXIT. [H006 p. 20]

**Test it** — *Pay for effort in tiers* (Hh2); *Isolate first, then integrate* (Method 5), restarts off.

**Not in the record** — The `abortfac` value; how the rate is computed; the tiers' effect alone.

### 1.2 Singleton stuffing and dominated columns

**What and when** — *Co-signed* (MPC 2015; alphabetical byline [H009 pp. 10, 22]) for SCIP 3.0, supply-chain models first [D006 TR pp. 3–4, 16]; *team, credited*: stuffing reworked in 4.0. [H006 pp. 18–19, 74]

**Build it**

1. Run complementary-slackness fixing (after Bixby) first where possible [D006 TR pp. 6, 20]. Stuffing takes continuous singleton columns with c_j/a_rj < 0 (dual fixing covers the rest), starting the row's activity bounds with them at lower bounds. [D006 TR p. 5]
2. For a_rj > 0, c_j < 0 scan c_j/a_rj upwards: upper bound if a_rj(u_j − ℓ_j) ≤ b_r minus the maximum activity, lower bound if the minimum activity already fills the row; then add a_rj(u_j − ℓ_j) to both, fixed or not; for a_rj < 0, c_j > 0 scan downwards, activities swapped, tests reversed. [D006 TR pp. 5–6]
3. Dominance: same-type columns with c_j ≤ c_i and a_rj ≤ a_ri in every row of Ax ≤ b (a_rj = a_ri in two-sided rows, *inferred*) have an optimum with i at its lower or j at its upper bound; fix when a bound predicted from conditional activities of rows where both coefficients share a sign reaches an endpoint (Corollaries 1–2's finite tests; c_j ≤ 0 for j, c_i ≥ 0 for i on maximal-activity ones); for binaries, earlier presolve conflicts fix the dominated one to zero (conflict at one) or the dominating one to one (at zero). [D006 TR pp. 4, 6–13]
4. Search pairs from equality rows (Bixby and Wagner's parallel detection), then rows by support size, retiring processed columns; stop a row after ν fruitless comparisons, ν adapting to yield. [D006 TR pp. 14, 20]
5. Stuffing shares the dominance presolver's data structures [D006 TR p. 16]; 4.0 moved it to the linear handler (no matrix overhead) and added single-variable stuffing on covering rows (a_j, b > 0; c_j, x_j ≥ 0): if x_k, cheapest per unit of coverage, has b/a_k ≤ u_k and no up-locks, every alternative's only down-lock is this row, and an integer x_k has b/a_k ∈ ℤ or c_k ≤ (c_j/a_j)(b − ⌊b/a_k⌋a_k) for every alternative j, raise x_k's lower bound to b/a_k and fix all alternatives to zero (generalised to nonzero lower bounds and negative coefficients with nonpositive objective). [H006 pp. 18–19]

**What it gained, what it cost** — *Co-signed*, basic vs advanced presolve (all three techniques), SCIP 3.0.1.2/SoPlex 1.7.0.4, 2 h, restarts off, seeds not stated [D006 TR pp. 16, 23]: 41 supply-chain models, 15 → 17 solved, tabulated presolve 2.22 → 3.18 s, time 1,000.8 → 527.0 s, most new fixings by the third technique (withheld) [D006 TR pp. 16, 18, 24], dominance fixing 3.53% and stuffing 0.86% of the original variables on average [D006 TR p. 24]; 168 MMM, 124 → 125 solved, 334.9 → 317.1 s [D006 TR p. 18]; its 129 with equal reductions 346.4 vs 346.6 s; its 39 with more, presolve 0.42 → 0.63 s, solve 299.4 → 235.9 s. [D006 TR p. 18]

**Pitfalls and interactions** — Stuffing preserves an optimum [H009 pp. 10–11]. Dominance fixes do too [D006 TR pp. 10–13]. Fixings can cascade: on bley_xl1, 76 direct dominance reductions led to over 4,200 additional variables and 135,000 additional constraints removed. [D006 TR pp. 18, 25]

**Test it** — *A partner's models pick the problem* (Method 2): driver, affected and untouched sets [D006 TR pp. 16–18, 23–24], one-reduction-off reruns (*inferred*); a debug solution the fixings keep (*State what each deduction certifies*, Hh10).

**Not in the record** — The starting ν [D006 TR p. 14]; each reduction's own solve-time effect.

### 1.3 Implication analysis of the clique table

**What and when** — *Team, credited*: SCIP 5.0 (2017). [H007 pp. 10, 37]

**Build it**

1. Read the clique table, already used by separation and propagation [H007 p. 10], as an implication graph on literals and complements; a size-k clique stands for k(k−1) arcs u → v̄ (members u ≠ v). [H007 p. 10]
2. Tarjan's SCCs: aggregate mutually reachable literals; a path to a literal's complement fixes it to zero; fixings depend on traversal order, so run a second pass from the last node in topological order, entering each clique at most twice to keep arcs implicit (Achterberg's observation). [H007 p. 10] Entry 4.1 step 4 uses a related implicit clique traversal (*inferred* from [D010 pp. 15–16]).

**What it gained, what it cost** — *Team*, an integration test (the report's integration tests may use interim builds, other test sets or fewer replications across seeds or permutations) [H007 p. 9]: 1.8% faster on the MIP test set, 5.7% in its [100,7200] s bracket, default in 5.0. [H007 p. 10]

**Test it** — *Wire in what the solver already knows* (Method 6); *Default by evidence* (Method 4), hard bracket first.

**Not in the record** — Traversal work limits; how many models it changed.



<a id="anatomy-presolve"></a>

### Progress in presolving for mixed integer programming (Math. Program. Comput. 2015, DOI 10.1007/s12532-015-0083-5; ZR 13-48) with the SAP paper (DOI 10.4208/jcm.1905-m2019-0055; ZR 16-45), team papers (alphabetical byline on the first)

| Dimension | Content |
|---|---|
| Origin | The SAP project [H009 p. 4]; root presolve worth about a factor of ten in Bixby and Rothberg's ablation (DOI 10.1007/s10479-006-0091-y) [D006 TR p. 4] |
| Why then | SCIP 1.2.0 as the first release in the partner benchmark [H009 p. 19] |
| Key insight | Supply-chain structure that general presolvers exploit without supply-chain semantics; the question is how much traction new reductions keep in a mature presolver [D006 TR pp. 3–4, 18–19] |
| Minimum evidence | Basic against advanced presolve (the paper's three new techniques switched on together), restarts off: on 41 partner supply-chain models shifted mean solve time 1,000.8 → 527.0 s; MMM's 129 untouched instances unchanged, the 39 affected 21 % less shifted mean time [D006 TR pp. 16, 18, 24] |
| Abandoned paths | Costly probing reduced for the partner; one huge LP still missed its limit [H009 pp. 19–20] |
| Reception | In SCIP 3.0 [H009 p. 20]; Gurobi found its own dominated-columns version marginal (Method 2) |
| Methods | M2, M5, M6 |

([full evidence](research/09-evidence-ledger.md#anatomy-presolve))

