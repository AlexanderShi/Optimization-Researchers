# Signature Work Anatomies
Moved verbatim from SKILL.md (TB); later edits are in the git history.

<a id="anatomy-3"></a>

### Algorithm 1027: NOMAD version 4: Nonlinear optimization with the MADS algorithm (ACM TOMS 48(3):35, 2022, 10.1145/3544489; arXiv v2 read in full [S021])

| Dimension | Content |
|---|---|
| Origin | "In continuous development since 2001" [S021 p. 1]; NOMAD 3's minor-release growth and unanticipated algorithm interactions led to a full redesign [S021 pp. 2–3]. |
| Why then | Features had outgrown NOMAD 3; NSERC grants with Hydro-Québec, Rio Tinto and Huawei-Canada [S021 p. 18]. |
| Key insight | Nested Start/Run/End components so new algorithms plug in; the Search's theory contract as plug-in interface; a shared evaluation queue [S021 pp. 5–11]. |
| Minimal evidence | "Comparing the performance of the two versions is crucial to validate that algorithms have been correctly coded." [S021 p. 14]; parity on 53 smooth and 18 constrained problems, 10 seeds; up to 3.3× on 8 cores [S021 pp. 14–17]. |
| Abandoned paths | Not yet ported in the version read: VNS, BiObjective, ORTHO N+1, RobustMADS, StoMADS, categorical variables [S021 pp. 4, 8, 14, 18]. |
| Reception | The standard NOMAD citation; outside uses [S021 p. 2]; later algorithms built on it [S121 p. 19]. |
| Methods shown | Method 6, Method 5, Method 1, Method 7 |



<a id="anatomy-4"></a>

### solar: A solar thermal power plant simulator for blackbox optimization benchmarking (Optimization and Engineering 2024/25, 10.1007/s11081-024-09952-x; arXiv 2406.00140 v1 read in full [S071])

| Dimension | Content |
|---|---|
| Origin | A 2015 MSc model [S071 pp. 3, 35] released into a gap: "In fact, it seems that no work exhibits a realistic application specifically developed for BBO benchmarking." [S071 p. 3] |
| Why then | NSERC Alliance–Mitacs grant with Hydro-Québec [S071 p. 1]. |
| Key insight | One physics simulator with switches (instance, seed, replication, fidelity) and non-trivializing constraint models, frozen as release 1.0 with a self-check [S071 pp. 3, 11–27]. |
| Minimal evidence | LHS vs NOMAD feasibility; data profiles from 30 starts for NOMAD 3, NOMAD 4 and CMA-ES, none systematically reaching the best known value [S071 pp. 24–30]. |
| Abandoned paths | Simplifications stated with their bias; only best values published [S071 pp. 8, 13, 28]; "Some bugs may still be present in the code, as is often the case in real blackbox problems." [S071 p. 23] |
| Reception | Four solver families benchmarked on it [S175 pp. 7–11]; reused in the group's algorithm papers [S129 pp. 24–25]; outside uptake not verified. |
| Methods shown | Method 4, Method 5, Method 2 |



<a id="anatomy-5"></a>

### Convergence results for generalized pattern search algorithms are tight (Optimization and Engineering 5:101–122, 2004, 10.1023/B:OPTE.0000033370.66768.a9; read via its precursor, Rice CRPC-TR98779, 1998 [S025])

| Dimension | Content |
|---|---|
| Origin | ✗ Corrected (first pass: "follows the 2003 GPS analysis"): the 1998 Rice report probes Torczon's 1997 results [S025 TR pp. 1–3]; the GPS analysis supplements it [S002 pp. 3, 14]. |
| Why then | Torczon's GPS theory was new; Audet had just started his NSERC postdoc at Rice [S025 TR pp. 2–3]. |
| Key insight | Turn the algorithm's legal freedoms against it on the smallest C¹ function defined only where the iterates go: convergence to a maximizer, a nonzero-gradient accumulation point, infinitely many accumulation points [S025 TR pp. 4–12]. |
| Minimal evidence | Closed-form iterates per cycle proved by induction [S025 TR pp. 6–12]; the journal's six examples unread; ADS credits it with showing a rational τ is necessary [S129 p. 11]. |
| Abandoned paths | No repair in the report; repairs came later [S002 pp. 9–12; S011 p. 15]. |
| Reception | The device recurs in [S020 pp. 13–15; S007 pp. 19–21; S138 p. 4]. |
| Methods shown | Method 3 |

