# Methodology · What can be attributed

## Personal evidence

The sole-author report asks what else a solver can obtain after paying for the deepest cut. It implements variants, freezes most of the surrounding solver and explicitly considers why intuitive improvements fail [R001 pp. 1, 12, 21–24]. Its caution about pre-lift dominance is a proposed explanation, not a demonstrated universal cause [R001 pp. 14–15]. The [CMU proposal abstract](https://aco.math.cmu.edu/seminar20012002.html) distinguishes two-term correspondence from procedures for multiple terms. It establishes the stated research agenda, not the outcome of a dissertation defense.

## Co-signed evidence

| Decision | Documented choice | Inference for a new component |
|---|---|---|
| Choose a question | Contrast a theoretical ordering argument with performance under incumbent-sensitive tests [D006 pp. 1–5, 8–10, 12]. | Look for the assumption that predicts the opposite ranking. |
| Measure marginal cost | Use information needed for branching to screen an expensive bound, then disable screening for a separate quality experiment [D003 TR pp. 8, 10]. | Count extra cutoffs only where the old bound left work to do. |
| Generate an idea | Use an existing basis to initialize a large auxiliary optimization, then price only relevant multipliers [D008 TR pp. 23–26]. | Match coordinates, normalization and the initial point before attributing a change to a smaller LP. |
| Execute | Evaluate candidate tableau pivots using the original LP optimum [D009 pp. 16, 18–20]. | Keep the target separately from the moving representation. |
| Judge | Compare proof, first solution and component timings, and disclose dependence on a few special cases [D012 TR pp. 5–7]. | Declare the release objective before deciding whether the component paid. |
| Write | Follow a table of selected benchmarks with a small instance whose objective was intentionally changed [D009 pp. 21–25]. | Publish the intervention that makes the mechanism visible. |
| Work across components | Pass a barrier result to several consumers, with different requirements for presolve and heuristic use [D012 TR pp. 4–7]. | Record which consumers share an input and which require stronger proof. |

## Team and inference boundary

The [ICMS archive](https://github.com/ambros-gleixner/ICMS2016) credits a multi-author contribution. Timo Berthold presented the deck. Task-level delay and worker usage are team evidence [R002 pp. 1, 17–23, 26]. No first-person engineering recollection or individual implementation assignment can be inferred. The three operational methods in the [synthesis](08-deep-reading-synthesis.md) are our reconstruction. Their titles are not quotations or personal maxims.

## Sources

[Reported separator experiments](cards/cuts.md), [joint work and conference deck](cards/c02.md), [CMU seminar entry](https://aco.math.cmu.edu/seminar20012002.html).
