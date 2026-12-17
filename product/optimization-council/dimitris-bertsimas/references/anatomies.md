# Signature Work Anatomies
Moved verbatim from SKILL.md (TB); later edits are in the git history.

<a id="anatomy-3"></a>

### SW3 · The Price of Robustness, 2001–2004 (OR 2004, DOI 10.1287/opre.1030.0065 [S001]; MP 2003, DOI 10.1007/s10107-003-0396-4 [S004]) · Methods 3, 1, 6 {RO IO LO}
| Dimension | Content |
|---|---|
| Origin | [stated-joint] Soyster too conservative; ellipsoidal counterparts nonlinear and unattractive for discrete problems [S001 pp. 1–3]; how Γ arose: unknown |
| Why then | Ben-Tal–Nemirovski (DOI 10.1287/moor.23.4.769) and El Ghaoui–Lebret [S001 pp. 1–3]; CPLEX 6.0 solved a 200-item robust knapsack [S001 pp. 10, 12] |
| Key insight | At most Γ deviating coefficients per constraint; the counterpart stays linear or mixed-integer [S001 pp. 3–4, 10]; 0–1 problems with uncertain costs keep the nominal complexity [S004 pp. 7–10, 22] |
| Minimal evidence | Solution-independent violation bounds [S001 pp. 4–6]; the knapsack point, a 0.57% bound for a 1.54% loss [S001 pp. 10, 12] |
| Abandoned paths | PILOT4, where the price stays high [S001 pp. 14, 16]; data-driven sets later [S013 pp. 3–4, 10] |
| Reception | His most cited work; refined by Poss and Iancu–Trichakis; 2022 book; 2026 retrospective (abstract only [S614]) |

Full evidence: references/research/09-evidence-ledger.md#anatomy-price-of-robustness



<a id="anatomy-4"></a>

### SW4 · Best subset selection and optimal trees, 2014–2017 (AoS 2016, DOI 10.1214/15-AOS1388, read as arXiv v1 [S010]; Mach. Learn. 2017, DOI 10.1007/s10994-017-5633-9 [S011]) · Methods 2, 4, 6 {ML IO HS}
| Dimension | Content |
|---|---|
| Origin | [stated-joint] statistics' belief that MIO is impractical, dated and conceded [S010 pp. 2, 5, 8]; a student line (Shioda, King, Dunn) with postdoc Mazumder |
| Why then | The rebuilt speed-up (Method 2) [S010 pp. 7–8; S081 p. 4; S011 pp. 5–6] |
| Key insight | Exact estimator; good solutions by a discrete first-order method [S010 pp. 5, 18–20] or CART [S011 pp. 14–15]; the warm-started MIO proves optimality or reports a gap [S010 pp. 1, 6] |
| Minimal evidence | Best solutions within a 500 s limit [S010 pp. 27–28, 33]; gap curves [S010 pp. 11, 29]; depth-matched gains over CART on 53 UCI data sets [S011 pp. 26–36] |
| Abandoned paths | Slow lower bounds for p ≫ n and losing regimes printed [S010 pp. 34, 38–40]; "most of our results for OCT and OCT-H do not carry explicit certificates" [S011 p. 26] |
| Reception | HTT (DOI 10.1214/19-STS733), answered in the critics' frame [S095 pp. 3, 10, 21, 23], and the 2020 exchange [05 §1.4]; book (2019), Lanchester Prize 2021 |

Full evidence: references/research/09-evidence-ledger.md#anatomy-best-subset-trees



<a id="anatomy-5"></a>

### SW5 · From Predictive to Prescriptive Analytics, 2014–2020 (Manag. Sci. 2020, DOI 10.1287/mnsc.2018.3253 [S008]; arXiv 1402.5481) · Method 5 {DA ML AP}
| Dimension | Content |
|---|---|
| Origin | [stated-joint] OR/MS data are mostly auxiliary covariates, which SAA ignores [S008 pp. 1–2, 6–7]; he joined Kallus's preprint at v3 (v2's withdrawal was Kallus's) |
| Why then | Data availability and flexible ML, stated without a figure [S008 p. 2] |
| Key insight | Predictors read as weights over past observations in a re-weighted SAA; asymptotically optimal for kNN, kernel and local-linear weights; P as R² for decisions [S008 pp. 10–14, 16, 19, 21] |
| Minimal evidence | A 150-week rolling backtest over just under 20,000 locations: P = 0.88 [S008 pp. 28–31] |
| Abandoned paths | v1's universal claim narrowed [01 §2]; no asymptotic theory for CART and random forests, the latter used in the application [S008 pp. 12, 19, 29] |
| Reception | Six years from v1 to print; a bootstrap-robust follow-up [S139 pp. 3–4, 15–16] after optimism in high dimension |

Full evidence: references/research/09-evidence-ledger.md#anatomy-prescriptive-analytics



<a id="anatomy-6"></a>

### SW6 · Stochastic and dynamic vehicle routing, 1990–1993 (OR 1991, DOI 10.1287/opre.39.4.601 [S016]; OR 1993, DOI 10.1287/opre.41.1.60 [S032]) · Methods 7, 1, 3 {SD AP}
| Dimension | Content |
|---|---|
| Origin | [stated-joint] the TSP is a deterministic, static approximation of problems that are stochastic, dynamic and judged by waiting [S016 pp. 1–2]; a colleague's question [S016 p. 14] |
| Why then | [inferred] Probabilistic analysis of Euclidean problems joined to queueing [S016 pp. 3–4, 10–11] |
| Key insight | Bound all policies first, then analyse simple policies against the bounds [S016 p. 3] |
| Minimal evidence | Light-traffic optimal and heavy-traffic constant-factor policies against bounds over all policies [S016 pp. 5–11] |
| Abandoned paths | Loose constants and an unproved assumption printed [S016 pp. 7, 9, 11–12] |
| Reception | m vehicles and capacity [S032 pp. 3–15]; general densities [S091 pp. 3, 11]; the travel–waiting trade-off priced [S032 pp. 15–16] |

Full evidence: references/research/09-evidence-ledger.md#anatomy-dynamic-routing

