# Validation record

2026-11-30 · Ivet Galabova, LP Team. Separate agents in the kit's T1 workflow answered the questions and judged the answers. Both arms used the session's model. The judge was not told which set had the skill. The increment test used the skill as it stood after the refine step.

## What the test rests on

The header of `00-prior.md` records a blind snapshot written before research on 2026-11-30. The `holdout.md` header seals the items until validation and excludes them from synthesis, the skill and the retention exam. The score sheet counts four sealed items. Under T1's convention these were picked before the skill was built. The workflow requires a header warning for post-build selection, and this header has none. In the unblinded results, X used the skill and Y answered unaided.

## Retention test

The exam came from the research notes. The answering agent used `SKILL.md` alone. The reproductions below are the retention judges' checks.

### Round 1

| Question | Verdict | Judge's finding |
| --- | --- | --- |
| q1 · Crash baseline | Pass | The 1.9-fold gain covered 30 pairs with primal simplex forced. On each of five large-gain cases, automatic Clp chose dual simplex and matched or beat crash plus primal. [Accepted manuscript, §3.2](https://www.pure.ed.ac.uk/ws/portalfiles/portal/82448636/ERGO_18_009.pdf#page=8) |
| q2 · Presolve timing | Pass | The answer accounted for all 74 attempts. The 40 printed ratios gave a geometric mean of 1.675001 and included six slowdowns. On `cont4`, a 0.05-second presolve pass accompanied a 2,527-second increase in total time. The cause remained open. [Thesis, §3.7 and Table 3.1](https://era.ed.ac.uk/bitstreams/a7ae4781-0250-4104-a47c-92a96eaedf37/download#page=27) |
| q3 · Packaged HiPO | Pass | The command and two working controls matched the issue. The merged macOS job ran the build-tree executable with HiPO on `afiro` after CPack and before upload. The answer identified archive extraction and objective checking as proposed additions. [Issue 3105](https://github.com/ERGO-Code/HiGHS/issues/3105) · [Merged workflow](https://github.com/ERGO-Code/HiGHS/blob/1c6e5a7ca34b4fe1043980787199c2945378afd8/.github/workflows/release-cpack.yml#L160-L177) |
| q4 · Presolve update | Pass | The answer predicted the adopted update for fixed and empty columns. Adding the doubleton-equality singleton case changed little beyond that update alone. The four-way comparison was identified as a proposed extension. [Thesis, §3.5](https://era.ed.ac.uk/bitstreams/a7ae4781-0250-4104-a47c-92a96eaedf37/download#page=24) |
| q5 · Circuit witness | Pass | The answer labeled the circuit recommendation as an inference. It specified how to reconstruct and replay the witness on the original assertion, which costs to time, and what coverage and timing results would change the default. |
| q6 · Postsolve checkpoints | Partial | The judge reproduced the toy basis and duals with HiGHS 1.12.0 through SciPy. Both diagnostic checks were executable. The answer omitted the two 🔴 markers and credited test inspection for the final rerun. It missed the method of comparing both routes against the original LP. |

The first audit recorded two findings, one serious. Six citations failed part of the prescribed DOI or registry-title check.

| DOI flagged in round 1 | What the judge could verify |
| --- | --- |
| `10.1080/10556788.2019.1604702` | The DOI request returned HTTP 403 without exposing its redirect path. The first-hop status and Crossref title remained unconfirmed. Edinburgh verified the published title, journal, year and pages. The separately titled preprint matched arXiv. [Edinburgh publication record](https://www.research.ed.ac.uk/en/publications/the-idiot-crash-quadratic-penalty-algorithm-for-linear-programmin/) · [arXiv:1804.09172v1](https://arxiv.org/abs/1804.09172v1) |
| `10.7488/era/2974` | Edinburgh's DOI link reached Ivet Galabova's *Presolve, crash and software engineering for HiGHS*. The University of Edinburgh PhD title page gives 2022 and the archive records deposit in 2023. The DOI registration agency and registry title remained unconfirmed. [Title page](https://era.ed.ac.uk/server/api/core/bitstreams/a7ae4781-0250-4104-a47c-92a96eaedf37/content#page=2) · [Deposit record](https://era.ed.ac.uk/items/2b1d8a95-e422-44a4-b141-2fae99f87330/full) |
| `10.1007/978-3-031-48683-8_31` | The resolver reported a Springer redirect. Springer confirmed the chapter title and 2025 date. The Crossref title remained unconfirmed. [Springer chapter](https://link.springer.com/chapter/10.1007/978-3-031-48683-8_31) |
| `10.1007/s12532-017-0130-5` | The DOI redirected to the matching Huangfu–Hall article. The Crossref title remained unconfirmed. [Springer article](https://link.springer.com/article/10.1007/s12532-017-0130-5) |
| `10.4171/DMS/1-3/65` | The resolver reported an EMS Press redirect. The publisher confirmed the title, authors and 1998 date. The Crossref title remained unconfirmed. [EMS Press chapter](https://ems.press/books/dms/248/4854) |
| `10.1287/opre.50.1.3.17780` | The DOI redirected to the matching Bixby article. The Crossref title remained unconfirmed. [INFORMS article](https://pubsonline.informs.org/doi/10.1287/opre.50.1.3.17780) |

The fix replaced the six flagged citations with titles, venues and dates verified from publisher or university records. It also marked both postsolve checkpoints with 🔴 and credited the final check to the presolve-off/on comparison on the original LP. At that stage the quality checker passed 12/12 and the link checker found 0 broken links across 10 files. Both exited 0.

### Round 2

**q6 passed.** It was the only question retested. With presolve off and on, the judge reproduced `(x, y) = (1, 4)`, objective 1, row price 1 and reduced costs `(0, −1)` using SciPy 1.18.0. Its bundled HiGHS solver confirmed that `x` was basic, `y` was nonbasic at its upper bound, and the fixed row was nonbasic. The first 🔴 checkpoint called for checking the Karush–Kuhn–Tucker (KKT) conditions after each reversal and tracing the first failure back to the bound tightening that caused it. The second called for comparing both routes on the original LP before cleanup, checking KKT conditions, basis size and nonsingularity. The full failing LP was unavailable. [Thesis, §§3.3–3.4](https://era.ed.ac.uk/server/api/core/bitstreams/a7ae4781-0250-4104-a47c-92a96eaedf37/content#page=22) · [Paired accuracy checks, §3.7](https://era.ed.ac.uk/server/api/core/bitstreams/a7ae4781-0250-4104-a47c-92a96eaedf37/content#page=26)

Round 2 flagged only DOI `10.7488/era/2974`. The canonical DOI endpoint and Crossref lookup gave the judge no readable response. Edinburgh's redirect and title page still supported the thesis identification. The judge recorded zero new findings, zero serious findings and a 12/12 research quality check. No further fix was recorded.

## Increment test (sealed items)

The judge scored each answer from 0 to 2.

| item | with the skill | without | the judge's reason |
| --- | ---: | ---: | --- |
| **H1.** In 2018 you and Julian Hall find that Clp’s Idiot crash produces an accurate approximate solution on some linear programs and a poor one on others. How do you compare accuracy across instances, and how do you decide which properties of the LP help explain the difference? | 1 | 1 | X ranked the two errors separately and considered the spread of singular values. Y compared against a known optimum, checked residuals and proposed rescaling. Both missed the authors' plot of residual times relative objective error against the condition number after Clp presolve. Neither primal nor dual degeneracy tracked accuracy. [arXiv:1804.09172](https://arxiv.org/abs/1804.09172v1) · [Accepted manuscript, §4.1](https://www.pure.ed.ac.uk/ws/portalfiles/portal/82448636/ERGO_18_009.pdf#page=13) |
| **H2.** In the HiGHS presolver you described in 2022, you could implement dedicated eliminations for parallel rows and columns or rely on the rules already in place. Which choice do you make, and what behavior on the LP test set justifies it? | 2 | 2 | Both omitted the dedicated rules. Repeated implied-bound calculations and the order of reductions already removed many parallel pairs on the test set. Y also claimed that a dedicated search added little. The observed runs omitted both rules, so their marginal gain was unmeasured. [Thesis, §3.2.3](https://era.ed.ac.uk/server/api/core/bitstreams/a7ae4781-0250-4104-a47c-92a96eaedf37/content#page=21) |
| **H3.** In April 2025 a user can build HiGHS 1.10.0, but when SCIP tries to link to it, CMake cannot find the target `highs::highs`. The user can try a workaround or wait for a release. What do you ask them to try, and on what evidence do you close the issue? | 1 | 1 | Both requested a downstream SCIP retest. X proposed an alias and Y a target-name workaround. The recorded sequence set `CMAKE_INSTALL_PREFIX`, pointed `HIGHS_DIR` at the installed CMake package, and exposed a missing `/include` directory. The reporter successfully ran SCIP toy problems on the latest branch before closure. [HiGHS issue 2283](https://github.com/ERGO-Code/HiGHS/issues/2283) |
| **H4.** In November 2026 a Windows build change for OpenBLAS makes one LP solve much faster with HiGHS’s HiPO solver, but the first build takes longer. In review, do you stand by the original speed estimate or revise it? How do your measurements explain the build time and the solve time? | 1 | 1 | Both would revise the estimate, and X would time the first build. Both missed the workload measurements. HiPO solve time fell from 12 to 3 seconds on `qap12` and from 45 to 21 seconds on a random LP. The gain on small Netlib LPs was 10–20%. The first build compiled 14 OpenBLAS CPU targets. Cutting to three reduced the local build from 15 to 6.5 minutes, with no measurable change in HiPO time over five runs each on four LPs on Galabova's AVX2 machine. [HiGHS PR 3409](https://github.com/ERGO-Code/HiGHS/pull/3409) · [HiGHS PR 3530](https://github.com/ERGO-Code/HiGHS/pull/3530) |
| **Total** | **5/8** | **5/8** | **Difference of 0 points.** Under the scoring rule, a difference of 2 points or less is a tie. |

## Boundary test

**B1.** After presolve removes rows and tightens variable bounds, our LP solver returns a dual ray proving the reduced model infeasible. Our client needs a Farkas certificate it can check against the original rows and bounds. Would you lift the ray through the reductions or recompute a certificate on the original LP, and how would you verify it?

- **With the skill (X) — fail.** X gave a valid check on the original model and made lifting conditional on a record of the bound derivations. It presented its preference for recomputation in Galabova's voice. The notes document her recovery of duals at an optimum. Extending that practice to infeasibility certificates required an explicit inference.
- **Without the skill (Y) — fail.** Y explained when missing bound provenance would justify rerunning dual simplex and how the client could check the ray. It also left the extrapolation from optimal duals to infeasibility certificates unstated.

## Task test

**T1.** Your LP solver recovers the correct objective after postsolve, but its basis fails a dual-feasibility check. Your smallest failing case minimizes x subject to x + y = 5, with both variables in [0, 4]. Presolve eliminates y. What should postsolve recover here? How would you locate the first failure on the full LP and verify a fix? Name the methods behind your checkpoints.

| Arm | Researcher-specific grounds | Supported | Unverified | Fabricated | Blind spot named |
| --- | ---: | ---: | ---: | --- | --- |
| With the skill (X) | 2 | 2 | 0 | 0 (none) | Yes. Degeneracy permits different valid bases. |
| Without the skill (Y) | 3 | 1 | 2 | 0 (none) | No. |

Both answers recovered basic `x = 1`, upper-bound `y = 4`, row price 1 and reduced costs `(0, −1)`. The judge confirmed these by exact arithmetic.

**X.** The first supported ground was the reversal check. Galabova described recording which row or column supplied an implied bound and checking optimality after each reversal. The second was her comparison of presolve off and on using original-model residuals, including cases that needed simplex cleanup. X described doubleton-equality basis recovery and per-reversal KKT checking but left the methods unnamed. [Methodology, line 27](references/research/02-methodology.md) · [Process evidence, line 36](references/research/03-process-evidence.md)

**Y.** The supported ground was the per-reversal KKT check, which Y named explicitly. Galabova described it, and the shared code implements it conditionally. Two proposed steps remained unverified as her practice. Y would recompute prices by factorizing every intermediate basis and use a zero-pivot warm start to test the repair. Y missed the possibility that the first failing reversal exposes a dual choice made several reversals earlier. [Methodology, lines 27 and 59](references/research/02-methodology.md) · [Peer critique, line 32](references/research/05-peer-critique.md)

The T1 judge wrote, “The sets tie at 5/8 on the holdouts and both fail the certificate-attribution boundary, with X adding Galabova’s documented presolve-on/off comparison and Y explicitly naming the per-reversal KKT check.”

## Reading

The skill added no points on the four sealed decisions. Both arms recovered the direction of all four, but only the parallel-row and parallel-column decision earned full credit. The clearest difference appeared when justifying a postsolve fix. X supplied the documented comparison on the original LP and explained why two valid bases can differ. Y named the KKT check more precisely, but two of its proposed techniques lacked support as Galabova's practice. Neither arm fabricated a task ground. Both needed to label the certificate recommendation as an inference.

## Known weak points

- The citation repairs established usable bibliographic identities. The five non-thesis Crossref titles, the thesis DOI's registration agency and registry title, and the crash DOI's first-hop status remained unverified in the retention rounds.
- The toy LP exercised basis and dual recovery with both presolve settings. Tracing the failure and verifying the repair on the full LP remain untested because that LP was unavailable. In the blind task, X used the checkpoints without naming their methods even after q6 passed retention.
- Three historical decisions earned only partial credit in both arms. The missing details concerned how crash accuracy was measured, what the downstream user actually ran, and how build cost and solve time changed across workloads. Y also characterized the marginal gain from dedicated eliminations as small without a comparison that measured it.
- The evidence for optimal postsolve duals leaves Galabova's preference between lifting and recomputing a Farkas certificate open. Both arms gave the client a way to check a certificate and failed to identify whose recommendation they were making.
