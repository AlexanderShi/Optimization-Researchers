# Method Records
Moved verbatim from SKILL.md (TB); later edits are in the git history.

<a id="method-1"></a>

### Method 1: Free Search, rigid Poll

**Evidence** (full evidence: references/research/09-evidence-ledger.md#method-1):
- Stated: "the search step contributes nothing to the convergence theory" [S031 pp. 4–5]; 2005, with Abramson and Dennis: the Search is crucial in practice "because it is so flexible, but it is a difficulty for the theory for the same reason" [S077 p. 4].
- Practice: a surrogate orders but never prunes the poll [S016 pp. 6, 10]; surrogate ensembles as Search [S046 pp. 7–8]; one pollster carries the PSD-MADS proof [S027 pp. 14–16]; mesh-free Search in ADS [S129 pp. 4, 9, 14].
- Say–do: ✅ stated + practiced, 1998–2026, six five-year periods (39 distinct works, 32 read in full); one exception, S150.
- ✗ **CatMADS is Poll-side**: its extended poll is "labeled as a poll, since it affects the convergence guarantees" [S121 p. 6].
- ⚠ **Model-informed Poll**: the default ORTHO N+1 QUAD picks the (n+1)th direction with a quadratic model [S019 pp. 55, 83]; ✗ the 2014 paper reduces the poll to n+1 points, not a Search [S038 abstract].
- ⚠ **Other theory-free slots**: evaluation order [S072 p. 6]; a wrapper around the blackbox [S112 p. 14].
- ⚠ **No direct search** in two coauthored doctoral-line papers [S150 pp. 14–17; S140 pp. 7–8].



<a id="method-2"></a>

### Method 2: Constraint semantics first

**Evidence** (full evidence: references/research/09-evidence-ledger.md#method-2):
- Stated: NOMAD guide: EB constraints "need to be always satisfied (unrelaxable constraints)"; PB constraints "need to be satisfied only at the solution"; for hidden constraints "the evaluation simply fails" [S019 p. 53]. In 2005: "yes/no" constraints at every trial point, open constraints only at the solution, failed runs as +∞ [S077 pp. 2–3].
- Practice: PB grew from STYRENE's 4 closed and 7 open constraints [S007 pp. 2–4, 31]; binary constraints relaxable but unquantifiable [S072 pp. 5, 7]; a priori constraints [S071 pp. 18–23]; categorical neighbourhoods [S121 pp. 6–7, 20].
- Say–do: ✅ stated + practiced, six five-year periods (41 distinct works, 35 read in full); no contradiction.
- ⚠ **When and at what cost** a constraint is computable is a second axis [S123 pp. 2–3; S173 pp. 1, 5].
- ⚠ **The algorithm can override the default**: interrupted evaluations put relaxable constraints under EB [S123 pp. 3, 6].
- ⚠ **Semantics for inputs**: the neighbour set fixes "local"; stronger optimality has a stated price [S011 pp. 8, 22].



<a id="method-3"></a>

### Method 3: Guarantee ladder, bounded by counterexamples

**Evidence** (full evidence: references/research/09-evidence-ledger.md#method-3):
- Stated: "We admit that the flexibility in the choice of polling directions is exploited to lead to a weak result, but our point is that it can happen." [S005 p. 24]
- Practice: three counterexamples to Torczon's results [S025 TR pp. 3–12]; hierarchy (i)–(vii) [S002 p. 12]; GPS converging to a saddle [S020 pp. 13–15]; a peer's theorem refuted and repaired [S138 pp. 2–9].
- Say–do: ✅ stated + practiced, 1998–2026, seven five-year periods (39 distinct works, 32 read in full), with the corrections below.
- ✗ **Order**: the counterexamples came first (1998 Rice report [S025 TR pp. 1–3]); the GPS analysis supplements them [S002 pp. 3, 14].
- ✗ **Complexity is not absent**: bounds in a coauthored zeroth-order paper [S140 pp. 21–22] and the notes with Hare [S120 pp. 15–16; S124 pp. 10–11]; the MADS line stays asymptotic.
- ✗ **The erratum was a proof erratum**: "even though the statement of Proposition 4.2 is correct, its proof is not compatible with the final notation" [D001 p. 1].
- ⚠ **Beyond one's own theorems**: rival-failure toys [S129 pp. 5–6]; one counterexample per multiobjective indicator [S004 pp. 7–10].



<a id="method-4"></a>

### Method 4: Turn real blackboxes into public benchmark artifacts

**Evidence** (full evidence: references/research/09-evidence-ledger.md#method-4):
- Stated: "In fact, it seems that no work exhibits a realistic application specifically developed for BBO benchmarking." [S071 p. 3]
- Practice: STYRENE [S007 p. 31]; pooling data online in 2004 [S015 pp. 5, 15–16]; SOLAR frozen as a reproducible executable [S071 pp. 3, 13–32]; Micro-PRIAD [D006 pp. 6, 13, 23–31]; Cat-Suite [S130 pp. 3, 5–7]; a textbook appendix of five real blackboxes with software (2026) [B001 pp. 9, 21].
- Say–do: ✅ stated + practiced for the group's own benchmark papers, six five-year periods (35 distinct works, 33 read in full); ⚠ scope below.
- ⚠ **Scope**: no public release is mentioned for the partner blackboxes in S013, S032, S145, S084, S143 and S167; once, a scaled-down public twin [D006 pp. 4, 6, 22].
- ⚠ **Steps 2 and 5 are the STYRENE/MDO pattern**: SOLAR keeps physical units and credits values, not points [S071 pp. 17–18, 23, 28].



<a id="method-5"></a>

### Method 5: Budget-aware, cross-community benchmarking

**Evidence** (full evidence: references/research/09-evidence-ledger.md#method-5):
- Stated: the benchmarking summary fixes the currency first, the number of calls to the simulation, because each call is expensive (paraphrase) [S128 p. 4]; "having a test set that is representative of the ultimate goal is crucial." [S128 p. 4]
- Stated (textbook, with Hare): benchmarking is Chapter 4 of Part 1 in 2026, after only the naive algorithms of Ch. 3, in all three sample syllabi (the practical course ends with it), with added sections for constrained, surrogate and biobjective problems [B001 pp. 9, 11, 15, 18–19]; in 2017 it was an appendix [B001 pp. 16–17] (comparison of editions: reader's).
- Practice: PBTR vs COBYLA (smooth) and vs NOMAD (MDO) [S063 pp. 6, 17–23]; same-solver first, then three families [S172 pp. 16–19]; four families with h-profiles [S175 pp. 8, 11]; the benchmarking summary [S128 pp. 4–16].
- Say–do: ✅ for evaluation currency, profiles and fair baselines; ⚠ for "cross-community": 16 full cards compare across families, about as many only inside NOMAD (`08` §2.2).
- ✗ **StoMADS test set is version-dependent**: arXiv v1 uses 66 noisy Moré–Wild CUTEst instances [S053 p. 21], not YATSOp/STARS.
- ⚠ **Bounded by the group's own summary**: no derivative-based competitors, few algorithms at a time [S128 pp. 5, 9, 13–14].
- ⚠ **The currency moved**: CPU time [S015 pp. 10–13], Monte Carlo draws [S084 pp. 19–20], weighted effort [S128 p. 15].
- ⚠ **Partner-led application papers use single runs** [S204 pp. 17–19]; read Method 5 as a rule for algorithm papers.



<a id="method-6"></a>

### Method 6: The solver as research instrument

**Evidence** (full evidence: references/research/09-evidence-ledger.md#method-6):
- Stated: "In continuous development since 2001, it constantly evolved with the integration of new algorithmic features published in scientific publications." [S021 p. 1]; 2005, co-authored: the interest in direct search "came directly from users" [S077 p. 2].
- Practice: NOMAD C++ at ExxonMobil and Boeing, 2000–2003 [D016 pp. 3, 5, 16]; the 2014 anisotropic mesh made default [S202 pp. 104, 110]; release notes map versions to papers [S019 pp. 103–107]; version parity [S021 p. 14].
- Say–do: ✅ stated + practiced, six five-year periods (40 distinct works, 34 read in full); no contradiction.
- ✗ The first pass quoted a search-summary wording of this abstract [S021 p. 1].
- ⚠ **Prototypes outside NOMAD**: Python [S129 p. 19], MATLAB [S120 p. 21], a solver-agnostic wrapper [S173 pp. 18, 23], the CatMADS proof of concept [S121 p. 19], integrated later (next bullet).
- ⚠ **Features lag papers**: RobustMADS, StoMADS and categorical variables not yet ported in the NOMAD 4 version read [S021 pp. 4, 8, 14, 18]. Release 4.6.0 (2026-08-26) handles categorical variables, only through NomadBBO; RobustMads and StoMads are still announced for later (`references/sources/software/nomad-and-bbopt-notes.md`).



<a id="method-7"></a>

### Method 7: Generalize, then inherit

**Evidence** (full evidence: references/research/09-evidence-ledger.md#method-7):
- Stated: "The convergence results for ORTHOMADS follow directly from those already published for MADS, and they hold deterministically, rather than with probability one, as for LTMADS, the first MADS instance." [S006 p. 1]
- Practice: GPS as the Δᵖ = Δᵐ case of MADS [S001 p. 4]; OrthoMADS and QRMADS as ADS instances [S129 pp. 16–19]; PSD-MADS as an "apparent pollster" instance [S027 pp. 14–16]; eventually-static adaptation [S074 pp. 12, 14].
- Say–do: ✅ stated + practiced, 2001–2026: 22 distinct cards carry an instance, collapse or finite-change proof (listed in the ledger).
- ⚠ **Exclusivity**: ✅ for the three devices; moderate for the shared steps (Conn and Vicente lenses; Torczon's GPS framework [S002 pp. 1, 11]).
- ⚠ **Where inheritance fails, the papers say what is lost**: PSD-MADS loses the zeroth-order result [S027 p. 17]; StoMADS rehosts a supermartingale argument [S053 pp. 12–19].

