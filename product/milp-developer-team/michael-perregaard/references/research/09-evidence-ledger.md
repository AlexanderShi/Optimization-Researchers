# Evidence ledger · Michael Perregaard

Research date 12 December 2026. The methods and tests below are a reconstruction. Stated means sole-author public material, co-signed means a joint paper, team means a presentation of company work. A test proposed here is an inference for the reader's solver.

<a id="card-key"></a>

## Card key

Use the [reading index](07-paper-cards.md) for all 15 works and their 19 card entries and the [version map](../sources/publications/scholar.md) for access and source limitations. These are the ten paged sources. A file page counts from one. For manually indexed texts use the printed folios. D010 TR starts at Arabic page 1.

| ID and card | Reading | Source and locator |
|---|---|---|
| [D001](cards/s2-01.md#d001) | Partial, co-signed | Brüngger et al., [IPPS manuscript](https://static.aminer.org/pdf/PDF/000/408/330/joining_forces_in_solving_large_scale_quadratic_assignment_problems_in.pdf), 1997 record. File pp. 5–10. |
| [D003 TR](cards/s2-01.md#d003) | Partial, co-signed | Clausen et al., [August 1996 manuscript](https://www.researchgate.net/publication/2581790_On_the_Applicability_of_Lower_Bounds_for_Solving_Rectilinear_Quadratic_Assignment_Problems_in_Parallel), 19 numbered pages. The 1998 publication uses different pagination. |
| [D005](cards/c2-01.md#d005) | Full, co-signed | Brüngger et al., [ZRAM manuscript](https://www.cs.unb.ca/~bremner/software/zram/jpdc_qap.pdf), 1998 record, file pp. 1–14. Trials overlap D001. |
| [D010 TR](cards/s2-01.md#d010) | Partial, co-signed | Laundy et al., [RUTCOR 2–2007](https://rutcor.rutgers.edu/2007.html), [indexed report](https://www.academia.edu/49329219/Solving_Hard_Mixed_Integer_Programming_Problems_with_Xpress_MP_A_MIPLIB_2003_Case_Study), printed pp. 1–22. Section and table numbers refer to that report, separate from the 2009 journal paper. |
| [R001](cards/cuts.md#r001) | Partial, sole author | Perregaard, [Enhancements of Lift-and-Project Cuts](https://citeseerx.ist.psu.edu/document?doi=ac09c9e6035a53969d3d3c3bc7070910bde68c0e&repid=rep1&type=pdf#page=1), 1997 manuscript. 24 numbered pages. |
| [D006](cards/c02.md#d006) | Full, co-signed | Clausen and Perregaard, [best-first and lazy depth-first](https://doi.org/10.1023/A:1018952429396), 1999. [PDF](https://www.iro.umontreal.ca/~gendron/Pisa/References/BB/Clausen99.pdf), pp. 1–17. |
| [D008 TR](cards/cuts.md#d008) | Partial, co-signed | Balas and Perregaard, [April 2000 manuscript](https://citeseerx.ist.psu.edu/document?doi=6501b6ca2d455de86fb2c51a33b6b1b0d03606a1&repid=rep1&type=pdf#page=1), 34 numbered pages. [Journal record](https://doi.org/10.1016/S0166-218X(01)00340-7), 2002. Only manuscript pages used. |
| [D009](cards/cuts.md#d009) | Partial, co-signed | Balas and Perregaard, [the precise correspondence](https://doi.org/10.1007/S10107-002-0317-Y), 2003, [public article text](https://www.researchgate.net/publication/220588838_A_precise_correspondence_between_lift-and-project_cuts_simple_disjunctive_cuts_and_mixed_integer_gomory_cuts_for_0-1_programming). File pp. 1–25 equal article pp. 221–245. |
| [R002](cards/c02.md#r002) | Full deck, team | [ICMS 2016 deck](https://raw.githubusercontent.com/ambros-gleixner/ICMS2016/master/slides/berthold.pdf), 27 slides. Timo Berthold presented. Credit on slide 1 includes Perregaard and James Farmer. The [organizer](https://github.com/ambros-gleixner/ICMS2016) also lists Stefan Heinz for the contribution. |
| [D012 TR](cards/c02.md#d012) | Full report, co-signed | Berthold, Perregaard and Mészáros, [ZIB-Report 17-42](https://optimization-online.org/wp-content/uploads/2017/07/6131.pdf), 2017. File pp. 3–8 equal printed pp. 1–6. [Proceedings record](https://doi.org/10.1007/978-3-319-89920-6_22), 2018. |

The [context batch](cards/a01.md) remains the only reading for D002, D004, D007 and D011 (abstract) and D013 (metadata). It supplies no technical page citations. The paged readings above supersede its other four entries. D011, D013 and R002 share a title and research line. Count the paged evidence once.

<a id="method-1"></a>

## Method 1: Match the cut target before reducing the generator

**Stated aim.** The sole-author experiment asks how to get additional benefit from an expensive disjunction [R001 p. 1]. The public [CMU proposal](https://aco.math.cmu.edu/seminar20012002.html) later distinguishes the two-term correspondence from the multi-term program.

**Evidence across three papers.** In one study a smaller original-variable space recovers different fractions of the LP-to-disjunction gap. On FXCH3, the two-binary S1, S2 and full comparison is 41, 49 and 282 variables for 63%, 98% and 100% [R001 pp. 17–18]. Another study retains the original-variable space while screening multipliers, yielding average column counts of 1,984 and 313.4 on p2756 and a bound of 2,880 in both arms. The p0548 and mod010 rows move in opposite directions [D008 TR pp. 23–26, 30–31]. The third maps corresponding normalized CGLP solutions to tableaus and compares the explicit and implicit paths from matched starts [D009 pp. 3–9, 16, 18–23].

**Decision.** Separate validity, comparison at the same point, and the quality of the accepted set after reoptimization. A lifted valid inequality can differ from the optimum in the full space [D008 TR pp. 14–17]. A tableau representation can be exact in scope while its implementation omits a tie step [D009 pp. 20–21]. A developer should seek a counterexample before asserting equivalence.

<a id="method-2"></a>

## Method 2: Charge extra work to the whole search

**Stated aim and practice.** A fixed separator comparison in MIPO includes both an enhanced generator and its management burden. P0201 saves nodes yet increases solve time for the separate iterative arm. TSP43 benefits from repeated common-space separation [R001 pp. 12, 21–24]. The joint survey's seven-case tree comparison includes a resource limit for 10teams and a faster run with more nodes for san200-0.9-3 [D008 TR pp. 30–32].

**Other settings.** The stripped QAP codes change the preferred selector and the parallel LA20 row has fewer nodes at a higher time [D006 pp. 9–10, 12, 14–16]. A 36% initial LP improvement corresponds to only about 2% overall in one concurrent race. The report's joint barrier comparison and its rare-success feasibility test concern different endpoints [D012 TR pp. 5–7].

**Variants.** The split study records pivot savings and elapsed losses at the root. It does not establish net full-tree time [D009 pp. 21–25]. The deck reports usage and relative speed, with different sample sizes for two scheduler sweeps [R002 pp. 14–16, 22–23].

**Bound comparison.** The Gilmore–Lawler bound (GLB) calculation also supplies branching data. The full-effort trial evaluates the candidate even after a GLB cutoff. The timed trial screens first and allows an early exit [D003 TR pp. 8, 10]. For Nugent 16, compare Table 6 (nodes bounded, GLB 367,401 versus CMB 3,411) to Table 3 (one i860, 571.42 versus 3,025.75 seconds) and Table 4 (16 i860 processors, 41.04 versus 255.71 seconds) [D003 TR pp. 12–13]. Table 6 supplies no processor-specific breakdown. Larger-instance CMB tree estimates use 200 paths, distinct from the 100-run quality sample [D003 TR p. 11].

**Parallel evidence.** The ZRAM example reports work, traffic and speed on a search with an optimal initial solution [D005 pp. 9–12]. D001 Table 1 and D005 Table I share the nug22 node count. Both tables give 12,780 minutes while the prose says about 12 days [D001 p. 9] [D005 p. 12]. The discrepancy remains unresolved. Xpress 2006B's repeated parallel trials and selected tuning cases have different controls [D010 TR pp. 8–10]. A setting bundle for rd-rplusc-21 gives a lead for a new trial [D010 TR pp. 16–17]. Its isolated effects remain unknown.

**Decision.** Six papers support endpoint accounting. Require matched cap, status, solved set, workload, and a loss example in addition to an attractive component metric. No release threshold is claimed.

<a id="method-3"></a>

## Method 3: Separate the information a step needs from when it runs

**Separation, branching and barrier evidence.** A common subspace reuses a restricted view. Paying for the term optima changes the coordinates available to a cut generator [R001 pp. 14, 17–21]. In a tree the parent's lower bound remains available until the child is selected, when a newer incumbent can make an expensive bound unnecessary [D006 pp. 2–5, 7–9]. The barrier report distinguishes which domain a center represents, then considers several users of a single whole-region computation [D012 TR pp. 4–7].

**Other uses.** The cheap bound doubles as input to the branching logic [D003 TR pp. 8, 10]. The QAP application emits children through a callback [D001 p. 5]. ZRAM reuses transferable work state to checkpoint and redistribute it on restart [D001 p. 6] [D005 pp. 7–8]. The independent subspace check is a proposal [D001 pp. 9–10]. The local [frontier test](../../scripts/check_frontier.py) is an original finite example. Its ownership checks require an explicitly disjoint partition.

**Team variant.** The deck's per-task read barrier separates logical progression from worker assignments. Task count is part of its replay claim [R002 pp. 17–21, 26].

**Decision.** Mark each item as proof, heuristic guidance or scheduling state, including its domain and freshness. Hold visibility fixed while changing work, then hold work fixed while changing visibility. This is an inferred comparison. The sources never describe one common software interface.

<a id="taste-marks"></a>

## Marks of good research

- A matched object travels between two representations. The survey changes multiplier columns and the article compares corresponding starting solutions [D008 TR pp. 23–26, 30–31] [D009 pp. 5–9, 21–23].
- A disagreement between cheap counts and time can be shown on an individual model, as on P0291 and LA20 [R001 pp. 21–22] [D006 p. 15].
- The test changes one source of information at a time. Term optima and incumbent-sensitive tests are examples in different domains [R001 pp. 17–18] [D006 pp. 8–10, 12].
- The endpoint and affected population survive reporting. Distinguish long-tree scheduling from eventual proof and rare improvements to first feasibility [R002 pp. 22–23] [D012 TR pp. 5–7].

<a id="taste-warnings"></a>

## Warning signs

- A high count of found cuts or occupied workers substitutes for a result. BM23 and the 24-to-32-task comparison expose the problem [R001 pp. 14–15] [R002 p. 22].
- A mathematical result silently becomes a production guarantee. The missing perturbation and the distinction between exact and tentative center fixings are two different ways this happens [D009 pp. 20–21] [D012 TR pp. 5–6].
- A benchmark conclusion drops its conditioning. A solvability screen and a time or memory limit each change what can be said [D009 pp. 21–23] [D008 TR pp. 30–32].

<a id="heuristic-1"></a>

## Heuristic 1 · Inspect the lifted survivors

The BM23 and FXCH3 depth comparison motivates replaying a dropped row in the target space [R001 pp. 14–15]. The earlier reported MIPO procedure instead includes a parallelism check after lifting and strengthening [D008 TR pp. 18–19]. Dominance and near-parallelism are distinct screens. Logging each before and after transfer is an inference.

<a id="heuristic-2"></a>

## Heuristic 2 · Name the space of the pivot

The depth walk changes a CGLP basis [R001 pp. 9–10, 14]. An adjacent original LP point changes the CGLP objective [D008 TR pp. 26–27]. The implicit pivot moves the tableau while the original separation point stays fixed [D009 pp. 16, 18–20]. Combining all three under a pivot counter loses the unit of comparison.

<a id="heuristic-3"></a>

## Heuristic 3 · Preserve zero ties and the reference

Assign a zero separately in each price, evaluate the composite row including the departing variable, retain the original optimum, and distinguish the theoretical perturbation from the omitted step [D009 pp. 16, 18–21]. The [exact local regression](../../scripts/check_split_row.py) is original teaching material. The model and its numbers have no historical attribution.

<a id="heuristic-4"></a>

## Heuristic 4 · Remove tests in sequence

The QAP code removes forcing first, then reduced-cost tests at branching. The ordering reverses on the pure eager comparison for Nugent 14 [D006 pp. 8–10, 12]. Keep the starting incumbent fixed. The job-shop example uses another bound and start [D006 pp. 13–15].

<a id="heuristic-5"></a>

## Heuristic 5 · Freeze logical tasks before varying workers

The team deck states a dependence on task count in the deterministic path, shows per-task readable data and contrasts it with system worker allocation [R002 pp. 17–21, 26]. Replay at fixed task count before sweeping counts or delays. Compare usage and speed within each table [R002 pp. 22–23].

<a id="heuristic-6"></a>

## Heuristic 6 · Ask which center

An optimal-face point, a whole-region relative interior point and an approximate near-bound value authorize different actions [D012 TR pp. 4–6]. A release test should require a separate certificate before permanent fixing and charge the shared center once [D012 TR pp. 6–7].

<a id="anatomy-enhancements"></a>

## Anatomy · Enhancements of Lift-and-Project Cuts

The solo report begins with the first expensive cut and asks how to exploit the same disjunction [R001 p. 1]. It compares two routes [R001 pp. 9–11], examines a filtering reversal [R001 pp. 14–15], and reports both losing and winning tree runs [R001 pp. 21–22]. Direct extraction of a depth-one row remains a proposal [R001 pp. 23–24]. No independent reception study was found in this targeted pass.

<a id="anatomy-selector"></a>

## Anatomy · Best-first versus lazy depth-first

The apparent ordering puzzle motivates an experiment crossing two selectors with two bound timings [D006 pp. 1–5]. The stripped QAP code removes confounding tests [D006 pp. 8–10, 12]. The job-shop study adds a second setting without repeating that ablation [D006 pp. 13–16]. The material supplies no independent replication.

<a id="anatomy-split"></a>

## Anatomy · The precise correspondence

The earlier manuscript supplies a restricted explicit model and investigates alternate optima [D008 TR pp. 23–27]. The article turns a correspondence into a tableau procedure [D009 pp. 5–9, 16, 18–21], reports adverse timing rows and varies a small objective [D009 pp. 21–25]. Omission of the perturbation is an implementation choice [D009 pp. 20–21]. The [Balas and Serra abstract](https://optimization-online.org/2018/09/6817/) explicitly discusses the 2003 result when addressing regularity. This is follow-up with a shared author.

<a id="anatomy-barrier"></a>

## Anatomy · Four good reasons to use an interior point solver

The report asks how a losing barrier race can still support MIP work [D012 TR pp. 4–5]. It distinguishes reduced-cost evidence, exact fixing logic and tentative heuristic guidance [D012 TR pp. 5–6]. Neutral effects and a few unique successes matter to the decision to share setup cost [D012 TR pp. 5–7]. No independent release comparison was attempted.

<a id="corrections"></a>

## Corrections and exclusions

- The single-round baseline and the pivot routines in the two manuscripts differ [R001 pp. 21–24] [D008 TR pp. 26–27, 30–32]. Neither supplies a current Xpress default.
- The strengthened split formula is limited to eligible binary coordinates in this guidance [D009 pp. 3–5]. Neither abstract-level D007 nor a regularity discussion supplies a general multi-term implementation here.
- The 2,000-iteration screen selects instances in the later article [D009 pp. 21–23]. It is distinct from both 2,000 seconds in the earlier final tree test and the 5,000-iteration inner limit [R001 pp. 18–22].
- The historical ICMS presenter was Berthold [R002 p. 1]. The program and title slide do not establish an individual developer's ownership. Product slides, reported article timings and local arithmetic checks have different evidentiary status.

<a id="anti-patterns"></a>

## Anti-patterns and handoffs

A candidate list, pivot total or thread count alone cannot settle the intended endpoint [R001 pp. 14–15] [D009 pp. 21–23] [R002 pp. 22–23]. An inherited lower bound and a heuristic preference cannot be given the same pruning authority [D006 pp. 2–5] [D012 TR pp. 4–6]. Use the [peer note](05-peer-critique.md) for inferred handoffs to presolve, reoptimization and heuristic specialists. The [lineage](04-mentorship.md) and [chronology](06-trajectory.md) supply the narrow historical and role claims.
