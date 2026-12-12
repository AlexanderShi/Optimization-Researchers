# Cutting planes and selection
Moved verbatim from references/solver-developer-playbook.md, SKILL.md (TB); later edits are in the git history.

<a id="cutting-planes-and-selection"></a>

## 3. Cutting planes and selection

### 3.1 Select and retain LP cuts

**What and when** — *Stated.* SCIP 0.90f cut selection (2009). [D010 pp. 17–20]

**Build it**

1. Weight efficacy, objective parallelism and orthogonality to admitted cuts by 1, 0.1 and 1. [D010 p. 19]
2. Admit greedily, updating orthogonality. Drop candidates below 0.01 efficacy or 0.5 orthogonality. [D010 p. 19]
3. The 2007 thesis allowed 2,000 admissions per root round and 100 elsewhere. [D004 pp. 62–63] *Team, caption.* Gurobi 10.0 deactivated inactive cuts in diving-node LPs, with possible reactivation. [T007 11:08–12:37]

**What it gained, what it cost** — Orthogonality improved weighted time by 22% despite 8% more nodes in SCIP’s ten-set, 3,600 s study. Both admitting every cut and taking only the deepest lost. [D010 pp. 17, 19–20]

**Pitfalls and interactions** — *Stated, caption.* A cut’s contribution can depend on other cuts present. [T001 52:31–54:08] *Co-signed.* SCIP’s later RLT candidates first competed within their family, then against all cuts. [D023 p. 14]

**Test it** — *Inferred.* *Knock-out from the default, read in brackets*. SCIP studied orthogonality in cut admission [D010 pp. 19–20]. Gurobi 10.0 deactivated inactive cuts in diving-node LPs [T007 11:08–12:37]. Fix generators and vary admission and retention separately. Measure admitted and active rows, LP work and total time.

**Not in the record** — The diving-cut reactivation trigger is unclear in the captions. [T007 11:08–12:37]

### 3.2 Filter cuts against two optima

**What and when** — *Patent.* Achterberg’s 2013 IBM grant filters cuts against two optima of the same relaxation. [D031 pp. 1, 10–11, 14]

**Build it**

1. Save the original optimal basis. Separate at its LP point and seek a second optimum. Add cuts violated at both and re-solve, ending the loop when none survives. [D031 pp. 5, 10–11]
2. Fix nonzero-reduced-cost columns and slacks at optimal bounds, zero the objective, presolve and copy back fixings. Fix original nonbasics with clique propagation until ≤0.5N+10,000 columns remain unfixed (N original columns). Constants here describe the embodiment. [D031 pp. 6, 11]
3. In cost-change rounds steer integers toward bounds. Sample width-one integers (0.20), soft-fixing by objective coefficient +1,000 for a lower target or −1,000 for an upper. Use dual simplex first, then primal simplex after cost changes. [D031 pp. 11–13]
4. Sample prior soft targets (0.50). Hard-fix to the target if within 10⁻⁵, otherwise to the opposite finite bound. Propagate one level via literal-to-clique and reverse lists. Cap new fixings near 5% per round, refreshing presolve at 1% of the population unfixed at setup or last presolve. After bound changes skip objective installation and use dual simplex. [D031 pp. 11–14]
5. Save the basis with the most integers at bounds. On auxiliary failure, all integers at bounds or five unimproved rounds, convert the best saved basis to a primal-feasible original-LP basis. Run primal simplex. Restore the original optimum if this final solve fails or reaches its example 2,000-iteration cap. [D031 pp. 12–14]

**What it gained, what it cost** — Extra LP work buys a stricter filter. Comparative timings unspecified. [D031 pp. 8, 10–14]

**Pitfalls and interactions** — Recursive clique propagation or clash detection reportedly worsened final bases. The printed interior objective formula lacks an operator. [D031 pp. 11–12]

**Test it** — *Inferred.* *A proxy is not a payoff — split the time, then budget*. The patented loop stops when no cut survives the two-point filter and restores the original optimum if the final LP solve fails or hits its iteration cap [D031 pp. 10–14]. Count survivors, auxiliary pivots and restorations, and measure MIP time.

**Not in the record** — Basis conversion internals, violation tolerance and shipment. [D031 pp. 10–16]

### 3.3 Gate flow separation on network fit

**What and when** — *Co-signed.* Achterberg and Raack recovered multi-commodity networks in SCIP and CPLEX (2010). [D011 pp. 9–11, 21, 29]

**Build it**

1. Screen flow rows for density (node degree ≤10% of arcs), then score by signs, unit coefficients, variable types and equality status. For each column count entries equal to +1 and to −1 separately for the fit test. [D011 pp. 14–15]
2. Create an arc only if over one third of the capacity row’s flows are unassigned. Match commodity rows by arc patterns and vote on endpoints. Remove arcs above 0.5 inconsistency and skip separation above 0.02 mean inconsistency. [D011 pp. 11, 16–20]
3. Examine singleton shores and connected cuts on a five-cluster graph. Weight tight demand-flow rows and incoming capacity rows with slack ≤0.1. Derive multipliers from integer capacity coefficients, merging ratios below 1.001. Try up to 20 before the mixed flow-cutset fallback. [D011 pp. 23–26]
4. Send the weighted aggregate and multiplier choices to the host complemented-MIR routine for substitution, complementation, scaling and rounding. Invoke this separator each root separation round in the benchmark. [D011 pp. 3, 23–25, 29]

**What it gained, what it cost** — CPLEX 12.1, one-hour limit. The combined general-MIP sets included public models and 1,266 easy internal instances. A violated cut was produced on 129 of 1,388. Time fell 17.9% on the 129, 2% across all 1,388 and 36% on the 42 affected ≥100 s models. [D011 pp. 29, 32–34]

**Pitfalls and interactions** — MIR validity follows from the source rows even with a mistaken network. Inconsistent networks can yield dense, unstable cuts. Two of three affected SCIP Mittelmann instances lost. [D011 pp. 30, 34–35]

**Test it** — *Inferred.* *The do-no-harm default gate*. The study reports results separately for runs where the separator found a violated cut and runs where it found none [D011 pp. 21–23, 29, 34–35]. Validate recovered networks across presolve and split times by violated-cut production.

### 3.4 Reuse MIR aggregates for mixing-path separation

**What and when** — *Stated.* The 2017 tutorial starts MIR from one row. [H002 pp. 36–38] *Team, caption.* Gurobi 11.0 (2023) reused MIR aggregates for Christophel’s mixing-path separator. [T008 8:36–10:42]

**Build it**

1. Complement near upper bounds, try coefficient scales with factors 1, 2, 4 and 8, then vary complements around the best result. On failure with budget left, aggregate away an interior continuous variable and retry. [H002 pp. 36–38]
2. *Team, caption.* Pass existing aggregates to mixing-path separation. Controls were −1 automatic, 0 off, 1 root only and 2 more aggressive including local nodes. [T008 8:36–10:42]

**What it gained, what it cost** — About 1.2% faster on harder internal 11.0 models (≥100 s in either release). [T008 7:30–11:51]

**Pitfalls and interactions** — A separate Gurobi 13 separator took selected master-knapsack facets. The team attributed about 2.5% improvement to it on the roughly 10% of internal models affected. [T009 3:40–5:01]

**Test it** — *Inferred.* *Knock-out from the default, read in brackets*. Gurobi 11.0 reuses MIR aggregates and offers root-only and more aggressive local-node settings [T008 8:36–10:42]. Fix aggregates, vary call depth and measure admitted rows, pivots and time.

**Not in the record** — Mixing-path budget, higher-dimensional master-knapsack coefficients and integration budget. [T008 8:36–10:42] [T009 3:40–5:01]

### 3.5 Screen RLT row–factor combinations

**What and when** — *Team, caption.* Gurobi 9.0 (2019) exposed binary products recovered from linear rows to RLT and Boolean quadric separation. [T004 19:03–21:00]

**Build it**

1. *Co-signed.* In the 2025 SCIP study, require a finite bound for each bound factor. Index product partners sparsely with pair lookup by hash. Mark rows with direction bits where substitution can increase violation. [D023 pp. 4, 9–11]
2. Allow 20 unknown products per combination. Separate every tenth node, with ten rounds at root and one elsewhere. [D023 p. 13]

**What it gained, what it cost** — *Co-signed.* SCIP dd6c54a9d7 retained 195 of 666 MILPs with detected products, including permuted runs under a one-hour cap. Enabling implicit RLT cost 3% time on Clean runs and saved 21% at ≥1,000 s. With separation active, marking reduced its mean time share from 54.6% to 2.8% and solved 110 additional runs. [D023 pp. 13–15, 17–18]

**Pitfalls and interactions** — Projection gives the same violation test when the LP point satisfies McCormick inequalities. Otherwise ignore product violations involving at-bound variables and prioritize McCormick cuts. A filtered cut might have helped later. [D023 pp. 11–13, 20]

**Test it** — *Inferred.* *Knock-out from the default, read in brackets*. These MILPs have no explicit products [D023 pp. 13–18]. Compare detected-product separation with off, then marking on/off with separation fixed. Compare explicit-only with explicit-plus-implicit on models containing explicit products.

**Not in the record** — The study gives no rule for predicting when to enable implicit products. [D023 pp. 16, 22] In retrospect, tr12-30 gained and csched lost. [D023 p. 16]

### 3.6 Bound work on binary knapsacks and cover lifting

**What and when** — *Team.* The 2022 Gurobi deck strengthens positive binary knapsack rows and lifts cover cuts. [H001 pp. 55–58]

**Build it**

1. For a₀x₀ + Σaⱼxⱼ ≤ b, find the greatest attainable activities α⁰ and α¹ of the other terms at capacities b and b−a₀. Increase a₀ by b−a₀−α¹. Then reduce b by d=b−α⁰ and replace the updated a₀ by max(0,a₀−d). [H001 pp. 55–57]
2. Use exhaustive dynamic programming through ten variables. On longer rows handle special cases and abort if more than 64 distinct values are needed. [H001 pp. 55–57]
3. Partition by LP values zero, one and fractional. Greedily cover the residual capacity after subtracting the one-valued weights. If |C|·n ≤ 10⁹, up-lift fractional nonmembers, down-lift one-valued variables, then up-lift zero-valued variables. [H001 p. 58]

**Test it** — *Inferred.* *Instrument first*. The deck aborts longer-row strengthening if it needs more than 64 distinct DP values and skips cover lifting if cover size times row length exceeds 10⁹ [H001 pp. 55–58]. Count the two early exits separately.



<a id="anatomy-5"></a>

### The Mcf-separator (Math. Program. Comput. 2(2):125–165, 2010, DOI 10.1007/s12532-010-0015-3), with Christian Raack

| Dimension | Finding |
|---|---|
| Origin, why then | Unknown from his side; *inferred*: Raack's network-design work (file author from 9 Jul 2008), while he worked in SCIP and CPLEX at once |
| Key insight | Detect the structure from the matrix, measure its inconsistency, stay silent without it (ZR 09-38 pp. 1–3); compute only the c-MIR weights, so validity is inherited [D011 p. 3] |
| Minimum evidence | Network design in SCIP: time ratios 0.32–0.53 on four sets [D011 p. 30]. CPLEX on 1,388 general MIPs (MIPLIB, Mittelmann and a 1,266-model CPLEX-internal set): 129 (9.3 %) affected, −17.9 % time on them, almost no overhead elsewhere [D011 p. 34] |
| Abandoned paths / reception | A looser gate with a SCIP-only gain (Method 1), absent from the journal's version of the study [D011 pp. 35–37]; 31 Crossref citations |
| Methods shown | Method 1 |

([full evidence](research/09-evidence-ledger.md#anatomy-mcf))



<a id="anatomy-6"></a>

### Efficient separation of RLT cuts for implicit and explicit bilinear terms (Math. Program. 210:47–74, 2025, DOI 10.1007/s10107-024-02104-0), with Bestuzheva and Gleixner *(new)*

| Dimension | Finding |
|---|---|
| Origin | Not stated; ZIB–Gurobi work in Research Campus MODAL; roles not stated (first author Bestuzheva, he last) [D023 pp. 1, 22] |
| Key insight | Products hidden in MILPs (a binary times a bounded variable as a big-M pair) are recovered from pairs of rows; cost, not strength, limits RLT, so cheap necessary conditions prune the candidates [D023 pp. 2–3, 5–13] (PD5, DM18) |
| Minimum evidence | Row marking: separation's mean share 54.6 % → 2.8 % on MILPs [D023 p. 18]; Gurobi on/off time 0.99 on all MILPs to 0.89 at ≥ 1,000 s [D023 pp. 21–22] |
| Negative results | Implicit products slightly worse on MINLPs; a root-bound gain "although this does not always translate into an improvement in overall solver performance" [D023 pp. 15–16] |
| Methods shown | Method 2, Method 4 (brackets, all-optimal subset), Method 1 variant (its 2022–25 bullet) |

([full evidence](research/09-evidence-ledger.md#anatomy-rlt))

