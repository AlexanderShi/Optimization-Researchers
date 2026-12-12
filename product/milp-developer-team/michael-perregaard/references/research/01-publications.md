# Publication evidence · Michael Perregaard

Targeted developer reading, 12 December 2026. The [version map](../sources/publications/scholar.md) distinguishes the two report substitutions, historical conference material and records used only for context. Counts and access status live in the [reading index](07-paper-cards.md). The aim is to reconstruct a few consequential comparisons well enough to build a failing test.

## Five studies worth opening first

1. **Enhancements of Lift-and-Project Cuts, 1997.** An expensive first cut motivates producing several rows from one disjunction. Swap only the separator, compare a common subspace with term-specific information, and close the loop in a tree. On BM23 the jump from 6 to 142 cuts found coincides with a worse final bound. After lifting, a dominance relation seen in projection may cease to hold. The full runs then expose the cost of managing additional rows [R001 pp. 1, 12, 14–15, 17–18, 21–24]. This sole-author evidence is unusually valuable for interpreting the later joint studies. It gives no portable modern work cap.
2. **Best-first versus lazy depth-first, 1999.** Clausen and Perregaard vary ordering and time of bounding separately. On Nugent 14, one processor and eager bounding, the better ordering reverses after removing two incumbent-dependent tests. A separate job-shop example has twice as many nodes and a shorter elapsed time [D006 pp. 3–5, 9–10, 12, 15–16]. The important experiment is the sequence of removals. No general ordering winner follows.
3. **Lift-and-project for mixed 0–1 programming, 2002 journal record.** The earlier manuscript surveys the MIPO loop and gives a way to start and restrict a multiplier LP. Its second route changes the original LP point. One test reports a smaller separator, the other reports tree CPU time including a failure under a resource limit [D008 TR pp. 18–19, 23–27, 30–32]. Keeping the two tables apart prevents an invented speed claim.
4. **The precise correspondence, 2003.** Balas and Perregaard connect basic solutions of a normalized cut generating LP with simplex tableaus and sign partitions. The comparison exposes the cost of a pivot in the two implementations. The stein15 objective was changed, and collecting all intermediate rows was unnecessary there [D009 pp. 5–9, 16, 18–25]. The [later Balas–Serra discussion](https://optimization-online.org/2018/09/6817/) explains why extending this to arbitrary disjunctions needs care.
5. **Four good reasons to use an interior point solver, 2018 proceedings record.** The three-author 2017 report separates a race for LP optimality from downstream use of barrier information. Whole-region and optimal-face centers authorize different deductions. A few unique feasibility successes account for much of one reported gain [D012 TR pp. 4–7]. The next test should expose the cost of each consumer and the shared computation.

## Secondary map

The [bibliographic cards](cards/a01.md) connect the assignment and job-shop papers [D001, D002, D003, D004, D005] to the later selector comparison. The [2002 proposal abstract](https://aco.math.cmu.edu/seminar20012002.html) separates two-term and multi-term research. The conference record [D007] explains why this reading leaves a multi-term implementation open. The Xpress-MP case study [D010] is abstract-level here. The parallelization chapter and article [D011, D013] point to the same program as the paged conference presentation [R002 pp. 17–23, 26]. Only the presentation supplies the historical task-count and delay tables in this pass.

## Sources

[Cut cards](cards/cuts.md), [search, parallelism and barrier cards](cards/c02.md), [DBLP person record](https://dblp.org/pid/53/4274) and [resource tracker](../sources/RESOURCES.md).
