# Timo Berthold · Deep-reading synthesis

2026-12-12. Targeted solver engineering pass. The first eight public texts and five additions were chosen by question. See [the increment](#increment-2-2026-12-12) for the new evidence. [Coverage](07-paper-cards.md) and [versions](09-evidence-ledger.md#card-key) are explicit. This file records the inference from evidence to decision procedures. It is neither a complete bibliography nor an independent test of how well the skill works.

## Coverage

Thirteen texts, nine read in full and four partially, no abstract-only cards. H001 and H002 use selected thesis passages. R002 uses method and experiment sections plus table checks. The fourth partial reading is R005. All thirteen quotations were matched against the local extracted texts. Batch labels in the generated index denote the format, so use each row’s read level for coverage. H001 and R001 overlap. R002 and R003 are echoed by H002. The method table covers the initial eight only. Its counts measure recurrence. The five later contributions are listed separately.

## Evidence per existing method

No inherited member methods were present. Candidate links were coded during reading. The four proposals below survived the checks for the first member skill. Here E means direct evidence and V means a variant.

| Proposed method | E | V | Stated aim and observed practice |
|---|---:|---:|---|
| 1. Choose the search by the point available | 3 | 3 | Find an opening without waiting for an LP [R002 pp. 3–4]. Switch the input contract among propagation, LP-optimal rounding and feasible reference searches [H001 pp. 37–41, 67–73] [R001 pp. 3–4] [H002 pp. 107–115]. |
| 2. Price the restricted solve before launching it | 5 | 2 | Give up isolated hits for speed [R002 p. 4]. Track physical work, setup, success and proximity to other calls [H002 pp. 111–113] [H001 pp. 68–76]. |
| 3. Knock out the plugin and its family | 6 | 2 | Identify complementary contribution [R002 pp. 16–17]. Compare single and family removals [H001 pp. 77–83] and isolate increments [D002 pp. 9–10]. |
| 4. Follow the incumbent path and protect the proof | 3 | 5 | Measure time and solution quality [R003 pp. 3–8]. Inspect proof cost and withhold timing when numerical outcomes disagree [H002 pp. 115–116, 123–125] [D001 pp. 3, 6–7]. |

No direct contradiction was coded against the four decision procedures. Table inconsistencies below constrain individual claims. These methods synthesize behavior across studies. No single study is claimed to run every step.

## Variants and contradictions

- **Point quality.** A higher integral fraction before cuts did not translate into more roundable MIPs [H002 pp. 117–119]. An unfinished LP iterate is a useful guide in CHAP [D002 pp. 8–9], whereas the thesis’s diagnostic concerns the selected optimum [H002 p. 114].
- **Timing.** The 2006 fixed stall cap differs from the later adaptive budget [H001 p. 41] [H002 pp. 112, 123–124]. The LP guiding a neighborhood can itself change after an earlier incumbent [H002 p. 124].
- **Counting.** The thesis calls 64 post-cut children infeasible while noting one unresolved case. Grouping Table B.6 by solution present and time limit gives 63 proven absent and one unresolved. The integrated count line says 160 while 159 instance rows appear in Table B.13 [H002 pp. 116–119, 123–124, 275–277, 295–297].
- **Claims.** Avoid the blanket single-removal percentage from the later SCIP summary where its RENS node claim conflicts with the table [R001 p. 5] [H001 p. 79]. For CHAP, the main-text and appendix definitions differ [D002 pp. 9–10, 12]. Preserve the reported numbers with warning and request the scoring inputs.
- **Objective scale.** The early thesis’s relative primal gap and the later bounded gap have different zero behavior [H001 pp. 11–13] [R003 pp. 4–5]. Compare raw values within their original definitions.

## Promotions

### 1. Choose the search by the point available

- **Recurrence.** Early RENS and RINS [H001 pp. 37–41, 67–69], propagation [R002 pp. 8–14], center preferences [R004 p. 6] and approximate-iterate repair [D002 pp. 8–9] make the input matter in different projects.
- **Say–do.** The desire to start before the first LP leads to a no-initial-LP procedure, with an explicit completion step for continuous variables [R002 pp. 4, 9–10, 14].
- **Execution.** Snapshot the available point, its provenance and feasibility. Route to the cheapest legitimate move. To diagnose a failed rounding, freeze its point and optimize the whole rounding neighborhood [H002 pp. 107–116].
- **Exclusivity.** The discriminating test is a feasible-rounding oracle at a specific point before declaring a rounding rule deficient. It separates an impossible target from failed search. Other researchers also use neighborhoods.

### 2. Price the restricted solve before launching it

- **Recurrence.** Two size checks, parent-relative work, backtracking caps and shared acquisition costs recur across the RENS, propagation and analytic-center studies [H002 pp. 111–113] [R002 pp. 15–16] [R004 pp. 6–7].
- **Say–do.** The explicit warning about costly copies is realized as a fixed setup debit, a separate stall limit and a hard cap [H002 pp. 112, 123–124].
- **Execution.** Screen discrete progress, debit setup, inspect the presolved residual, then check cumulative use. Spread calls by depth and suppress redundant parent sets [H001 pp. 70–75] [H002 pp. 111–113].
- **Exclusivity.** An integer-only fixation score passes the wrong examples when almost all LP columns remain. The second screen can reverse the launch decision [H002 pp. 111–112, 117].

### 3. Knock out the plugin and its family

- **Recurrence.** Early SCIP removals [H001 pp. 77–83], propagation combinations [R002 pp. 16–17], whole-family ablations [R003 p. 6] and incremental workers [D002 pp. 9–10].
- **Say–do.** The desired complementarity in the propagation paper is measured with three configurations, including the candidate on its own [R002 pp. 16–17].
- **Execution.** Compare default with single removal, family removal and a controlled return. Collect all-instance and eligible-case counts, including cases where intervention never ran [H001 pp. 74–81].
- **Exclusivity.** The hard-set reversal between single and whole dive removal can convert a deletion into a scheduling question. Winner counts alone cannot recover the same signal [H001 pp. 80–83].

### 4. Follow the incumbent path and protect the proof

- **Recurrence.** Early bound traces [H001 pp. 82–83], the integral experiment [R003 pp. 4–8], proof and timeouts in embedded RENS [H002 pp. 123–125], and the scaling reliability study [D001 pp. 3, 6–7].
- **Say–do.** Time-to-first can be dominated by startup. The alternative integrates all improvements and compares area and proof [R003 pp. 3–8]. The scaling paper withholds a timing comparison on the inconsistent set [D001 p. 7].
- **Execution.** Record every accepted improvement and its source. Integrate the preceding gap through a fixed horizon. Separate coverage, condition warnings, unresolved proofs and time.
- **Exclusivity.** A first feasible win, an area win and a proof win can disagree. The combination forces a release decision to identify which service it improves, including the possibility of declining to rank speed at all.

## New heuristics

Seven operational checks were selected. Tag the point [R001 pp. 3–4], price the continuous tail [R002 pp. 9, 15], preserve child status [H002 p. 116], spread or deduplicate repeated work [H001 pp. 68–73], charge unsuccessful setup [H002 p. 112], freeze the reference [R003 pp. 4–5] and verify disagreements before ranking [D001 pp. 6–7].

## Candidate pool

- A learned scaling selector appears in one card [D001 pp. 3–7]. No evidence here for a Berthold-trained general heuristic scheduler.
- Cross-device pool exchange appears in one card [D002 pp. 3–9]. A case for a worker ablation, insufficient to establish a standard portfolio design.
- Full-region center sharing appears in one card [R004 pp. 5–7]. A useful variant of charging setup.
- No further clusters were nominated in the digest candidate fields. No prior skill-blind baseline was generated in this member pass. These selections do not demonstrate incremental value by themselves.

## Technique inventory

- **Proof devices.** Restrict the integer box exactly and specify what a negative certificate rules out [H002 pp. 107–110]. Enumerate only changes of row state [R002 pp. 10–12].
- **Design.** Keep the mixed pump's weight with the target [H001 pp. 31–35]. Distinguish limited local search from a diagnostic [H002 pp. 114–116].
- **Evaluation.** Compare isolated, joint and removed versions [R002 pp. 16–17] [H001 pp. 77–81]. Stratify by data quality before crediting time [D001 pp. 6–7].
- **Writing.** Pair pseudocode with one hand trace [R002 pp. 11–14]. Show a bound path with provenance [R001 pp. 5–6].

## Trajectory as seen in the full texts

The question shifts from which plugin to call to how much evidence a partially processed point can provide. Early SCIP starts from LP optima or incumbents [R001 pp. 3–4]. Propagation and CHAP attack different kinds of LP wait [R002 pp. 8–10] [D002 pp. 8–9]. The value of the extra work remains central.

## Collaboration pattern

The early diploma thesis distinguishes attribution from implementation [H001 pp. 5, 24, 37, 67, 83]. The propagation and scaling reports are joint with Gregor Hendel [R002 p. 3] [D001 p. 1]. Avoid allocating the design of the center heuristic or the GPU kernels to a particular coauthor [R004 pp. 3, 6] [D002 pp. 1–2].

## Rejected updates

No automatic switch from a fixed rule to a learned scheduler, no transfer of a five-minute competition result to a proof solver, no claim that more integral coordinates predict a feasible rounding, and no inference of current vendor defaults [D001 pp. 1–4] [D002 pp. 9–11] [H002 pp. 117–119] [R004 pp. 5–7].

## Open gaps

Every chosen file had open text. Selection leaves other papers, most thesis chapters, production tuning, unavailable benchmark data, the complete book and personal testimony outside the evidence. The [code note](../rens-budget.md) addresses one specific open implementation, without execution. The [ledger](09-evidence-ledger.md) records the supporting pages.

## Increment 2 (2026-12-12)

Read the [four full manuscripts](cards/c2-01.md) and [one selection](cards/s2-01.md) in a second round. These are joint papers. The evidence changes how to implement and test the four existing methods.

- **Method 1 and heuristic 1.** Sequences create two distinct inputs. Rounded pump targets may violate the LP. Use their individual distances in projection. LP-feasible history supplies extrema for an integer box. Retaining the original point gives an inclusion test [R008 pp. 4–9].
- **Method 2 and heuristics 4–5.** Repeated local search has a deferred cost. Time spent moving between nodes can increase even as the tree shrinks [R005 p. 11]. Keep a ledger of imported objects. In a pump fallback chain charge both attempts [R008 pp. 11–12]. In tree separation keep the status quo when the predicted exception lacks sufficient support, a choice the authors illustrate with a conservative deployment rule [R007 p. 9].
- **Method 3.** Compare the same infeasibilities without feedback before measuring normal solver interactions [R009 pp. 19–22]. Remove imports by channel [R005 pp. 16–17]. Count root solves and exceptions in deployment, retaining the conditional analysis separately [R007 pp. 7–9]. Compare the projection scale without enumeration and then with the fallback [R008 pp. 12–14].
- **Method 4 and heuristics 6–7.** Use the confined area when the user values early progress, fixing both terminal weight and horizon. Test any fast update against the definition at zero and sign changes [R006 pp. 4–8, 15–16]. Even a valid inequality can lose its role as a conflict after elimination. Verify the contradiction under the earlier bounds [R009 pp. 8–10].
- **Rejected updates.** No new core method. The pure integer CP thresholds are historical and carry no evidence for continuous variables [R005 pp. 13–17]. A local MINLP solver experiment cannot authorize unsafe cuts in a global MIP solver [R006 pp. 11–13]. Permuted copies of a problem do not test transfer to unseen models [R007 pp. 5–7]. The unconstrained distance theorem does not promise an integral LP projection [R008 pp. 8–9]. A graph fallback remains necessary in the reported implementation [R009 pp. 17–19].
