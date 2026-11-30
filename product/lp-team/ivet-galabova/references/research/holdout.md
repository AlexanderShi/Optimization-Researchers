# Ivet Galabova — sealed holdout

2026-11-30

Sealed until the validation is done: this is test material, not evidence. It must not appear in the Phase 2 record, in SKILL.md or among the Phase 4 exam's questions. To unseal an item after a validation, move it under a heading '## Unsealed (<date>)' at the end of this file.

## H1

**Source**

I. L. Galabova and J. A. J. Hall, *A quadratic penalty algorithm for linear programming and its application to linearizations of quadratic assignment problems*, arXiv:1804.09172v1, 24 April 2018. The error measure is defined in §3.2 on printed pp. 7 and 9. The comparison is in §4.1, printed pp. 12–13, Figure 2. [Authors’ preprint](https://arxiv.org/pdf/1804.09172#page=12)

**Question**

In 2018 you and Julian Hall find that Clp’s Idiot crash produces an accurate approximate solution on some linear programs and a poor one on others. How do you compare accuracy across instances, and how do you decide which properties of the LP help explain the difference?

**What they actually said or did**

1. *Joint practice.* To give each instance one accuracy measure, Galabova and Hall used the “product of the residual and objective error” (p. 9). The residual measured constraint violation, and the relative objective error used the known optimal value (p. 7).
2. *Joint practice.* They plotted that measure against the condition number of the constraint matrix “after the Clp presolve” (p. 12). They could compute the condition number for 29 of 30 LPs. The calculation for `storm_1000` exceeded their resources (pp. 12–13).
3. *Joint interpretation.* The accurate solutions occurred on LPs with low condition numbers. The linearizations of quadratic assignment problems stood out at the low end, alongside `maros-r7` (p. 13).
4. *Joint practice and interpretation.* Penalty methods’ reputation for handling degenerate problems gave them a second explanation to test. At the optimal basic solutions, they found “no meaningful correlation” between crash accuracy and either primal or dual degeneracy (p. 13).

**Why this one**

The choice of matrix, the excluded instance and the competing explanation give a grader three ways to distinguish this diagnostic from a general observation about ill-conditioning.

**Where it appears in the notes**

Both passages are the second bullet under §3, *Idea generation*. The same comparison appears in §4.1 of the accepted manuscript (DOI 10.1080/10556788.2019.1604702) and §4.2.1 of the thesis (DOI 10.7488/era/2974). [02-methodology.md, line 22](02-methodology.md#3-idea-generation) · [03-process-evidence.md, line 24](03-process-evidence.md#3-idea-generation)

## H2

**Source**

Ivet Galabova, *Presolve, crash and software engineering for HiGHS*, University of Edinburgh PhD thesis, 2022, DOI 10.7488/era/2974. See §3.2.3, the paragraph headed *Parallel rows and columns*, printed p. 20 (PDF page 21). [Thesis passage](https://era.ed.ac.uk/server/api/core/bitstreams/a7ae4781-0250-4104-a47c-92a96eaedf37/content#page=21)

**Question**

In the HiGHS presolver you described in 2022, you could implement dedicated eliminations for parallel rows and columns or rely on the rules already in place. Which choice do you make, and what behavior on the LP test set justifies it?

**What they actually said or did**

1. *Documented practice.* Galabova recorded that both dedicated elimination rules “were omitted” from this implementation (p. 20).
2. *Stated reason.* She judged the existing presolver’s performance “satisfactory” on the LPs tested with both rules absent (p. 20).
3. *Stated mechanism.* Repeated calculations of primal and dual implied bounds let other reductions remove many of the parallel rows and columns. Their order mattered. She attributed the eliminations to a combination of rules “applied in a suitable order” (p. 20).

**Why this one**

A developer following the published rule set could reasonably add both passes. Galabova’s reason for stopping depended on what happened to those same rows and columns while the existing rules ran.

**Where it appears in the notes**

In §1, *Research taste*, the second bullet covers this decision. In *What the experiments made her keep or drop*, the overlap is the **last sentence** of the first bullet, *Choosing default reductions*. [03-process-evidence.md, line 14](03-process-evidence.md#1-research-taste) · [06-trajectory.md, line 25](06-trajectory.md#what-the-experiments-made-her-keep-or-drop)

## H3

**Source**

Ivet Galabova (`galabovaa`) and the downstream SCIP user, ERGO-Code/HiGHS issue #2283, 2025. See the *Activity* entries 3–7 on 7–8 April and entries 9–10 on 9 May for Galabova’s closing comment and the closure. [Issue and dated replies](https://github.com/ERGO-Code/HiGHS/issues/2283)

**Question**

In April 2025 a user can build HiGHS 1.10.0, but when SCIP tries to link to it, CMake cannot find the target `highs::highs`. The user can try a workaround or wait for a release. What do you ask them to try, and on what evidence do you close the issue?

**What they actually said or did**

1. *Stated.* On 7 April Galabova identified a HiGHS bug and promised “a test and fix” for the upcoming release.
2. *Stated.* She asked the user to install HiGHS in a “custom installation directory” using `CMAKE_INSTALL_PREFIX`, then point SCIP’s `HIGHS_DIR` at `lib/cmake/highs` under that prefix (7 April).
3. *Observed by the user, then stated by Galabova.* The installed target was found, but its exported include path pointed to a nonexistent `/include`. Galabova said “I introduced it by accident” and directed the user to the `latest` branch for that second defect (7 April).
4. *Observed by the user and recorded in the issue.* On 8 April the user built SCIP, saw HiGHS listed among its external libraries and reported that toy problems appeared to work. Galabova closed the issue on 9 May with “Fixed in latest” and said the fix would go into the next release.

**Why this one**

A successful standalone build was already available. The two distinct downstream failures and the scope of the user’s retest make the decision to close this report checkable.

**Where it appears in the notes**

The second bullet of *Communication and research organization (layers 6–7)* contains the whole exchange, source S16. The scratch review `base-skills/ivet-galabova/phase1-review.md` also mentions the downstream retest in its *Source coverage* row for note 05. [05-peer-critique.md, line 44](05-peer-critique.md)

## H4

**Source**

Ivet Galabova (`galabovaa`), ERGO-Code/HiGHS. See the opening descriptions of PR #3409 (opened 13 October 2026) and PR #3530 (opened 3 November 2026), then the final two paragraphs of her 4 November reply to `mathgeekcoder` in #3530. [Original timing in PR #3409](https://github.com/ERGO-Code/HiGHS/pull/3409) · [Review exchange in PR #3530](https://github.com/ERGO-Code/HiGHS/pull/3530)

**Question**

In November 2026 a Windows build change for OpenBLAS makes one LP solve much faster with HiGHS’s HiPO solver, but the first build takes longer. In review, do you stand by the original speed estimate or revise it? How do your measurements explain the build time and the solve time?

**What they actually said or did**

1. *Reported practice.* Galabova had asked a colleague for a good LP on which to measure OpenBLAS and chose `qap12`. Its HiPO time went “from 12s to 3s” (#3409, opening description). In the follow-up she described that instance as “particularly sensitive” (#3530, 4 November).
2. *Stated correction.* Against MSVC-built OpenBLAS, HiPO took 21 seconds on a larger random LP that had taken 45. On small Netlib LPs she reported “only 10–20%” improvement. She revised the several-fold expectation in light of those other models (#3530, 3–4 November).
3. *Stated explanation.* She traced the x64 build cost to OpenBLAS compiling “14 CPU targets” with `DYNAMIC_ARCH=ON`. Locally that took 15 minutes, compared with 3.6 minutes for a single target with clang-cl and 3 minutes with MSVC (#3530, 4 November).
4. *Reported practice and limit.* Restricting the target list to Haswell, SkylakeX and Zen cut the local build to 6.5 minutes. She saw no measurable change in HiPO time on her AVX2 machine over “5 runs each on 4 LPs”. Her CPU could not test the AVX-512 kernels (#3530, 4 November).

**Why this one**

The review records why the first LP was chosen, how much the answer varied with the workload, and which hardware Galabova could test. A general request for more benchmarks leaves each judgment open.

**Where it appears in the notes**

In *Contradictions*, bullet 1, seal the timing discussion starting with the qualification of the speedup estimate. It recurs in *Differences from the prior*, bullet 4, and in the corrected-performance-claim phrase in *Gaps*, bullet 3. The scratch review `base-skills/ivet-galabova/phase1-review.md` repeats it in *What changed from the blind prior*, item 6, and in the last sentence of the final row of *Disagreements and their consequences*. [04-mentorship.md, lines 35, 42 and 49, sources S19–S20](04-mentorship.md#contradictions)
