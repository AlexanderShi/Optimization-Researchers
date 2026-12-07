# Partner project and numerics
Moved verbatim from references/solver-developer-playbook.md (TB); later edits are in the git history.

<a id="partner-numerics"></a>

## 5. Numerics and the partner project

### 5.1 Safeguards for partner scaling

**What and when** — *Co-signed* 2016 SAP–ZIB–FAU account of project-team work in SCIP 3.0.0 [H009 pp. 18, 20]; typical coefficients spanned 10⁻³ to 10⁷. [H009 p. 7]

**Build it**

1. Raise infinity from 10²⁰ to 10³⁰, with a 10¹⁵ safety threshold for special handling such as no bound tightening on rows with huge values. [H009 p. 18]
2. Check incremental minimal and maximal activities for reliability (error-prone when an update shrinks the absolute value by orders of magnitude), recomputing unreliable ones at next use; for large stock balances with right-hand side zero, offer feasibility relative to the row's largest |a_j x_j|. [H009 p. 18]

**Test it** — *Let partner models test the numerics* (Hh6): (1, 100000.05) violates 10⁵x − y = 0 by 0.05, its 10⁻⁵-scaled copy by 5·10⁻⁷, inside 10⁻⁶; the relative check accepts both. [H009 p. 18]

**Not in the record** — Each safeguard's effect [H009 pp. 19–21]; the reliability test; the relative check's exact formula.

### 5.2 The SAP supply-network project

**What and when** — *Co-signed* account of a cooperation begun in 2010 [H009 pp. 3–4]; *stated*: SAP funded his ZIB position. [H012 p. 3]

**Build it** — *Co-signed*:

1. Take the partner's small, medium and large real-scenario instances [H009 p. 4]; measure the best primal bound at each customer's limit (30–7,200 s), in quality classes and as primal gap over normalised time. [H009 pp. 19, 21, 29]
2. Proxy: the project extended the shifting-value rule of Berthold and Hendel's pre-root shift-and-propagate to shift binaries with no constraint-derived upper restriction, proxies for production start-ups, to one: it need not repair a shifting-phase row, but lets the final LP run production and cut non-delivery penalties. It can enlarge that LP and slow the heuristic; default in SCIP, general MIPs gaining too. [H009 pp. 13–14]
3. Settings: 2.1.0 cut costly low-yield probing and raised heuristic effort; later settings reduced unnecessary cutting and chose Devex, which beat steepest edge here through cheaper iterations. [H009 pp. 16, 20]

**What it gained, what it cost** — SCIP 1.2.0 to 3.1.0: better solutions earlier, as quality classes and trajectories; one huge LP still missed its deadline; code and settings changed together. [H009 pp. 19–21]

**Test it** — *A partner's models pick the problem* (Method 2).

**Not in the record** — Gain counts; per-component ablations on the partner set.

