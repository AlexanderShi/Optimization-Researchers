# Edward Rothberg · 02 Stated methodology (what he says research should be)

| Field | Value |
|---|---|
| Researcher | Edward (Ed) Rothberg. Stanford PhD in computer science (thesis report STAN-CS-92-1459, November 1992). Joined the CPLEX Development Team in 1997 and led it as senior director of CPLEX R&D 1998–2005 (INF13). Co-founded Gurobi Optimization in 2008 with Robert Bixby and Zonghao Gu; COO 2008–2015, CEO 2015–2022, Chairman of the Board and Chief Scientist from 2 January 2023 (PR23). Living. DBLP 82/5663 and 15/5276 (pages not reachable this run, see Gaps). |
| Dimension | Research agent 02 of 06: stated methodology. His claims about how solver research and development should be done, chosen, measured and judged, sorted into the seven layers of `references/research-extraction-framework.md` §一. Whether he practised them is agent 03's job; where his own texts narrate what he did, the item is tagged *self-report*. |
| Research date | 2026-12-04 |
| Sources consulted | 40 listed under Sources: 37 consulted (33 primary: 20 by him alone, of them 12 written and 8 spoken; 13 co-authored, mostly at abstract level; plus 4 secondary or context sources) and 3 identified but not read. WebSearch: 4 of 5 calls used. Everything else came from the arXiv API, OpenAlex, Crossref, Unpaywall, the OSTI API, curl, yt-dlp (run through uvx) and pdftotext. |
| Local corpus | `references/sources/{papers,talks,essays,software}` held only `.gitkeep` placeholders at the start: no user-supplied material. `private/` was not opened. |
| Saved this run | Caption transcripts or excerpts with provenance headers under `../sources/talks/`: `simons-2013-parallelism.methodology-passages.excerpt.transcript.txt`, `gurobi-2020-parallelism-webinar.methodology-passages.excerpt.transcript.txt`, `opex-2019-fireside-chat.methodology-passages.excerpt.transcript.txt`, `dsc-2019-podcast.methodology-passages.excerpt.transcript.txt`, `gurobi-2019-why-mip-clip.transcript.txt` (complete, 135 s), `gurobi-2020-ask-the-experts-panel.excerpt.transcript.txt`, `forrester-2021-financial-services.methodology-passages.excerpt.transcript.txt`, `giant-lps-2025-webinar.methodology-passages.excerpt.transcript.txt`. Each holds only the passages this note uses, with context; names of private individuals and audience members are withheld. |
| Concurrency note | Other research agents wrote to `../sources/talks/` during this run (agent 06: `*.excerpt.transcript.txt` files without "methodology-passages" in the name). Those files are theirs; where they cover the same talk, my headers say so. Full transcripts that another agent saved earlier in the run were removed later in the run; this note cites only the files above. |

## Reading guide

**Tags.**

| Tag | Meaning |
|---|---|
| [stated] | Rothberg's own words, in a text or talk of his alone (the five 2025–2026 arXiv papers, his talks, his INFORMS profile, his quotes in press releases). |
| [stated, co-authored] | A co-authored text: the authors' joint position, not attributable to him alone. |
| [stated, team] | His "we" about Gurobi (or CPLEX) team practice. |
| [stated, self-report] | His own account of something he did or measured. Agent 03 should check it against papers, data and code. |
| [observed] | Someone else's statement about him (Bixby, the 2020 Gurobi panel). |
| [context] | Statements by his company or third parties that are not his words. |
| [inferred] | My reading. |

P = primary (his own text or talk, co-authored ones included). S = secondary (other people's accounts, company texts).

**Voice and transcript warnings.**

- The five sole-authored arXiv papers (October 2025 to July 2026) are his alone, written as Chief Scientist, and carry the most weight for his current views. They are short notes (13–21 pages) with Gurobi 13.0 experiments.
- SIM13 has a human-made subtitle track and a 41-slide deck; numbers are cited from the slides where the two differ (e.g. 809 models on slide 17, "about 810" spoken).
- OPX19, DSC19, CLIP19, PAR20, ATE20, FOR21 and GLP25 exist only as YouTube automatic captions. Quotes from them are reproduced as captioned (lower case, garbles kept) and marked *(auto-caption)*; my reading of a garble is given in square brackets. Rely on the meaning where it repeats a written source.
- ATE20 is a five-person panel with no speaker labels. Only two passages are attributed to Rothberg: one because the next speaker answers "ed you say …", one because it repeats his 2013 slide 9 example and the next speaker addresses "Bob". Everything else from that panel is either Bixby or Achterberg identified by self-reference, or unattributed.
- BLOG-3R carries the byline "Gurobi Team" but is written in the first person and introduced as "Gurobi CEO Ed Rothberg discusses …"; treat it as an attributed company text. BENCH24 has no named author and is [context] only.
- Items marked *abstract only* rest on the published abstract (via OpenAlex, Crossref or OSTI); the full text was not read.

**Page conventions.** arXiv papers: PDF page numbers (they equal the printed numbers). GAP00: PDF pages of the March 2000 preprint (the preprint's own printed numbers fall two behind the PDF from about PDF p. 25 on). IJCAI89: printed pp. 199–205 = PDF pp. 1–7. OPT101: printed = PDF. Slides: slide numbers. Talks: caption start times [M:SS] in the saved transcripts.

**Source keys** (full entries under Sources). Him alone, written: CC25, BPC25, HYB26, EAR26, MIPH26, POL07, PAN96, THESIS92, INF13, PR23, PR20, BLOG-3R. Him alone, spoken: SIM13, OPX19, DSC19, CLIP19, PAR20, ATE20, FOR21, GLP25. Co-authored: IJCAI89, TOMS91, SISC94, SPAA94, TSP94, HK96, SIMAX98, SISC98, OOC99, GAP00, PROG04, PRE20, TPWRS20. Not read: RINS05, BR07, ORL96. Observed and context: OPT101, BENCH24, MITT, ATE-page.

---

## 0. Claims repeated three or more times (the real beliefs)

| # | Claim (faithful paraphrase) | Count | Where and when | Voice |
|---|---|---|---|---|
| R1 | Parallelism that looks obvious (independent tree nodes, many tasks, Cholesky) proves elusive; real speedups are modest because the sequential parts (crossover, the root node, presolve) take over as cores are added. | 9 | IJCAI89 p. 205 (1989); THESIS92 abstract (1992); SIM13 event abstract, slides 11 and 41, talk [13:30] (2013); OPX19 [48:10–49:43] (2019); PAR20 [21:19–24:26], [53:16] (2020); GLP25 [52:42] (2025); CC25 p. 2 (2025); EAR26 p. 15 (2026) | alone and co-authored, over 37 years |
| R2 | Compare against the strongest alternative, efficiently implemented, on equally current hardware; otherwise the comparison measures the weak baseline. | 7 | IJCAI89 pp. 200, 205 (1989); PAN96 abstract (1996); GLP25 [12:35–14:02] (2025); CC25 p. 7 (2025); MIPH26 p. 6 (2026); HYB26 pp. 9, 12 (2026) | alone and co-authored |
| R3 | Accuracy belongs to the result: speed comparisons are not "apples-to-apples" when tolerances differ; a basic solution is the gold standard; how much accuracy is enough is for the consumer of the solution to decide. | ≥8 | SIM13 [31:00] (2013); PAR20 [13:05] (2020); GLP25 [29:29–37:35], [49:45] (2025); CC25 pp. 1, 3, 9–10 (2025); BPC25 p. 3 (2025); HYB26 pp. 3, 8–9 (2026); EAR26 pp. 5, 18 (2026); MIPH26 p. 3 (2026) | alone |
| R4 | MIP progress comes from many small cooperating ideas, implemented as defaults that help where they apply and hurt little otherwise, with much work spent on turning off automatically what is not helping; a monolithic method would miss what the ensemble finds. | 3 sources, 7 places | GAP00 pp. 3, 12–13, 28 (2000); OPX19 [27:06] (2019); MIPH26 pp. 1, 10, 15 (2026) | co-authored and alone |
| R5 | Do the work at the root: discover a fact once there rather than at every node; branching alone is weak; the root heuristics find most of the good solutions. | 5 | GAP00 p. 15 (2000); SIM13 slides 32, 36 and [41:26], [45:48] (2013); OPX19 [48:10–49:43] (2019); PAR20 [31:46–32:16] (2020); MIPH26 pp. 4, 7 (2026) | co-authored and alone |
| R6 | MIP runs are noisy: a changed random seed can change runtime by more than 20×; measure with that in mind and exploit the variability through concurrency. | 4 | SIM13 slides 29, 37 and [36:55], [48:39] (2013); PAR20 [1:30–3:13], [33:26], [39:54] (2020); BPC25 p. 9 (2025); MIPH26 pp. 10, 14 (2026) | alone |
| R7 | The value of a MIP solver is robust generality: a stated model keeps solving when the business problem changes; prefer domain-independent methods over special-purpose ones. | 4 (+2 unattributed) | POL07 abstract (2007); CLIP19 (2019); OPX19 [28:46–30:50] (2019); FOR21 [33:37–35:57] (2021); ATE20 [13:52], [50:15] (2020, speaker not identified) | alone |
| R8 | Summarise with geometric means of ratios over broad test sets, split by difficulty; the conclusion moves with the threshold, so show the brackets. | 7 | GAP00 p. 3 (2000); SIM13 slides 17, 19, 35 (2013); PAR20 [18:57–21:19], [26:03–27:37] (2020); CC25 p. 6; BPC25 p. 7 (2025); HYB26 p. 6; MIPH26 pp. 6–7 (2026) | co-authored and alone |
| R9 | Test-set selection drives the conclusion: say how the set was chosen and which way it is biased (support models are pathological; a vendor library holds only what it can solve). | 6 | SIM13 [53:39] (2013); GLP25 [11:40], [42:14] (2025); CC25 pp. 6–8 (2025); BPC25 pp. 7–8 (2025); EAR26 p. 9 (2026); MIPH26 pp. 6, 14 (2026) | alone |
| R10 | A received verdict belongs to the context in which it was formed; re-test it when the hardware or the algorithms change. | 7 | HK96 abstract (1996); SIMAX98 abstract (1998); GAP00 p. 12 (2000); OPX19 [25:53] (2019); GLP25 [27:53–29:29] (2025); CC25 p. 4 (2025); HYB26 pp. 1, 4 (2026) | co-authored and alone |
| R11 | Explain performance by the machine: data movement and memory bandwidth, not peak flops or core counts. | 5 | TOMS91 abstract (1991); PAN96 abstract (1996); SIM13 [24:58–26:49] (2013); GLP25 [16:33–23:00] (2025); CC25 p. 9 (2025) | co-authored and alone |
| R12 | Report what failed, what was abandoned, and the conditions under which a method pays. | 6 | IJCAI89 p. 205 (1989); THESIS92 abstract (1992); CC25 pp. 6–7 (2025); BPC25 pp. 2, 10–12 (2025); HYB26 pp. 5, 9, 12–13 (2026); MIPH26 pp. 15, 19 (2026) | co-authored and alone |
| R13 | Demand for solver performance is insatiable: faster solvers invite bigger models, which expose new bottlenecks; old expectations go stale. | 5 | INF13 (c. 2013); SIM13 slide 35 (2013); OPX19 [23:51–27:06] (2019); DSC19 [4:41] (2019); EAR26 p. 2 (2026) | alone |

---

## 1. Taste: what is worth doing, and what is a good result

**1.1 Practice is the yardstick.**

- [stated] P. The 2013 Simons abstract frames the whole talk as a gap between appearance and practice: "Despite all this, large-scale parallel computing plays only a modest role in practical optimization." (SIM13 event page, 2013). In the talk: "the reality is that parallel computing has actually had a pretty limited impact on the practice of optimization" (SIM13 [13:30], subtitles).
- [stated] P. A literature can be right and still not count: on interior-point warm starts, "To our knowledge, though, no widely used interior-point LP solver implements warm-starting, so the techniques developed so far have not had a big impact on the practice of solving LPs." (HYB26 p. 4, 2026).
- [stated] P. A method is worth evaluating only where it could change what a user would run: "In our view, this significantly limits the value of evaluating our approach using this set. If all we have done is close a portion of the sizable performance gap to the default approach, then we are not really evaluating the practical impact of the approach." (CC25 p. 7, 2025).
- [stated] P. Problems that matter are the ones customers bring. On QUBO and quantum annealers he quotes the vendors' question back: "what fraction of your customers models are quadratic unconstrained binary optimization", and answers zero (OPX19 [45:40], auto-caption, 2019). On stochastic programming: given a time budget, users choose between more detail and a stochastic component, and "so far almost everyone is choosing to add more detail" (OPX19 [59:01], auto-caption).
- [stated] P. On tighter ML–optimization integration in academic research: "I don't think I've seen any of it sort of make its way to into practice" (OPX19 [43:11], auto-caption, 2019).
- [stated, co-authored] P. The 2000 CPLEX paper sets theory against practice: much integer-programming theory had received computational testing, "but, until recently, relatively little of that work has made it into the commercial codes used by practitioners" (GAP00 p. 2; the title's phrase is "Closing the Gap").

**1.2 Robust generality is the product's value.**

- [stated] P. "one unique property of mixtures your programming [mixed-integer programming] is its combination of expressiveness and robustness", and on changing a model: "this is actually quite different from most technologies where if you make a change to the problem you're solving you very often need to totally rethink your approach to solving that problem" (CLIP19, auto-caption, 2019).
- [stated] P. The "sweet spot": a MIP customer can build a model, embed it, and "the customer builds a model embeds it in an application and then forgets about it"; nonlinear programming lacks that property, so Gurobi widens the spot one class at a time (MIQP, MIQCP, then bilinear), adding a class when "the likelihood is very high that we can solve it" (OPX19 [28:46–30:50], auto-caption).
- [stated] P. Declarative versus procedural: "If the problem changes, that procedure may no longer be effective." A heuristic is opaque: "it's not uncommon for a heuristic to only be understood by the person who wrote that heuristic". A model gains from solver releases: "Another advantage of a declarative approach is you get passive improvement." (FOR21 [33:37–35:57], auto-caption, 2021).
- [stated] P. His own heuristic research had the same aim: "In contrast to most evolutionary algorithms, our polishing heuristic is domain-independent, requiring no structural information about the underlying combinatorial problem, above and beyond the information contained in the original MIP formulation." (POL07 abstract, 2007).
- [stated] P. In 2026 he repeats the ensemble view as a lesson of the field: "One lesson from the evolution of MIP solvers over the past few decades is that finding high-quality solutions requires more than just one good heuristic." The techniques work together, "creating a robust whole from a set of much less robust parts" (MIPH26 p. 1, citing BR07).

**1.3 Accuracy is part of a good result.**

- [stated] P. "A basic solution is the gold standard in LP" (CC25 p. 3), for reoptimization, sparsity and conciseness; crossover is so valued that "we have found it quite rare for users to turn it off" (CC25 p. 3). In 2013 he gave the user-side reason: "the interior solutions are just not actionable" (SIM13 [31:00], subtitles).
- [stated] P. Comparisons with PDHG are "typically not apples-to-apples" because PDHG stops with errors several orders of magnitude larger (CC25 p. 1). Worked examples: on pilot87 a 15-order-of-magnitude difference in maximum violation (CC25 p. 3); a pairwise-exclusion constraint x1 + x2 ≤ 1 that a PDHG solution may "completely ignore" while meeting its tolerance (MIPH26 p. 3; the sentence around the quoted words is my paraphrase).
- [stated] P. The decision is the user's: "The answer will ultimately come from the consumers of these solutions." (EAR26 p. 18); "as a solver vendor my answer is it's not up to me so really it's up to the user" (GLP25 [37:20], auto-caption). He adds that users do not control it fully, because presolve and scaling move the error: "the need for the solver to produce an accurate solution is not driven entirely by the user, but also by the fact that accuracy can degrade substantially when a solution is translated back to the user model." (HYB26 p. 3).
- [stated] P. And the counterweight: "We want to reiterate that different applications have different accuracy requirements, and that more accuracy is not necessarily better." (HYB26 p. 9).

**1.4 What he dismisses.**

- [stated] P. Quantum computing for optimization: "currently it's still a science project" (PAR20 [52:12], auto-caption, 2020); of the optimization problems the trade press says quantum machines will one day solve, "in a lot of cases these are problems we can solve right now" (OPX19 [47:45], auto-caption).
- [stated] P. The GPU story for PDHG: "We suspect that the common narrative that PDHG is particularly effective on massively parallel architectures is not strictly accurate. The bottleneck for PDHG is memory bandwidth" (CC25 p. 9).
- [stated] P. Open-source MIP solvers: useful for first contact, but they "potentially leave the wrong impression about what the technology is capable of doing" (OPX19 [37:15], auto-caption).
- [stated] P. Machine learning versus optimization in business: "the impact of optimization absolutely dwarfs the impact from machine learning", a claim he says draws pushback (OPX19 [56:45], auto-caption).

---

## 2. Problem choice: where problems come from, timing, when to stop

**2.1 Problems come from growing models and shifting bottlenecks.**

- [stated] P. "One constant in linear programming is that improved solver capabilities lead to larger models (which lead to new improvements, which lead to...)." (EAR26 p. 2).
- [stated, team] P. On where release ideas come from: "performance is just insatiable" (OPX19 [26:17], auto-caption); users build bigger models, runtimes grow, and that "exposes new opportunities" ([26:51]); "there's a sizable part of the process which is basically just being exposed to new bottlenecks and tackling them" (OPX19 [27:37], auto-caption, 2019).
- [stated] P. In 2013 a single LP was "mostly a solved problem" ("So, in terms of computational demands LP is actually mostly a solved problem.", SIM13 [4:27]), but "LP is often used as a subroutine", which is where it becomes the bottleneck; his example is an airline schedule-generation MIP whose root LP took 18 hours and whose first feasible solution (3.7% gap) took 92 days (SIM13 [4:51–6:20]; slide 7). See Contradiction C1 for the 2025–2026 view.

**2.2 Why now: a new method or machine reopens old questions.**

- [stated] P. His 2025–2026 programme starts from an outside trigger: interest "has actually been sparked recently by a paper from some folks at Google" on PDHG (GLP25 [0:03], auto-caption). He welcomes the newcomer: "it's great that there's a new horse horse in the race" (GLP25 [51:28], auto-caption).
- [stated] P. A new method's weaknesses can rehabilitate an old one: the problems people cite for PDHG (low accuracy, non-convergence) are the ones once cited against iterative solvers inside barrier, so "there may be scope to go back and reexamine iterative solvers within barrier" (GLP25 [27:53–29:29], auto-caption).

**2.3 Estimate the scope before building.**

- [stated, self-report] P. Before measuring PDHG he bounded where it could win: the cost ratio of a Cholesky factorization (flops) to a sparse matrix-vector product (nonzeros), with roughly 100 interior-point iterations against roughly 10,000 PDHG iterations, plotted for 2,576 test models; conclusion: "so among the models in our test set most of them probably aren't going to see a benefit from an approach like phg [PDHG] but some definitely are" (GLP25 [6:23–11:23], auto-caption, 2025).
- [stated, self-report] P. Before designing the PDHG-based MIP heuristic he measured where the good incumbents come from (most by the end of the root), then: "Because of the results of this test, we set a goal of using PDHG solutions to perform the MIP solution process through the end of the root cut loop." (MIPH26 p. 7). Profiling had shown LP reoptimization to be the dominant root cost, which is what made a faster LP engine worth trying (MIPH26 p. 10).

**2.4 Pick instances that test the question.**

- [stated] P. "taking a model where it's you know we already know that it's easy to solve doesn't really tell us what we're probably looking to to to figure out", so he chose models on which existing methods struggle and which PDHG papers had already called difficult (GLP25 [42:14], auto-caption).

**2.5 Keep a paper to one question; leave integration for later.**

- [stated] P. "However, that is an engineering question that we have chosen not to tackle here." (CC25 pp. 7–8, on adding PDHG to the concurrent LP default). Similar scoping in MIPH26 p. 13 (sub-MIP relaxations: "We have not explored that question here.") and BPC25 p. 11.

**2.6 Product features: algorithmic value or robustness, not pure problem classes.**

- [stated, team] P. Multi-objective came late because "from an algorithmic point of view we didn't see a lot of opportunity to do things that are a lot smarter than what you would do if you just went to coated up yourself [went and coded it up yourself]"; that is why it took a long time to add, and once it was in, they soon found that putting it in the interface made many more people aware it was possible (OPX19 [16:07], auto-caption).
- [stated] P. In the 2021 webinar specialized procedures are what break when problems change (FOR21, §1.2). An unidentified panelist in 2020 gives the same reason for avoiding pure SAT, TSP or VRP techniques: "it's rare for a problem to stay pure", so "we for the most part we avoid diving too deep in any one particular pure type of problem" (ATE20 [50:15–52:28], auto-caption; speaker not identified, so not counted for Rothberg).

**2.7 When to stop.**

- [stated, co-authored] P. 1989: after attempts to get more parallelism from the ATMS by finer grains, "Consequently, a major new insight is needed if we are to obtain significant speedup from parallel processing." (IJCAI89 p. 205).
- [stated] P. 1992: his thesis found its own panel methods "inappropriate for large-scale parallel machines because they do not expose enough concurrency" (THESIS92 abstract).
- [stated, self-report] P. 2025: presolving the corner-push model was dropped because presolve's absolute tolerances declared most such models infeasible and "our enthusiasm for this substantial task was dampened by what we observed" on the rest (BPC25 p. 11).
- [stated, self-report] P. 2026: starting PDHG from an abbreviated interior-point solve: "Hoping for a practical benefit was perhaps wishful thinking, and indeed our experiments did not find a consistent advantage." (HYB26 p. 12).

---

## 3. Idea generation

- **From runtime breakdowns (Amdahl's law).** [stated] P. 2013: "just a simple Amdahl's law computation says that if you're spending 20% of your total runtime at the root node, then your maximum speed up is going to be a factor of five" (SIM13 [39:28], subtitles). 2020: "conventional wisdom is that the factorization is the dominant cost of solving a lp problem using barrier", but on 16 cores crossover dominates (PAR20 [22:22–24:26], auto-caption). The same breakdown (GLP25 [4:48–8:03]) set up his 2025–2026 papers on crossover (CC25, BPC25), and he expects crossover "without some new ideas" to dominate PDHG's cost (EAR26 p. 15).
- **Concurrency as a general tool.** [stated] P. "When you've got multiple algorithms to solve the same problem, just start a horse race." (SIM13 [33:57], subtitles). In 2020 he names three sources of parallelism, of which two are not divided work: "in the code we actually exploit three different sources", namely a fixed pile of work divided, a diversity of algorithms, and performance variability (PAR20 [0:58–3:13], auto-caption). In 2025 he applied it to inconsistent gains: "While the gains from performing a corner push phase in PDHG are inconsistent, there are engineering approaches available that would make them more easily exploitable.", for example a concurrent thread "which would catch cases where the corner push provides a benefit without having to pay a penalty when it doesn't" (BPC25 p. 11).
- **Thinking aloud in a talk, then a paper.** [stated] P. In March 2025, after showing that some models need a looser and others a tighter PDHG start for crossover: "maybe it makes sense to just fire off a thread to do crossover" and keep iterating (GLP25 [49:17], auto-caption). Seven months later this was "Concurrent Crossover for PDHG" (CC25, 28 October 2025). See E9.
- **Move a technique across method boundaries.** [stated] P. Each 2025–2026 paper ports an idea into a new setting: an interior-point "corner" procedure into PDHG (BPC25 pp. 4–5), interior-point warm starts into the PDHG-then-IPM setting the older literature did not consider ("we suspect that the problem we are trying to solve is simpler than the one considered before", HYB26 p. 4), and PDHG into a whole MIP solver: "Put simply, it poses the question, "What would happen if you replaced the LP solver in a state-of-the-art MIP solver with PDHG?"" (MIPH26 p. 2).
- **The solver as its own subroutine.** [stated] P. Polishing builds "coarse-grained approaches to mutating and combining MIP solutions, both built within a large-neighborhood search framework" (POL07 abstract). In 2026: most of Gurobi 13.0's 52 heuristics are sub-MIP heuristics, "the most effective by far is RINS", and "Note that RINS never works alone." (MIPH26 p. 9).
- **Surprises as leads.** [stated] P. "To our surprise, PDHG performed much better on this set than it did on less focused testsets." He reads it as a hint about where PDHG fits (models with large optimal faces) (BPC25 p. 8). On ordering costs growing faster than factorization: "This is surprising, but it is not outside the bounds of what is known about ordering algorithms." (EAR26 p. 14).
- **New tools for experiments.** [stated, self-report] P. Instance families of graded size were written by an LLM ("ChatGPT 5.4 Thinking") from short problem descriptions, with a few iterations for infeasible or slow generators (EAR26 pp. 2, 7).
- **Where machine learning can help.** [stated] P, ATE20 [33:12–34:34] (identified by the reply "ed you say that branching has been studied for years and years"): "the more heavily studied a particular decision is", "the more the less scope there is for a machine learning model"; branching has been studied for 50 years, less-studied solver decisions are better targets (auto-caption, paraphrase of the rest).

---

## 4. Experiments and execution

**4.1 Test sets, stated with their rules.** [stated, self-report] P.

| Year | Set and rule | Source |
|---|---|---|
| 2013 | 1,242 LP models, "Public benchmarks and customer models"; drop those solved by both methods in under 0.01 s and those neither solves in 2 hours, leaving 809; geometric mean of runtime ratios. The 0.01 s cut-off was arbitrary ("we just arbitrarily said that any model where both Barrier and Simplex can solve it in less than .01 seconds" is not worth measuring) | SIM13 slide 17, [22:03] |
| 2013 | MIP version-to-version speedups on "Internal test set (~6000 models)", solvable by at least one version, at least one version > 100 s; geometric means; 20.9× from Gurobi 1.0 to 5.6, "Approximately 2x per year" | SIM13 slide 35 |
| 2020 | About 1,300 LP and about 4,000 MIP models; speedups reported for models taking at least 1, 10, 100 and 1,000 s | PAR20 [18:10–21:19], [26:03–27:37] |
| 2025 | Mittelmann LP set (43 models) plus 90 "PDHG friendly" models, "mostly drawn from proprietary customer models"; one-hour limit; shifted geometric means with a 1 s shift; a win or loss is a ≥10% difference | CC25 p. 6 |
| 2025 | 63 models chosen by an estimate computable during the run, not by reading logs afterwards ("While we could identify such models a posteriori, by examining log files, our interest is in practical methods that can decide whether to apply a corner push on the fly") | BPC25 p. 7 |
| 2026 | Mittelmann LP set plus 2,298 public and customer LP models; 10,000 s limit; time measured from passing the user model to returning the optimal solution | HYB26 p. 6 |
| 2026 | Six application families, 100 LLM-generated instances each, sizes interpolated between about 100 s and 10,000 s; report a fit only if at least 20 of the 100 solve | EAR26 pp. 7, 12 |
| 2026 | MIPLIB 2017 (1,065 models), narrowed to 87 (root finds a solution, 100–10,000 s at the root) and 68; results bracketed by nodes explored (≥10, ≥1,000, ≥100,000) | MIPH26 pp. 6–7 |

**4.2 Baselines.** [stated] P. Against the concurrent default, "This choice ensures that the automatic scheme does not miss a simple opportunity to improve performance." (MIPH26 p. 6); in CC25 the default (concurrent simplex and barrier) was 5.1× faster than baseline PDHG on the CPU, which is why he built the PDHG-friendly set (CC25 pp. 7–8). In 1989: "Since we will be computing the speedups of the parallel implementation based on the execution time of the sequential implementation, we must make sure that sequential version is as efficient as possible." (IJCAI89 p. 200, co-authored). In 1996, issue (1) of three: "parallel factorization methods must be based on more efficient sequential methods" (PAN96 abstract).

**4.3 Hardware parity.** [stated] P. "I have a bit of a bone to pick with a few of the recent so a recent paper and a recent blog post talking about pdhg": GPUs of the latest generation were set against CPUs three or four years old; "we should be doing it using the the best possible computers for the for the alternative techniques given that we're using the best computer for the for the GPU approach" (GLP25 [12:35–14:02], auto-caption). His own runs: "these are all our own implementations run on machines that where we actually we actually did the runs so these are all measured results with actual code" (GLP25 [41:45], auto-caption). In the papers he compares CPU and GPU inside one Grace Hopper box and states peak bandwidths (CC25 pp. 5–6).

**4.4 Metrics.** [stated] P.

- Shifted geometric means (shift 1 s, citing Achterberg's thesis) and ±10% win/loss counts (CC25 p. 6; BPC25 p. 7).
- A single maximum-violation metric over primal, dual and gap, computed on the original model after undoing presolve and scaling, chosen to match what users look at: "This matches with our own experience, where users typically consider how much the solution violates any one constraint. When it comes to the objective gap, our experience is that users typically consider the number of digits that agree." He checked that the conclusion does not hinge on the metric: "We should add that we have performed these same comparisons using other metrics, and while the violations change in absolute terms, the relative results between methods are qualitatively similar." (HYB26 pp. 6–7).
- Time-to-quality: incumbent objective against time for single models (MIPH26 Figs. 4–6), and gap after each solver phase with a 10⁻⁴ floor (MIPH26 p. 6).
- Throughput on shared servers: "the most important metric is if you've got a server you've got a bunch of jobs how many jobs can you pump through that server per hour" (PAR20 [46:58], auto-caption).
- Regression fits with 95% confidence intervals, R² in log space and plots (EAR26 p. 10); one size variable only, because "Including dependent variables in regression is known to cause spurious results" (EAR26 p. 10).

**4.5 Determinism.** [stated, team] P. "we've actually had quite a bit of experience with non-deterministic algorithms and we've just concluded that they just cause more trouble than they're worth"; "anything that's highly non-deterministic we just don't include it in the product" (PAR20 [3:26], [4:52], auto-caption). Wall-clock order and hardware counters are not reproducible, so every algorithm reports an estimate of its own work and "the third is just to instrument the code which is what we do" (PAR20 [4:52–6:42]). He then reports the price: "what's the cost of determinism", 13% on 4 cores and 20% on 16 for concurrent LP (PAR20 [18:57–19:43]).

**4.6 Ablation and instrumentation.** [stated, self-report] P. A modified Gurobi 13 with added instrumentation and switches "to allow certain features to be shut off, to support ablation testing" (MIPH26 p. 5); features removed one at a time (multiple root threads, degenerate moves, Gomory cuts), with the selection effect noted (MIPH26 p. 14, see §5).

**4.7 Realism of generated instances.** [stated, self-report] P. The LLM prompt demanded realistic parameters: "don't suggest an airline fleet assignment model with more than 2000 aircraft; that's more than any real airline has" (EAR26 p. 8, Figure 1). He judged the abstract models realistic by reading the generated code, and the data less so: "ultimately they are still synthetic models" (EAR26 p. 9).

**4.8 Resource honesty.** [stated] P. "This is a unique resource for us, which limits our ability to do extensive GPU testing on a broad range of large models." Breadth came from a cluster of 8-core CPU machines on which PDHG runs poorly, depth from one GPU box (HYB26 p. 6; EAR26 p. 11).

**4.9 Tuning is part of the service.** [stated, team] P. Customer parameter tuning in Gurobi's support team: "pretty much all of that is done using our distributed tuning tool" (PAR20 [45:37], auto-caption).

---

## 5. Judging results

- **Frontier, not average, for a heuristic.** [stated] P. "we believe that average performance across a test set is not the best way to evaluate the effectiveness of a new heuristic; a heuristic should instead be evaluated based on its ability to expand the efficient frontier when considering solution quality versus runtime." (MIPH26 p. 2). The 1994 TSP study he co-authored already sorted heuristics by "undominated possibilities (algorithms for which no faster competitor produces better tours)" (TSP94 abstract, co-authored).
- **Count anecdotes both ways.** [stated] P. "Our experience is that, despite significant anecdotal wins, PDHG does not show significant advantages versus existing alternatives when considered over a broad test set, even with very loose convergence tolerances." Then: "If PDHG wins are currently anecdotal, then perhaps we should look for anecdotal wins for our proposed approach as well." He reports 6 wins against 16 losses for his method (HYB26 p. 12).
- **Statistical humility.** [stated] P. "When it comes to setting a threshold for R2 in order to declare the model to be "good", there are no universal answers; it depends on what you plan to do with the results." "Boiling data points down to a single number can have limitations, of course, so we will also sometimes include plots of the data points to understand cases where the predictive power is poor." Exponents "should not be taken too seriously when R2 is below 0.7", and "In most cases, poor quality models are due to noise in the data rather than limitations of the function we are trying to fit." (EAR26 p. 10).
- **Constants matter.** [stated] P. "While understanding asymptotic behavior is important, lower-order terms definitely matter as well." "We include three results because performance varied enough from instance to instance that a single data point could give the wrong impression." (EAR26 pp. 15–16).
- **Benefit and cost together.** [stated] P. "Of course, we need to consider both the benefit and the cost." The corner push cut crossover time by 88% on average yet made total time worse on about 80% of models, "so this approach can not be applied blindly" (BPC25 pp. 9–10).
- **Look for other explanations.** [stated] P. "We should point out that there may be other ways to beat baseline Gurobi on the models where our PDHG-based heuristic approach wins." (MIPH26 p. 19); a drop in solved models may be selection, since "a model was only included in the 87-model test set if baseline Gurobi found an incumbent, so this decrease may be partially due to variability between runs" (MIPH26 p. 14); losses traced to thread contention (CC25 pp. 6–7); an outlier to a perturbation (BPC25 p. 9).
- **Say when a generalization is empirical.** [stated] P. On sparse simplex bases: "So it is an empirical statement. But it's nearly universal." On how runtimes grow with size: "Unfortunately it's so problem dependent." (SIM13 [33:31], [54:30], subtitles).
- **Expectations expire.** [stated] P. After quoting a factor of about a million in software speed since CPLEX 1.0: "you have to take them and throw them away because they're out of date" (OPX19 [25:53], auto-caption).
- **Disclose bias.** [stated, co-authored] P. "All of the numbers presented here can be viewed as biased against the barrier algorithm" (GAP00 p. 12, X86 floating point and no parallelism). [stated] P. "This selection criterion introduces a pro-PDHG bias" (BPC25 p. 8); "The intent of studying this (very biased) set is avoid situations where you can reliably beat PDHG by simply not using PDHG." (CC25 p. 8). In 2013 he answered a question on threshold choice: "we tried to be careful not to bias it towards one or the other" (SIM13 [53:39], subtitles).
- **Check the answers.** [stated, team] P. "Gurobi by default is quite fastidious about checking the quality of heuristic solutions." (MIPH26 p. 13).
- **Experiments overturn figures.** [stated, co-authored] P. The 1996 study concluded the TSP constant is .7124 ± .0002, "invalidating the commonly cited estimates of .749 and .765 and undermining many claims of good heuristic performance based on those estimates" (HK96 abstract). On orderings: "Contrary to popular belief, we find that minimum local fill produces significantly better orderings than minimum degree, albeit at a greatly increased runtime." (SIMAX98 abstract).

---

## 6. Writing and talks

- [stated] P. The recent papers pose one question in the abstract ("This paper looks at whether …", CC25, BPC25, HYB26) and answer it at the end in plain words: "This paper set out to answer two simple questions about using PDHG plus crossover to find basic optimal solutions to LP problems." "The answer was a resounding yes." and "The answer there was a more cautious maybe." (BPC25 pp. 11–12); "This paper posed a simple question: what would happen if you replaced the method used to solve LP relaxations within a state-of-the-art MIP solver with PDHG?" (MIPH26 p. 19).
- [stated] P. Open limits are named in the conclusion rather than hidden: "One question that has proven a bit tough to answer is how to evaluate the breadth of applicability of our approach." followed by the three conditions a model must meet to benefit (HYB26 p. 13).
- [stated] P. In talks he declines to go past what he knows: asked to design an ideal CPU/GPU for LP and MIP, "it's still premature for me to render an opinion", calling the GPU work "my only foray into the world of you know trying to push things Beyond modest parallelism" (GLP25 [59:09–59:34], auto-caption).
- [inferred] From the 2013 deck: the talk is built as expectation against measurement ("Throw Hardware at the Problem?" slide 11; "Despite "obvious" sources of parallelism, parallel computing continues to play only a modest role", slide 41). Business talks lean on analogies (gold mining for untapped applications, his daughter's height curve for ML hype; OPX19 [9:18–10:55], [54:35]). How the papers are actually organized is agent 03's and agent 01's to measure.

---

## 7. Research organisation

- [stated] P. Founding principle (c. 2013): "It is often said that the more focused a company is on doing one thing really well, the better it will be at doing it." The founders believed that "even though optimization technology had made remarkable progress in performance and robustness over the past decade, there was still plenty of room for additional improvements, and that such improvements would enable new applications of the technology" (INF13).
- [stated, self-report] P. On the 2008 restart: "Being faced with a blank slate in 2008 was both a blessing and a curse for the Gurobi founders." "One thing that came from many years of experience in building solvers was an understanding of what worked well and what did not, and more importantly how a brand new design could lead to a better solver." "Perhaps most importantly, it was built to exploit the characteristics of modern multi-core architectures." (INF13).
- [stated] P. Support and teaching as part of the research loop: "Optimization isn't rocket science – it's often a lot more complicated." Free academic licences because "If you study the history of a successful commercial optimization project, you'll often find that its origins can be traced to an academic project or a course taken by one of the project leaders." (INF13).
- [stated] P. On hiring (August 2020, three former CPLEX R&D developers): "There aren't that many experienced, talented computational mathematical optimization specialists in the world." (PR20).
- [stated] P. On stepping down as CEO (January 2023): "I felt the time is right to evolve my role and make this change." The release says he "will continue to shape the company's strategic product direction, as Gurobi's Chief Scientist" (PR23).
- [stated, self-report] P. The Python decision was made under constraint: "necessity played a bigger role as well", since "we were writing code as quickly as we could"; the alternative was a modelling language years away; in hindsight "I'd rather be lucky than good" (OPX19 [32:00–35:53], auto-caption).
- [stated] P. Advice to students who want to become optimization experts: the applications are what is interesting; the algorithmic background soon suffices to be a user, and "to be an expert is really mostly about you know having being exposed to lots of different models that have been built"; "expose yourself to lots of different optimization applications", because the number of fundamentally different model types is small (perhaps 10–20) and the skill is adapting one (OPX19 [59:32–1:01:08], auto-caption, partly paraphrased).
- [stated] P. Why open source lags in MIP: successful open-source projects are built by users out of need, but in MIP "the distance between the typical user and the technology that underlies the product is just massive" (OPX19 [38:35–40:00], auto-caption).
- [observed] S. Gurobi's test regime as Achterberg describes it on the 2020 panel: a MIP test set of about 3,900 models, run with five seeds (about 20,000 jobs per full test), "we use nowadays always five different branded [random] seeds"; acceptance also weighs theory and code simplicity (ATE20 [17:13–20:43], auto-caption). An unidentified panelist adds that testing is not done on the cloud "because we're looking to measure you know one percent point you know 0.2 percent effects" (ATE20 [21:55], auto-caption). These describe the team, not Rothberg's own words.

---

## 8. Dated events with forks, as he tells them

Past tense; each with the situation, the options, what he did, what came of it, and his explanation. Practice details are for agent 03 to check.

- **E1 (1989) Parallel ATMS.** Situation: the assumption-based truth maintenance system was the bottleneck of AI problem solvers. Options: the massively parallel route (a Connection Machine design by others) or modest shared memory. Done: an efficient C implementation first, then a parallel version on a 16-processor Encore Multimax, using real problem-solver traces. Result: 4.7–8.4× on 14 processors; finer grains made the work explode. Explanation at the time: "However, this apparent abundance of parallelism proved to be somewhat elusive to exploit." and the call for "a major new insight" (IJCAI89 pp. 200–205, co-authored with Gupta). He also discounted the rival 100× claim because "First, the Symbolics LISP machine is a relatively slow machine." (p. 205). [stated, co-authored, self-report] P.
- **E2 (1991–1994) From panels to blocks.** The memory-hierarchy work found the bottleneck in data movement ("We find that the major factor limiting performance is the cost of moving data between memory and the processor.", TOMS91 abstract); the thesis found panel methods would not scale; the next step was a block decomposition: "Such a strategy has enormous theoretical scalability advantages over more traditional column-oriented and panel-oriented decompositions. However, little progress has been made in producing a practical subblock method." (SISC94 abstract, co-authored). [stated] P, abstracts only.
- **E3 (1994–1996) Experimental algorithmics with D. S. Johnson.** At ISMP 1994 the group compared TSP heuristics by time against tour quality (TSP94); at SODA 1996, while Rothberg was at Silicon Graphics (OSTI affiliation), they used the Held–Karp bound as a stand-in for optimal tour length, estimated asymptotic constants, and overturned published estimates (HK96). [stated, co-authored] P, abstracts only. Thirty years later he returned to "empirical asymptotic" analysis for LP (EAR26).
- **E4 (1996) Three conditions for parallel sparse Cholesky.** Sole-authored: efficient sequential kernels, more communication bandwidth, and "the sparse matrices used to evaluate parallel sparse factorization performance should be more representative of the sizes of matrices people would factor on large parallel machines"; with all three met, 1.7 Gflops on 128 Paragon nodes (PAN96 abstract). [stated] P.
- **E5 (1998–1999) CPLEX 6.5.** Co-authored account: rather than test single ideas in isolation, apply a "barrage" of cooperating ideas, with "aggressive strategies for determining that a technique is not helping and turning it off automatically" (GAP00 pp. 3, 12–13). Within a year the authors changed their verdict on large LPs: "If this question had been asked in 1998, our response would have been that barrier was clearly best for large models. If that question were asked now, our response would be that there is no clear, best algorithm." (GAP00 p. 12). [stated, co-authored] P. Bixby later credited Rothberg with node presolve, probing, bound strengthening and the first heuristics (OPT101 p. 4) [observed] S.
- **E6 (2008) Blank-slate solver.** Options: port the old design or rethink; done: a new solver built for multi-core machines, licensed without a multi-core surcharge, with a Python interface chosen out of necessity (INF13; OPX19 [32:00–35:53]). [stated, self-report] P.
- **E7 (2013) Measuring MIP parallelism.** He found parallel MIP speedups of 2.18× on 4 cores and 3.28× on 12 (MIPLIB 2010, 87 models; slide 27) and argued from version history that solver progress removes parallelism: "Speed of processing branch-and-bound nodes hasn't changed much over the years" and "Improvements often increase the time spent at the root node" (slide 36); "I'm gonna argue that the, the trend is actually moving in the opposite direction" (SIM13 [45:48]). The most effective concurrent strategy found so far was random seeds (slide 37). [stated, self-report] P.
- **E8 (by 2020) Determinism.** Options: faster non-deterministic parallel code or reproducible runs; Gurobi chose determinism by work counters and accepted a 13–20% cost (PAR20, §4.5). [stated, team] P.
- **E9 (March → October 2025) Concurrent crossover.** The webinar idea (GLP25 [49:17]) became a paper reporting "an average 25-50% improvement in overall runtime" (CC25 p. 2). He also reported that on the public set the default solver was far ahead, said this limited the value of that test, and evaluated on a PDHG-friendly set as well (CC25 pp. 7–8). [stated, self-report] P.
- **E10 (November 2025) Corner push.** Aim: move work from sequential crossover to parallel PDHG. Result: "It unfortunately also significantly increases the total number of PDHG iterations - well beyond our expectations." (BPC25 p. 2); a presolve-based variant was dropped (BPC25 p. 11); he proposed concurrency to capture the cases that win. [stated, self-report] P.
- **E11 (March 2026) PDHG then interior point.** He "eventually settled on a simple and inexpensive approach" after trying several (HYB26 p. 4); "The details of the approach were definitely important." (p. 5); "One modification we tried to this centering scheme seemed promising but was ultimately unsuccessful." (p. 5); the reverse hybrid was abandoned (p. 12); and he recorded that "the cold-started interior-point solver is the overall winner on this set" (p. 9). [stated, self-report] P.
- **E12 (April 2026) Synthetic instance families.** Options: Gurobi's model library "collected from customers and academic users over nearly two decades", or generated families. He chose generated families and explained why the library would mislead: "That means that a significant fraction of the models in our test set are pathological in some sense. While such models are important for improving product robustness, they are less well suited for evaluating performance for common model instances."; "If someone wants help with a model, their aim is typically to send us the smallest model that illustrates the issue they are trying to address."; "the reality is that different people will generate different models for the same problem, and these different models can have very different performance characteristics." (EAR26 p. 9). [stated, self-report] P.
- **E13 (July–September 2026) PDHG inside a MIP solver.** Options: a monolithic PDHG heuristic or swapping the LP engine under all existing heuristics. He chose the swap, measured what it costs (features lost, ablation), found that "Aggregating results over the whole MIPLIB set, or even over our 87-model subset, unfortunately does not show an overall advantage for PDHG.", and argued from the frontier and from an airline customer's models (about 10× faster to near-optimal solutions); "This reinforces our point that, if we had built a monolithic PDHG-based heuristic, rather than integrating PDHG within nearly all of the existing Gurobi heuristics, it would likely not have found many of these incumbents." (MIPH26 pp. 15–19). [stated, self-report] P.

---

## 9. Era and resource context

| Period | Position and resources | What it means for the claims |
|---|---|---|
| 1987–1992 | Stanford graduate student, co-author Anoop Gupta (thesis advisor not checked in this run); DARPA contract and ONR fellowship (IJCAI89 p. 199); Encore Multimax (16 processors), DECstation 3100; Harwell–Boeing matrices (TOMS91) | R1, R2, R11 start here, in computer architecture, before optimization. |
| 1992–1997 | Intel, then Silicon Graphics (OPT101 p. 3, Bixby's account; SGI affiliation in OSTI 416817, 1996); Intel iPSC/860 and Paragon machines (PAN96); co-authors Hendrickson, Eisenstat, Schreiber and D. S. Johnson (DOIs and OSTI records under Sources); parallel barrier with Lustig (ORL96, not read) | Experimental algorithmics (TSP94, HK96) and fill-reducing orderings; vendor-hardware context. |
| 1997–2005 | ILOG CPLEX development team, senior director of CPLEX R&D 1998–2005 (INF13); 296 MHz UltraSparc and 400 MHz Pentium II test machines (GAP00) | R4, R8 (co-authored); a team with proprietary customer models. |
| 2005–2008 | At ILOG; role after 2005 not established (Gaps) | — |
| 2008–2022 | Gurobi co-founder; COO, then CEO; internal sets of about 6,000 MIP (2013), 4,000 MIP and 1,300 LP models (2020); quad-core i7 (2013), 16-core EPYC (2020); distributed and cloud products | Most spoken sources; "we" statements describe a growing company, not his own code. |
| 2023– | Chairman and Chief Scientist; Gurobi 13.0, an Nvidia GH200 system, an RTX PRO 6000 box, a cluster of 8-core EPYC 4364P machines, an LLM for instance generation | Five sole-authored arXiv papers in eleven months, his first sole-authored papers since POL07 among those found. |

---

## Contradictions

Kept as found; not reconciled.

- **C1. Is LP a solved problem?** 2013: "So, in terms of computational demands LP is actually mostly a solved problem." with LP as a subroutine the real bottleneck (SIM13 [4:27–6:20]). 2025–2026: giant LPs are a frontier; "The substantial time required to solve these problems often limits the ability of these applications to solve real-world problems in the desired timeframes" (EAR26 p. 1) and new algorithms are "expanding the horizons for LP" (GLP25 [0:03]).
- **C2. Can runtime growth be predicted?** 2013, asked about asymptotic growth: "Unfortunately it's so problem dependent." (SIM13 [54:30]). 2026: within a model class, "simple regression models typically predict observed runtimes quite well" (EAR26 abstract).
- **C3. Which evaluation standard?** CC25 p. 7 and HYB26 p. 12 judge PDHG methods over broad sets and discount anecdotal wins; MIPH26 p. 2 says averages are "not the best way to evaluate the effectiveness of a new heuristic" and argues from single-model frontiers, while HYB26 p. 12 proposes looking for anecdotal wins for his own method. He separates algorithms from heuristics only implicitly.
- **C4. GPUs for MIP.** March 2025: "general purpose MIP solving that's going to be hard"; GPUs for "specialize phases of the computation maybe", with doubt that it would change total time; "we're so far from being able to exploit a GPU" (GLP25 [1:00:40], auto-caption). July–September 2026: a PDHG-on-GPU root heuristic that "often finds high-quality, high-accuracy solutions faster than current state-of-the-art strategies" (MIPH26 abstract). Consistent with the 2025 hedge about phases, but the tone changed.
- **C5. How much accuracy do users need?** 2025: "my gut feel is that people just need tighter tight um higher quality Solutions tighter tolerances" (GLP25 [40:18], auto-caption) and a speed-or-accuracy choice "is not a welcome choice for most users" (CC25 p. 10). 2026: in MIP heuristics "the degradation that comes from lower accuracy is quite modest" (MIPH26 p. 14), and whether low-accuracy uses are "the exception or the rule" is open (EAR26 p. 18).
- **C6. Do developers see the applications?** 2019: in optimization "it's quite common for you to actually be able to see that entire past [path]" from linear algebra to the customer's application (OPX19 [19:42], auto-caption). The undated first-person blog: users and developers "operate separately for the most part, with the users often in the dark about how exactly the mysterious algorithmic alchemy inside the solver works and the developers largely unaware of the myriad mathematical optimization applications" (BLOG-3R). Same interview, other passage: the user–technology distance "is just massive" (OPX19 [39:47]).
- **C7. When he joined CPLEX.** INF13: joined the CPLEX Development Team in 1997, led R&D from 1998. Bixby on the 2020 panel: CPLEX 6.5 in 1998 "was exactly the point in time at which GU and edy [Ed] joined the team" (ATE20 [5:31], auto-caption). [observed]
- **C8. Concurrent MIP.** 2013: "the most effective strategy we've found so far is, in fact, just to set up different random number seeds" (SIM13 [48:39]). 2020: "in general concurrent mip is actually it's it's not as effective as you might hope", with all cores on one tree usually better (PAR20 [39:54], auto-caption). The settings differ (separate machines in 2013, one multi-core machine in 2020).
- **C9. Public benchmark set (tension, not a contradiction).** Gurobi left Mittelmann's benchmarks in August 2024 (MITT); the company post says "the sizes of many of the test sets no longer align with today's best practices for benchmarking" (BENCH24, no named author). His 2025–2026 papers still use the Mittelmann LP set as their public set while calling it "of moderate size and difficulty" (CC25 p. 6) and listing its "limitations" for the question asked (CC25 p. 6).

---

## Gaps

- **G1. No methodology essay, award lecture or long career interview by him was found.** Searched: yt-dlp YouTube searches (about 20 queries on his name, Gurobi webinars, keynotes, podcasts, "Subject to"), one WebSearch for interviews, Gurobi newsroom and blog pages. The "Subject to" channel has Bixby (2023) and Achterberg (2023) episodes; no Rothberg episode turned up.
- **G2. Full texts not read:** RINS05, BR07, POL07, PROG04, ORL96 (no open copy per Unpaywall); PRE20 (the ZIB-Report PDF sits behind a bot check this run); TOMS91, SPAA94, ASPLOS 1991 (ACM Digital Library behind a bot check); DTIC copies of the 1989/1991 Stanford reports (HTTP 403). Claims from these rest on abstracts only, or are absent.
- **G3. DBLP** (pids 82/5663, 15/5276) returned a bot check; the publication list behind this note comes from OpenAlex (50 works under author A5111499524) and the arXiv API.
- **G4. ESIG 2020 keynote** "Optimization: Are We Getting What We Need?" (YouTube 9s4GO8UGIUw, uploaded 2020-06-03) has no caption track; not transcribed, not read.
- **G5. The 2020 panel** has no speaker labels; passages on cloud testing, pure problem classes, reformulation and integrality labelling could not be attributed.
- **G6. Slides** for PAR20 (Gurobi resource page) returned 404; no Gurobi author page for him was found.
- **G7. No statement in his own name** on the 2018 or 2024 Mittelmann benchmark episodes was found; only the unsigned company post (BENCH24) and Mittelmann's notice (MITT).
- **G8. How he decides what enters a release** beyond "a typical release for us will have you know 20 30 ideas that each contribute a percent or two" (OPX19 [27:06]) is not stated by him; the acceptance rules on record are Achterberg's (ATE20).
- **G9. CPLEX years (1997–2008)** in his own voice: only the co-authored GAP00 and the PROG04 abstract. His role from 2005 to 2008 at ILOG is not established.
- **G10. The Intel period** rests on Bixby's account (OPT101 p. 3); no Rothberg source found.
- **G11. Supervision and review of others** (students, interns, reviewers): nothing found in his own words (agent 04's dimension).
- **G12. Talks before 2013** (ISMP, INFORMS, CO@Work, MIP workshops) were not found as video or slides.

---

## Differences from the prior

The prior (`00-prior.md`, blind) is a record of belief, not a source. Each item: overturned / deepened / new, with the source that decides it.

1. **Deepened.** Prior method 1, "fit the algorithm to the machine". Now dated across 35 years with his reasons: data movement as the limit (TOMS91 abstract, 1991); three conditions for parallel Cholesky (PAN96, 1996); barrier's gains traced to BLAS-3 flops rather than cores (SIM13 [24:58–26:49], 2013); PDHG and Cholesky mapped to memory-bound and compute-bound benchmarks, and "even traditionally compute bound applications are still actually a bit memory bound" (GLP25 [22:27], 2025); the PDHG-on-GPU story corrected to memory bandwidth (CC25 p. 9).
2. **Deepened and new.** Prior method 2, "heuristics judged empirically". Missing from the prior: experimental algorithmics with D. S. Johnson, the TSP time-quality frontier (TSP94, 1994) and asymptotic estimates that overturned published constants (HK96, 1996), and his 2026 return to "empirical asymptotic" analysis with regression, confidence intervals and R² (EAR26).
3. **Deepened.** Prior method 3, "the MIP solver as its own subroutine". Polishing confirmed as domain-independent LNS mutation and combination (POL07 abstract); in 2026 he calls RINS the most effective of Gurobi's 52 heuristics and argues for integrating new engines under all heuristics instead of building a monolithic one (MIPH26 pp. 9, 15). "Guided dives" did not appear in any source read (unverified).
4. **Deepened, partly overturned.** Prior method 4, "Benchmark-driven solver engineering", with "robust defaults over per-model tuning". The test-set rules and brackets are his own (SIM13 slides 17, 19, 35; PAR20), but the defaults-only reading is too strong: "there will always be instances that demand some sort of tuning or reformulation" (GAP00 p. 3, co-authored) and Gurobi support tunes customer models routinely (PAR20 [45:37]).
5. **Overturned for 2025–2026.** Prior method 5, "few papers". He wrote five sole-authored arXiv papers between October 2025 and July 2026 (arXiv API: 2510.24429, 2511.13894, 2603.03150, 2604.16192, 2607.14483).
6. **Deepened.** Prior fact 1 and unsure item 2 (titles): COO 2008–2015, CEO 2015–2022, Chairman and Chief Scientist from 2 January 2023 (PR23); CPLEX team from 1997, R&D lead 1998–2005 (INF13).
7. **Deepened.** Prior fact 2: thesis report STAN-CS-92-1459, November 1992 (OSTI 6363278); co-authorships with Hendrickson (SISC98, IJOC98), Eisenstat (SIMAX98) and Schreiber (OOC99) confirmed by DOI.
8. **Deepened.** Prior fact 3: RINS (Danna, Rothberg, Le Pape, Math. Program. 102(1), 2005) and sole-authored polishing (INFORMS J. Comput. 19(4), 2007) confirmed by Crossref; "became a CPLEX feature" not checked; it is settled in 05 §1.2 (later papers use polishing as a CPLEX switch).
9. **Partly resolved.** Prior unsure item 1 (barrier code; confusion with Lustig): Bixby credits "Ed's parallel barrier, which was the first parallel barrier" linked into CPLEX through SGI (OPT101 p. 3, observed); Rothberg says of Gurobi's parallel Cholesky "We wrote our own." (SIM13 [57:16], team "we"); Lustig and Rothberg co-authored "Gigaflops in linear programming" (ORL96). Who wrote Gurobi's barrier is still not established.
10. **Largely resolved.** Prior unsure item 2 (path): Intel first, then SGI (OPT101 p. 3, Bixby's account, the only source for Intel); the SGI affiliation is independently on the 1996 SODA record (OSTI 416817).
11. **Partly resolved.** Prior unsure item 3 (whose benchmarking conventions): difficulty thresholds and geometric means appear in his own 2013 slides and 2020 talk and in the co-authored 2000 paper; the five-seed regime is described by Achterberg (ATE20, observed); his 2025–2026 papers take the shifted geometric mean from Achterberg's thesis (CC25 p. 6). Supervision: nothing found.
12. **New.** Not in the prior at all: the determinism stance and its measured cost (PAR20); accuracy as part of every comparison (R3); hardware parity (GLP25); the root-node principle (R5); the MIP "sweet spot" criterion for adding problem classes (OPX19); his first paper, on a parallel AI system (IJCAI89), whose conclusion ("this apparent abundance of parallelism proved to be somewhat elusive to exploit", p. 205) he repeated in substance about MIP 24–31 years later; scepticism about quantum and GPU claims (PAR20, OPX19, CC25).
13. **Deepened.** Prior "common picture" (public face of commercial MIP performance): he is also, in his own words, a sceptic of parallel, GPU and quantum claims and a stickler for fair baselines and accuracy (R1–R3, R11).

---

## Sources

Him alone, written:

1. CC25. E. Rothberg, "Concurrent Crossover for PDHG", arXiv:2510.24429, 28 Oct 2025. Read in full. Primary.
2. BPC25. E. Rothberg, "Backing PDHG into a Corner", arXiv:2511.13894, 17 Nov 2025 (PDF dated 19 Nov 2025). Read in full. Primary.
3. HYB26. E. Rothberg, "Hybridizing PDHG and Interior-Point Methods", arXiv:2603.03150, 3 Mar 2026. Read in full. Primary.
4. EAR26. E. Rothberg, "Empirical Asymptotic Runtime Analysis of Linear Programming Algorithms", arXiv:2604.16192, 17 Apr 2026. Read in full. Primary.
5. MIPH26. E. Rothberg, "Using a MIP Solver as a PDHG-Based MIP Heuristic", arXiv:2607.14483 (v1 16 Jul 2026; v2 2 Sep 2026 read). Read in full (v2). Primary.
6. POL07. E. Rothberg, "An Evolutionary Algorithm for Polishing Mixed Integer Programming Solutions", INFORMS J. Comput. 19(4):534–541, 2007, DOI 10.1287/ijoc.1060.0189. Abstract only (Crossref). Primary.
7. PAN96. E. Rothberg, "Performance of Panel and Block Approaches to Sparse Cholesky Factorization on the iPSC/860 and Paragon Multicomputers", SIAM J. Sci. Comput., 1996, DOI 10.1137/s106482759426715x (conference version SHPCC 1994, DOI 10.1109/shpcc.1994.296661). Abstract only (OpenAlex). Primary.
8. THESIS92. E. Rothberg, "Exploiting the memory hierarchy in sequential and parallel sparse Cholesky factorization", Stanford CS technical report STAN-CS-92-1459, Nov 1992, OSTI 6363278. Abstract only (OpenAlex; OSTI record). Primary.
9. INF13. E. Rothberg, "Gurobi Optimization", INFORMS O.R. & Analytics Success Stories industry profile, undated (text implies about 2013: "In the five years since the company was founded"; author line "chief operating officer"; page metadata 2017-02-02), https://www.informs.org/Impact/O.R.-Analytics-Success-Stories/Industry-Profiles/Gurobi-Optimization. Read in full. Primary.
10. PR23. Gurobi Optimization press release "Gurobi Appoints Duke Perrucci as Chief Executive Officer", 2 Jan 2023 (quotes Rothberg), https://www.gurobi.com/company/newsroom/gurobi-appoints-duke-perrucci-as-chief-executive-officer. Read. Primary for the quote.
11. PR20. Gurobi Optimization press release "Gurobi Bolsters R&D Team with Addition of Three Mathematical Optimization Experts", 4 Aug 2020 (quotes Rothberg), https://www.gurobi.com/company/newsroom/gurobi-bolsters-rd-team-with-addition-of-three-mathematical-optimization-experts. Read. Primary for the quote.
12. BLOG-3R. "3 Reasons Mathematical Optimization Is Such a Powerful and Versatile AI Problem-Solving Technology", Gurobi blog, byline "Gurobi Team", first person, introduced as Rothberg's, undated, https://www.gurobi.com/resources/blog/3-reasons-mathematical-optimization-is-such-a-powerful-and-versatile-ai-problem-solving-technology. Read in part. Primary (attributed).

Him alone, spoken:

13. SIM13. E. Rothberg, "Parallelism in Linear and Mixed Integer Programming", Simons Institute workshop "Parallel and Distributed Algorithms for Inference and Optimization", Berkeley, 24 Oct 2013: event page and abstract https://simons.berkeley.edu/talks/ed-rothberg-2013-10-24; slides https://simons.berkeley.edu/sites/default/files/docs/825/rothbergslides.pdf (41 slides, read in full); video https://www.youtube.com/watch?v=PhEhQhGDCvs (human subtitles, read in full; excerpt saved). Primary.
14. OPX19. "Fireside Chat with Dr. Ed Rothberg (Gurobi Optimization CEO) and Mike Watson of Opex Analytics", YouTube (Gurobi), uploaded 16 Sep 2019, https://www.youtube.com/watch?v=GM-h4RfzLUQ. Auto-captions read in full; excerpt saved. Primary.
15. DSC19. "Data Science Based Decisions: Mixed-Integer Programming", Data Science Central podcast, YouTube (Gurobi), uploaded 7 Nov 2019, https://www.youtube.com/watch?v=9GU384msb6g. Auto-captions read in full; excerpt saved. Primary.
16. CLIP19. "Why Should Data Scientists Use Mixed Integer Programming (MIP)", YouTube (Gurobi), uploaded 14 May 2019, https://www.youtube.com/watch?v=RDOsP-gUWgQ. Auto-captions read in full; saved complete. Primary.
17. PAR20. "How to Exploit Parallelism in Linear Programming and Mixed-Integer Programming", Gurobi webinar, YouTube, uploaded 21 Aug 2020, https://www.youtube.com/watch?v=FJz1UxaMWRQ (description names Rothberg as presenter). Auto-captions read in full; excerpt saved. Primary.
18. ATE20. "Ask the Experts: Geek Out On MIP with Gurobi's R&D Leaders" (Rothberg, Gu, Bixby, Achterberg, Jeffrey), YouTube (Gurobi), uploaded 15 Jul 2020, https://www.youtube.com/watch?v=i9c-j-YwkrM. Auto-captions read in full; excerpt saved. Primary for the two passages attributed to him; observed for the rest.
19. FOR21. "Boost Profitability and Efficiency with Mathematical Optimization" (Rothberg with Forrester's Mike Gualtieri), YouTube (Gurobi), uploaded 10 Dec 2021, https://www.youtube.com/watch?v=tXO0Lc4he_w. Rothberg's part read in full; excerpt saved. Primary.
20. GLP25. "New Options for Solving Giant LPs", Gurobi webinar, YouTube, uploaded 20 Mar 2025, https://www.youtube.com/watch?v=B9rKByy2ym4. Auto-captions ('en-orig') read in full; excerpt saved. Primary.

Co-authored (the authors' joint position):

21. IJCAI89. E. Rothberg, A. Gupta, "Experiences Implementing a Parallel ATMS on a Shared-Memory Multiprocessor", IJCAI 1989, pp. 199–205, https://ijcai.org/Proceedings/89-1/Papers/032.pdf. Read in full. Primary.
22. TOMS91. E. Rothberg, A. Gupta, "Efficient sparse matrix factorization on high performance workstations—exploiting the memory hierarchy", ACM Trans. Math. Softw. 17(3), 1991, DOI 10.1145/114697.116809 (Stanford report version DOI 10.21236/ada326885). Abstract only. Primary.
23. SISC94. E. Rothberg, A. Gupta, "An Efficient Block-Oriented Approach to Parallel Sparse Cholesky Factorization", SIAM J. Sci. Comput. 15(6), 1994, DOI 10.1137/0915085. Abstract only. Primary.
24. SPAA94. J. P. Singh, E. Rothberg, A. Gupta, "Modeling communication in parallel algorithms: a fruitful interaction between theory and systems?", SPAA '94, pp. 189–199, DOI 10.1145/181014.181329. Abstract only. Primary.
25. TSP94. D. Johnson, J. Bentley, L. McGeoch, E. Rothberg, "Running time vs. tour quality for the traveling salesman problem", abstract, 15th International Symposium on Mathematical Programming, Ann Arbor, Aug 1994, OSTI 36171. Abstract only. Primary.
26. HK96. D. S. Johnson, L. A. McGeoch, E. E. Rothberg, "Asymptotic experimental analysis for the Held-Karp traveling salesman bound", 7th ACM-SIAM Symposium on Discrete Algorithms (SODA), Atlanta, Jan 1996, OSTI 416817 (affiliation: Silicon Graphics). Abstract only. Primary.
27. SIMAX98. E. Rothberg, S. C. Eisenstat, "Node Selection Strategies for Bottom-Up Sparse Matrix Ordering", SIAM J. Matrix Anal. Appl., 1998, DOI 10.1137/s0895479896302692. Abstract only. Primary.
28. SISC98. B. Hendrickson, E. Rothberg, "Improving the Run Time and Quality of Nested Dissection Ordering", SIAM J. Sci. Comput., 1998, DOI 10.1137/s1064827596300656 (also E. Rothberg, B. Hendrickson, "Sparse Matrix Ordering Methods for Interior Point Linear Programming", INFORMS J. Comput. 10(1):107–113, 1998, DOI 10.1287/ijoc.10.1.107). Abstracts only. Primary.
29. OOC99. E. Rothberg, R. Schreiber, "Efficient Methods for Out-of-Core Sparse Cholesky Factorization", SIAM J. Sci. Comput., 1999, DOI 10.1137/s1064827597322975. Abstract only. Primary.
30. GAP00. R. E. Bixby, M. Fenelon, Z. Gu, E. Rothberg, R. Wunderling, "MIP: Theory and Practice — Closing the Gap", System Modelling and Optimization (IFIP), Kluwer 2000, pp. 19–49, DOI 10.1007/978-0-387-35514-6_2; preprint (dated 30 Mar 2000) read in full at https://miplib2010.zib.de/miplib2003/paper/bixbyfenelongurothbergwunderling2000.pdf. Primary.
31. PROG04. R. E. Bixby, M. Fenelon, Z. Gu, E. Rothberg, R. Wunderling, "Mixed-Integer Programming: A Progress Report", The Sharpest Cut, ch. 18, pp. 309–325, 2004, DOI 10.1137/1.9780898718805.ch18. Abstract only. Primary.
32. PRE20. T. Achterberg, R. E. Bixby, Z. Gu, E. Rothberg, D. Weninger, "Presolve Reductions in Mixed Integer Programming", INFORMS J. Comput. 32(2):473–506, 2020, DOI 10.1287/ijoc.2018.0857. Abstract only. Primary.
33. TPWRS20. Y. Chen, F. Pan, J. Holzer, E. Rothberg, Y. Ma, A. Veeramany, "A High Performance Computing Based Market Economics Driven Neighborhood Search and Polishing Algorithm for Security Constrained Unit Commitment", IEEE Trans. Power Syst., 2020, DOI 10.1109/tpwrs.2020.3005407. Abstract only. Primary.

Identified, not read:

34. RINS05. E. Danna, E. Rothberg, C. Le Pape, "Exploring relaxation induced neighborhoods to improve MIP solutions", Math. Program. 102(1):71–90, 2005, DOI 10.1007/s10107-004-0518-7. Not read (no open copy). Primary.
35. BR07. R. E. Bixby, E. Rothberg, "Progress in computational mixed integer programming—A look back from the other side of the tipping point", Ann. Oper. Res. 149(1):37–41, 2007, DOI 10.1007/s10479-006-0091-y. Not read (no open copy; cited in MIPH26 p. 1). Primary.
36. ORL96. I. J. Lustig, E. Rothberg, "Gigaflops in linear programming", Oper. Res. Lett. 18(4):157–165, 1996, DOI 10.1016/0167-6377(96)83270-6. Not read (no open copy; mentioned by him in GLP25 [1:37–3:12]). Primary.

Observed and context:

37. OPT101. "You have to figure out who your customer is going to be — An interview with Bob Bixby", Optima 101 (MOS newsletter), Sep 2016, pp. 3–4 read, https://mathopt.zib.de/Optima-Issues/optima101.pdf. Secondary (Bixby on Rothberg).
38. BENCH24. Gurobi Team, "An Update on Gurobi's Participation in the Mittelmann Benchmarks", Gurobi blog, undated, https://www.gurobi.com/resources/blog/an-update-on-gurobi-s-participation-in-the-mittelmann-benchmarks. Read. Context (company, no named author).
39. MITT. H. Mittelmann, "Benchmarks for Optimization Software", notice on the 2018 and August 2024 withdrawals, https://plato.asu.edu/bench.html, read 2026-12-04. Context (third party; solver context only).
40. ATE-page. Gurobi event page "Ask the Experts: Geek Out On MIP with Gurobi's R&D Leaders" (dated 1 September 2022 on the page; speaker bios), https://www.gurobi.com/resources/webinar-events/ask-the-experts-geek-out-on-mip-with-gurobis-rd-leaders. Read. Secondary (metadata; its date conflicts with the 2020 upload).
