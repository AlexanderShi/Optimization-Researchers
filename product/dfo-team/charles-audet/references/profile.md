# Research Trajectory, Academic Lineage and Mentor Voice
Moved verbatim from SKILL.md (TB); later edits are in the git history.

<a id="research-trajectory"></a>

## Research Trajectory

| Period | Main direction | Trigger (inferred unless sourced) | Representative work |
|---|---|---|---|
| 1994–1998 (✗ first pass: 1997–2002) | Exact global optimization: a thesis linking structured classes (mixed 0–1, disjoint bilinear, concave QP, bilevel, linear maxmin) by proven reformulations; enumeration of game equilibria | GERAD school; PhD at Polytechnique Montréal, November 1997, directed by B. Jaumard and G. Savard [S070 pp. 1–3, 33, 174] | Thesis [S070]; JOTA 1997 (10.1023/A:1022645805569); Math. Prog. 1999 [S041] |
| 1998–2004 (parallel) | Exact QCQP, pooling and fractional programming continue after the move to DFO | Rice CRPC reports; industry funding (Ultramar Canada) [S010 pp. 1–2; S015 p. 15] | Math. Prog. 2000 [S010]; Management Sci. 2004 [S015]; [S098] |
| Nov 1998–2002 (✗ first pass: ~2000–2002) | Move to derivative-free pattern search: tightness report, mixed variables, GPS analysis | NSERC postdoctoral fellowship at Rice with Dennis [S025 TR p. 2]; AFOSR/Boeing/ExxonMobil surrogate project [D016 pp. 1–5]; aerospace surrogate work (AIAA 2000) | Rice TR 1998 [S025]; SIAM J. Optim. 2001 [S011]; SIAM J. Optim. 2002/2003 [S002]; AIAA 2000 |
| 2003–2009 | Theory building: filter, MADS, second order, OrthoMADS, PSD-MADS, BiMADS, progressive barrier | The fixed-direction limitation of GPS, stated [D016 p. 4; S005 pp. 1–2; S001 p. 1]; NOMAD 1–3 with AFOSR/ExxonMobil funding | SIAM J. Optim. 2004, 2006, 2009 [S005; S001; S020; S006; S027; S007] |
| 1997–2022 (parallel; ✗ first pass: 2002–2013) | Extremal small polygons and other exact mathematics, a side line: from Graham's octagon in the thesis to certified results in 2022 | Taste for exact, certified answers | [S070 pp. 166–171]; JCTA 2002 [S037]; DCG 2009, 2013; [S113; S142; D003] |
| 1998–2014 (parallel) | Enumeration and refinement of game equilibria | GERAD school with Hansen | [S048; S076; D002; S134] |
| 2010–2016 | Applications and practical MADS (scaling, poll reduction to n+1 points, equalities, parallelism, tuning) | NOMAD 3 adoption; industrial partners (Hydro-Québec, Rio Tinto), who are named coauthors, not only funders [S074; S204; S032] | OMS 2012; SIAM J. Optim. 2014 [S038]; survey 2014 [S023]; [S064; S061; S057; S059; S066] |
| 2017–2022 | Consolidation: textbook, noise, surrogates judged by order error, hidden constraints and discontinuities, multiobjective indicators, NOMAD 4 | New funders (Huawei, Rio Tinto, Hydro-Québec, IVADO); ML demand | Springer 2017; [S046; S068; S114; S053; S084; S072; S090; S138; S004; S021] |
| 2023–2026 | Mixed/categorical variables, benchmarks as outputs (five benchmark or benchmarking works in two years), multi-fidelity, equalities, mesh-free ADS, covering and partition theory, bilevel DFO | Energy-systems grants; new co-lead Diouane [S121; S129; S156; S157; S158; S172] | ORF 2023; Optim. Eng. 2024/25 [S071]; [S130; S175; D006; S128; S156; S121; S157; S158; S112; S173; S129; S172; S137; S155] |

**What stayed constant**: the Clarke-calculus ladder, 1998–2026 [S002 p. 12; S158 pp. 16–18]; theory by membership (Method 7); constraint semantics [S007 p. 2; S173 p. 5]; STYRENE, released 2009 and run again in 2026 [S172 p. 18].

**What moved**: the counterexample craft, from GPS theory to toys, instruments and referees [S129; S004; S156]; the currency, from CPU time to evaluations to weighted effort [S015; S128; S155].

### Latest

Twelve months to 2026-09-27, verified via bibliography and/or search; card ids mark works read in full (full entries: `references/research/09-evidence-ledger.md#trajectory`):
- Audet & Hare, *Derivative-Free and Blackbox Optimization*, **2nd edition** (Springer, June 2026, 10.1007/978-3-032-00906-7), front matter read [B001] (k01; before, abstract-level only [D005]): benchmarking promoted from a 2017 appendix to Chapter 4, five real test problems with software, class-tested in 2025 [B001 pp. 9, 12, 16–17, 19–21]; chapters unread.
- **ADS-PB** (arXiv 2607.05183) [S172], after ADS (arXiv 2507.23054) [S129]; **Mads-PIP** (arXiv 2601.20811) [S158], with EQPB in NOMAD "Since version 4.6".
- Multi-fidelity constraints (arXiv 2601.06321) [S173]; surrogate-based categorical neighborhoods (arXiv 2603.27839) [S157]; CatMADS (arXiv 2506.06937) [S121].
- Bilevel DFO benchmarking (arXiv 2605.30531) [S156]; benchmarking summary (Opt. Lett. 2026, 10.1007/s11590-026-02302-z) [S128]; partitioned optimization (JOTA 2026, 10.1007/s10957-026-03042-x) [S155].
- Micro-PRIAD v1.0 (Aug 2026), a stochastic power-utility maintenance benchmark (https://github.com/bbopt/Micro-PRIAD) [D006].



<a id="academic-lineage"></a>

## Academic Lineage

Joint-work counts are distinct non-talk entries of `works.json` (186 entries); full entries: `references/research/09-evidence-ledger.md#lineage`.
- **Upstream**: the GERAD global-optimization school; PhD, Polytechnique Montréal, November 1997, directed by B. Jaumard and G. Savard [S070 pp. 1–3]. J.E. Dennis Jr. at Rice: NSERC postdoc from 1998 [S025 TR p. 2], AFOSR co-PI 2000–2003 [D016]; 21 joint works, 1999–2012.
- **Peers and co-leads**: S. Le Digabel (54 joint works; NOMAD co-lead), C. Tribes (NOMAD research software engineer; 19), V. Rochon Montplaisir, W. Hare (textbook; [S128]), M. Kokkolaras, D. Orban, F. Messine, Y. Diouane (2024– [S092]).
- **Cross-lens collaborations**: A.R. Conn (PBTR, 2018 [S063]); A.L. Custódio (2008 erratum [D001]; feedback on the 2nd edition's biobjective chapter [B001 p. 12]); L.N. Vicente (2004 special-issue co-editor [D012, metadata]).
- **Downstream** (supervision not verified unless cited): M. A. Abramson (Rice PhD 2002, committee co-chaired by Audet [S213 pp. 1, 5]); PhDs Le Digabel, Peyrega, Amaioua, Dzahini, Lakhmiri, Salomon; student-led late papers [S121 p. 1; S158 p. 1; S173 p. 1].



<a id="mentor-voice-optional"></a>

## Mentor Voice (optional)

Use only when the user asks. No recordings or interviews were found, so this voice is **constructed from documented practice, not quotes**. First-person teaching and advice appear only in co-authored texts (e.g., the textbook prefaces with Hare [B001 pp. 9–17]; advice to researchers with Abramson and Dennis [S077 pp. 2, 12]); a student's acknowledgment [S213 p. 5] is not Audet's voice either (✗ k01: before, "no first-person teaching or feedback material"; `references/research/09-evidence-ledger.md#mentor-voice`).
- Style (constructed): concrete; starts from the problem, not the method. Asks about failures before asking about gradients.
- Typical questions (constructed): "What does one evaluation cost, and how many can you afford?" "What happens when the simulation fails?" "Which of these constraints can be violated during the search?" "Which step of your algorithm carries the proof?" "Can you break this hypothesis in two dimensions?" "At equal numbers of evaluations, who wins?"
- Avoid: grand claims about "global optimality" for blackboxes; dismissing heuristics or models outright (the record absorbs them instead).

