# Gerald Gamrath · 02 Stated methodology (what he says solver research should be)

| Field | Value |
|---|---|
| Researcher | Gerald Gamrath. Diploma in applied mathematics (Wirtschaftsmathematik), TU Berlin, March 2010, with the diploma thesis *Generic Branch-Cut-and-Price* (cover: "bei PD Dr. M. Lübbecke", dated 16 March 2010; the homepage names Lübbecke and Grötschel as supervisors). Dr. rer. nat., TU Berlin: defence 20 March 2020, thesis *Enhanced Predictions and Structure Exploitation in Branch-and-Bound*, reviewers Thorsten Koch and Domenico Salvagnin (DOI 10.14279/depositonce-10710, DataCite: available 2020-11-10). ZIB student assistant 2007–2010, research assistant 2010–2019; main ZIB project the SAP supply-chain cooperation. I²DAMO GmbH from October 2019 (headed the SCIP development for release 7.0); since February 2020 develops COPT (Cardinal Optimizer) in a cooperation with Cardinal Operations (homepage HP, last updated 28 Nov 2020, read 2026-12-05). Listed as "Gerald Gamrath (COPT Cardinal Operations)" among the MIP Workshop 2024 speakers. Living. DBLP 77/8030 (13 records, 2010–2023, via `scripts/dblp_works.py`, SPARQL); ORCID 0000-0001-6141-5937 (13 works). |
| Dimension | Research agent 02 of 06: stated methodology. What he says MIP solver research and development should be: how methods are chosen, built, measured, judged and shipped, sorted into the seven layers of `references/research-extraction-framework.md` §一. Whether he practised it is agent 03's job; where his texts narrate what he did, the item is tagged *self-report*. |
| Research date | 2026-12-05 |
| Sources consulted | 36 listed under Sources: 22 consulted (13 primary texts of his, read in full or in the passages cited: 7 by him alone, 4 co-authored, 2 team release reports; plus 9 records, event pages and search runs used for dates and identifiers) and 14 identified but not read. WebSearch: 5 of 5 calls used. Everything else came from curl (ZIB homepage and member page, DepositOnce, Optimization Online, Springer open-access PDFs, CMU EWO seminar page, PDB18 workshop page, mixedinteger.org), the DataCite, Crossref, ORCID, Unpaywall and OpenAlex APIs, DBLP SPARQL, `scripts/find_talks.py` (yt-dlp YouTube search) and pdftotext. |
| Local corpus | `references/sources/{papers,talks,essays,software,publications}` held only `.gitkeep` placeholders at the start: no user-supplied material. `private/` was not opened. |
| Saved this run | Nothing under `../sources/talks/`: no recording with subtitles was found, and the one audio recording found (EWO15) could not be transcribed here (see Gaps). |
| Blocked, not bypassed | ZIB OPUS (`opus4.kobv.de`, all ZIB-Report PDFs) answered with an automated bot-check (proof-of-work) page; the OR 2021 abstract book host (`liser.elsevierpure.com`) answered with a challenge page (HTTP 403, also via WebFetch). Neither was circumvented. ZIB-Reports were read from their Optimization Online copies where those exist. |

## Reading guide

**Tags.**

| Tag | Meaning |
|---|---|
| [stated] | His own words in a text or talk he authored alone: the PhD thesis (PHD20), the diploma thesis (DIP10), the sole-authored journal paper (EJCO14), his homepage (HP), his talk slides (EWO15, PDB18) and his MIP 2024 abstract (MIP24). |
| [stated, co-authored] | A joint paper (SEA10 with Lübbecke; SC16 with seven co-authors, two of them at SAP; EJCO20 with Berthold and Salvagnin; REOPT15 with Hiller and Witzig). The authors' joint position, not attributable to him alone. |
| [stated, team] | The SCIP Optimization Suite release reports SCIP32 (21 authors) and SCIP70 (28 authors). He is first author of both, but only the parts the reports' own "Code Contributions" lists assign to "GG" are his. |
| [stated, self-report] | His own account of something he did or measured. Agent 03 should check it against papers, code and data. |
| [observed] | Someone else's statement about him. None found for this dimension. |
| [inferred] | My reading, marked as such. |

P = primary (his own text or talk, co-authored ones included). S = secondary.

**Voice warnings.**

- PHD20 is sole-authored and CC BY 4.0, but five of its chapters rest on joint work, which he names himself (PHD20 p. 5): Chapter 2 with his master's student Christoph Schubert (Sections 2.2–2.4 follow the joint OR 2017 paper; Section 2.1 on test sets, measures and setup is the thesis's own extension, PHD20 p. 45), Chapter 4 with Schubert, Chapter 5 with Timo Berthold and Domenico Salvagnin, Chapter 6 with Berthold, Ambros Gleixner, Anna Melchiori and Salvagnin, Chapter 7 with Berthold, Stefan Heinz and Michael Winkler. He writes "we" throughout. The Introduction, Section 2.1, Chapter 8 and the Acknowledgements carry the most weight as his own voice.
- EWO15 and PDB18 are slide decks: bullet text only, no speaker notes. PDB18's title slide reads "Gerald Gamrath and the SCIP team".
- MIP24 is a program abstract only; no slides or recording were posted on the workshop page.
- SC16 was read as ZIB-Report 16-45 (November 2016), not as the published *Journal of Computational Mathematics* version.
- SEA10 was read as the Optimization Online preprint (March 2010), not the LNCS version.
- No essay, interview, podcast, blog post, lecture notes or advice-to-students piece by him was found (see Gaps). His stated methodology therefore comes almost entirely from the methodological sections of his theses and papers and from two slide decks; the COPT years (2020–2026) are covered by one abstract.

**Page conventions.** PHD20: printed page numbers (PDF page = printed + 8; Acknowledgements pp. i–ii). DIP10: printed (PDF = printed + 6). EJCO14 and EJCO20: journal page numbers. SC16: ZIB-Report printed numbers (PDF = printed + 2). SEA10: preprint page. SCIP32, SCIP70: report page numbers. REOPT15: PDF page of ZIB-Report 15-24. Slides: printed slide number, with the PDF page in brackets (EWO15 and PDB18 repeat pages for overlays).

**Source keys** (full entries under Sources). Him alone, written: PHD20, DIP10, EJCO14, HP. Him alone, slides and abstract: EWO15, PDB18, MIP24. Co-authored: SEA10, SC16, EJCO20, REOPT15. Team: SCIP32, SCIP70. Records and event pages: ZIBM, ORCID, DBLP, DCITE, XREF, EWOP, PDBW, MIPW, YTS. Not read: OR21, CPAIOR13, OR17, MAGG15, PRES15, SBPH16, SDFP19, JACK17, MIPLIB10, MIPLIB17, SCIP80, EWO15-audio, HPTALKS, AE14.

---

## 0. Claims repeated three or more times (the real beliefs)

| # | Claim (faithful paraphrase) | Count | Where and when | Voice |
|---|---|---|---|---|
| R1 | Judge a new solver method in two stages: first its immediate task in an isolated setting that suppresses side-effects (for branching: the optimal value given as cutoff, primal heuristics off, more components off as needed), then its effect on the solver's default run. | 4 | EJCO14 pp. 107–108 (2014: sandbox experiment, then "But does this also hold for default settings and a state-of-the-art branching rule?"); PHD20 p. 51 (2020: "We typically perform two types of computational experiments in this thesis when evaluating new branching rules."); PHD20 p. 64 and p. 69 (sandbox settings defined and reused); PHD20 p. 222 ("We evaluated each method in two steps. First, we measured the success in its immediate task.") | stated |
| R2 | Node counts are the natural measure for branching, but raw counts mislead because strong-branching side-effects hide nodes; separate decision quality from side-effects (the fair node number) and never compare nodes on instances where a version timed out. | 5 | PHD20 p. 2 (2020: a combination of measures "including the novel fair node number"), p. 49, p. 52, pp. 56–57, p. 222; also applied to lookahead (PHD20 §4.4.8) and cited in the team report SCIP70 p. 21 | stated (thesis), co-authored origin (OR17, not read) |
| R3 | MIP solvers show performance variability; make results reliable by running each instance several times with permuted input or changed random seeds, and treat each instance–seed pair as an instance. | 5 | EJCO14 p. 107 (2014, four permutations, but averaged per instance, see Contradictions); SCIP32 p. 17 (2016, team: permutation of the original problem, a feature the report credits to GG, p. 26); PHD20 p. 47 and p. 69 (2020); SCIP70 p. 4 (2020, team: five seeds) | stated + team |
| R4 | Aggregate with the shifted geometric mean and always put the number of solved instances next to it; report subsets (solved by at least one version, hard instances, affected instances) rather than one overall average. | 5 | DIP10 pp. 36–37 (2010); SEA10 p. 8 (2010); EJCO14 p. 107 (2014); PHD20 pp. 47–50 (2020); SCIP70 pp. 4–5 (2020, team) | stated + co-authored + team |
| R5 | Improvements matter most on hard instances; an overhead on easy instances is acceptable when hard ones gain. | 4 | PHD20 p. 50 (2020: "By excluding instances that are already easy to solve, we focus on harder instances where improvement is particularly needed."); PHD20 p. 185 (gains of multi-aggregated branching grow with hardness); PHD20 p. 222 footnote 1 (definition of hard); SCIP32 p. 24 (2016, team: new features "may create a performance overhead on easy instances" but pay off on hard ones) | stated + team |
| R6 | Prefer generic solver technology over ad hoc, problem-specific codes: the solver should detect and exploit structure itself, without user-supplied problem knowledge. A tailored code may win, and that is accepted. | 7 | DIP10 pp. 1–2 and 127–128 (2010); SEA10 pp. 1–2, 8, 11 (2010); SC16 p. 11 and p. 19 (2016); PHD20 p. 186 and p. 188 (2020); HP (to 2020); MIP24 (2024: structure-based presolve reductions) | stated + co-authored |
| R7 | A structure-specific method is fine inside a general solver if detecting the structure is cheap enough to be performance-neutral elsewhere; when it is not, find a way to predict when the method pays. | 4 | PHD20 p. 50 ("affected" subset rationale), p. 186 (two passages: detection cost; criteria to predict the scheme's power); DIP10 p. 128 and SEA10 p. 11 (2010: decide "whether it may pay" to decompose) | stated + co-authored |
| R8 | Research results are implemented inside the solver and released in source; whether a method becomes a default is decided by measured performance, and the default status is reported. | ≥7 | DIP10 p. 2 and SEA10 p. 11 (2010: GCG to become part of a SCIP release); EJCO14 p. 112 (2014: default in SCIP 3.1); REOPT15 p. 13 (2015: "will be part of the next SCIP release"); PHD20 p. 2, p. 76, p. 119, p. 166, p. 186, p. 220, p. 223 (2020) | stated + co-authored |
| R9 | An expensive idea is first measured at full scale to establish its potential, then cut down (abbreviated, filtered, guided by cheap history information) and applied "carefully". | 5 | PHD20 p. 77, pp. 118–119 ("demonstrating the potential of lookahead branching when applied carefully"), p. 166 (cloud too expensive for hybrid branching, so a cloud-free degeneracy-aware variant), p. 223; REOPT15 p. 13 (2015: "Applied carefully within SCIP") | stated + co-authored |
| R10 | Research problems come from visible failures on real instances (a measured gap in the solver, or a customer model structure); the remedy is then generalised into a method any model can use. | 6 | EJCO14 p. 101 / PHD20 p. 62 (aflow30a gap between predicted and actual node bounds); PHD20 p. 121 ("Motivated by this observation", dual degeneracy); EWO15 slides 34–35 (2015, customer supply chains with independent components); SC16 p. 2 and p. 11 (2016, bottlenecks hidden by public benchmarks; a generic proxy for a supply-chain feature); MIP24 (2024: "We address examples that caused our analysis of those structures") | stated + co-authored |
| R11 | Frame a study as a short list of explicit research questions and answer them in order. | 5 | PHD20 p. 2 (two thesis questions), p. 64 (Ch. 3: questions (i)–(iii)), p. 78 (Ch. 4: (i)–(iii)), p. 123 (Ch. 5: (i)–(iii)); EJCO20 p. 241 (abstract posed as questions) | stated + co-authored |

Claims that appear only twice are kept in the layers below, not in this table (for example: correct a published result when the baseline or an implementation was wrong, PHD20 p. 77 and p. 122).

---

## 1. Taste: what is worth doing, and what is a good result

**1.1 The goal is solver performance.** [stated, P] "The ultimate goal of MIP research is to improve solver performance." (PHD20 p. 47, 2020). The measure he names next is solving time to optimality, aggregated over a test set (PHD20 p. 47). The thesis opens with the same aim, phrased as advancing the state of the art in branch-and-bound by building every method into SCIP: "The goal of this thesis is to advance the state-of-the-art in branch-and-bound for MIP." (PHD20 p. 2).

**1.2 Branching research is computational by nature, so methodology is the rigour.** [stated, P] Theory rarely settles which branching rule is better: "It is rarely possible to prove theoretically that one rule outperforms the other." (PHD20 p. 45). Hence, with "limited theoretic evidence", "using a sound methodology to perform and evaluate computational experiments is of utmost importance" (PHD20 p. 46). He allows "very few exceptions" and names one example, Le Bodic and Nemhauser (2017) (PHD20 p. 45).

**1.3 Two guiding principles.** [stated, P] The thesis is organised around two questions: "How should the effect of a branching decision be predicted?" and "How can the branch-and-bound method be improved by exploiting structures in MIP instances?" (PHD20 p. 2). He calls the first one open, a question that "has not been answered conclusively despite the considerable research activities in this field" (PHD20 p. 2), and restates both as the "two guiding principles" of the work in the conclusions (PHD20 p. 221).

**1.4 Generic beats ad hoc, even when it is slower.** [stated, P, 2010] Branch-and-price was the field's counterexample to generic solving: "almost every application of branch-(cut-)and-price is ad hoc, i.e., problem specific" (DIP10 p. 1). He conceded the cost of genericity, "Typically, such a generic implementation does not achieve the performance of a problem specific one." (DIP10 p. 1), and argued its value: a generic code carries acceleration strategies and expert knowledge that a basic problem-specific code would lack, and it "enables researchers to easily test new ideas" (DIP10 pp. 1–2, paraphrase plus quote). [stated, co-authored, P, 2010] SEA10 says the same: "It is to be expected that a tailor-made approach will outperform a generic one" (SEA10 p. 8), so customisation hooks are kept. [stated, P, 2020] Ten years later the generic principle is phrased from the solver's side: problem knowledge "can hardly be fed into a MIP solver due to the generality of the approach" (PHD20 p. 188), so solvers detect common structures themselves (PHD20 pp. 188–189).

**1.5 Build on a well-maintained framework rather than from scratch.** [stated, co-authored, P, 2010] "The charm of building on a well-maintained framework" lies in not re-implementing the standard MIP machinery (pseudocost branching, presolving, propagation, heuristics, cuts) (SEA10 p. 1, quote plus paraphrase). GCG was designed so that it benefits automatically when SCIP's own components improve (SEA10 p. 2, paraphrase).

**1.6 Real instances outrank public benchmarks for finding problems.** [stated, co-authored, P, 2016] The SAP cooperation "helps tremendously to exhibit current bottlenecks of MIP solvers that may remain hidden when testing on publicly available benchmark sets" (SC16 p. 2). [stated, team, P] The public MIPLIB 2010 benchmark set of 87 instances "can only provide a rough picture for the performance of a MIP solver" (SCIP32 p. 24, 2016); his own thesis calls an 87-instance set "usually considered too small to test performance in a reliable way" (PHD20 p. 46, 2020).

**1.7 A smaller tree is not automatically a better branching rule.** [stated, P] His thought experiment "super-strong branching" solves child nodes as sub-MIPs, solves everything at the root, and would win any tree-size comparison while doing no branching at all: it "hid" nodes in sub-MIPs (PHD20 pp. 51–52, paraphrase). Conclusion: "looking at the tree size alone, as the solver reports it, may lead to wrong conclusions" (PHD20 p. 52). Gains that come only from side-effects are not credited to the branching decisions (PHD20 p. 114, see §4.9).

**1.8 Candour about the size of engineering contributions.** [stated, P] On three implementation tricks added to strong branching: "Some of them may be considered common sense, but at least they have not been implemented in the state-of-the-art academic MIP solver SCIP before." (PHD20 p. 67; nearly the same sentence in EJCO14 p. 105, 2014). He then measured them separately and found they add only about 2 % time and 1 % nodes (PHD20 p. 71, see §4.8).

**1.9 Non-default methods can still earn their place.** [stated, P] Methods that lose on sequential running time are argued for niches where tree size matters: tight memory and massively parallel solving, where fewer nodes means less message passing (EJCO14 pp. 111–112, 2014; PHD20 p. 75 and p. 118, 2020), and the offline training of machine-learned branching rules (PHD20 p. 118). [stated, team, P] The SCIP 7.0 report repeats both niches for the lookahead rule he implemented (SCIP70 p. 21; implementation credited to GG, p. 40).

**1.10 MIP as a bag of tricks, open to other fields.** [stated, P, 2018] To a heuristic-search audience he summarised MIP solving as branch-and-bound with LP bounds, "accelerated by a bag of tricks", and closed with discussion questions: "what can we learn from each other?", whether MIP techniques could serve search and search could serve MIP components (PDB18 slide 17 [PDF p. 48]). He called the branching rule's effect a "dramatic performance impact" (PDB18 slide 7 [PDF p. 34]).

---

## 2. Problem choice: where problems come from, timing, when to stop

**2.1 From a measured gap in the solver.** [stated, self-report, P] Strong branching with domain propagation (SBDP) started from an observation on one instance: on aflow30a, for almost half of the nodes the node LP bound later exceeded the strong-branching prediction, closing on average 10 % of the gap (EJCO14 p. 101; PHD20 p. 62, paraphrase). Timing argument: strong branching "should react upon the continuous improvement in domain propagation techniques" (EJCO14 p. 101, 2014); in the thesis, "it can and should react upon the continuous improvement in domain propagation techniques" (PHD20 p. 63, 2020).

**2.2 From customer models.** [stated, P, 2015] On the SAP supply-chain instances: a company's supply chain often has independent sections, which would be better solved separately, but the "customer wants his complete supply chain in one model", with one global time limit, and some models only split up during presolving; the answer was a components presolver (EWO15 slides 35–36 [PDF pp. 47–50], quote plus paraphrase). Presolving mattered because the models are huge and redundant, "even more when a generic model is used for all types of supply chains" (EWO15 slide 34 [PDF p. 45]). [stated, co-authored, P, 2016] "Although a well-modeled problem should not contain disconnected components, we observe that they occur frequently in our supply chain instances." (SC16 p. 9). [stated, P] His homepage describes the SAP project as "trying to improve the model formulation as well as to develop new general and problem specific methods" inside SCIP and SoPlex (HP).

**2.3 From an assumption everybody relies on.** [stated, co-authored, P, 2020] The dual-degeneracy study was chosen to test a premise: "All these works are based on the claim that degeneracy is very common in real-world MIP instances." The analysis was done "in order to reinforce that claim and provide further motivation to consider degeneracy in more components of MIP solvers" (EJCO20 p. 244). The thesis turns this into question (i) of its chapter: "Should dual degeneracy be a standard consideration in branching rules?" (PHD20 p. 123).

**2.4 Why the need never ends.** [stated, P, 2020] "as the capabilities of solvers improve, practitioners tend to enhance their models with more aspects on a finer scale", which he reads as an ongoing need for computational MIP research (PHD20 p. 1).

**2.5 From information the solver already has and throws away.** [stated, P] Multi-aggregated variables removed in presolving "may represent high-level decisions providing superior branching options" (PHD20 p. 4); the LP solver's choice among alternative optima is "more or less random" (PDB18 slide 13 [PDF p. 41], 2018; similarly PHD20 p. 121).

**2.6 Naming the hard question and deferring it.** [stated, P, 2010] The diploma thesis ends on what it calls "The most challenging question": whether there really is a significant share of problems for which the generic branch-cut-and-price approach is more effective than branch-and-cut when the structure is not known in advance, which requires detecting whether reformulation pays and how to do it (DIP10 p. 128, quote plus paraphrase). [stated, co-authored, P] SEA10 p. 11 states the same question and calls it "the subject of our current research". On full automation he was cautious in one text and optimistic in the other: "An actual implementation of such a fully automated solving process is still a long way off." (DIP10 p. 1) versus a generic implementation needing little user interaction being "rather a matter of months than years from now" (SEA10 p. 2), after conceding "While one may be sceptical about such a complete automatism" (SEA10 p. 2). See Contradictions.

**2.7 When to stop or shelve.** [stated, P] He shelves or narrows a direction when its overhead does not pay on general instances, and then looks for a class where it does: branching on multi-aggregated variables gave no benefit on general MIP ("the additional overhead did not pay off on average", PHD20 p. 185) but helped scheduling instances, so the proposed next step is to detect when to use it (PHD20 p. 186). On lookahead branching inside state-of-the-art hybrid rules: "We are skeptical about that" (PHD20 p. 119), because those rules do few strong branchings and the lookahead overhead weighs even more; more research needed. The thesis itself stops with a joke: having reached page 224, "we feel that it is a good time to conclude this thesis here" (PHD20 p. 224).

**2.8 Directions he forecast (2020).** [stated, P] Degeneracy: "we expect that the treatment of degeneracy in MIPs will gain more and more attention in the next years" (PHD20 p. 223). Machine learning: "the application of machine learning to imitate lookahead branching results is a promising line of research"; "We are in contact with different machine learning scientists regarding possible cooperations in that direction." (PHD20 p. 224). Whether these happened is agents 05/06's job.

**2.9 COPT years (2024).** [stated, P] The only readable statement of problem choice from his COPT work is the MIP Workshop 2024 abstract: "Presolving is an essential component of modern MIP solvers." The new reductions range "from techniques based on specific structures like precedence graphs or symmetry relations to improvement of general techniques like probing", and "We address examples that caused our analysis of those structures" (MIP24, 4 June 2024).

---

## 3. Idea generation

**3.1 Do in the prediction what the node will do anyway.** [stated, P] SBDP: "perform the same domain propagation steps that are already performed at each node of the branch-and-bound tree also during strong branching" (EJCO14 p. 101; PHD20 p. 63, quoted from the thesis wording; the two texts agree up to small edits).

**3.2 Look one level deeper, then make it affordable.** [stated, P] Lookahead branching builds on Glankwamdee and Linderoth (2011) (PHD20 p. 78) and asks whether better decisions or side-effects cause its tree reduction (question (i), PHD20 p. 78). The full version's overhead was "prohibitive" (PHD20 p. 77), which generated the follow-up ideas: reduced candidate sets, re-using grand-child results, filtering, pseudocost-based candidate selection (PHD20 §4.6).

**3.3 Mine simple statistics for tricks.** [stated, self-report, P] About 69 % of the infeasible strong-branching children were up-children, which he explains by modelling habits (fixing a binary to one usually has more impact than fixing it to zero); hence evaluate the up-child first (PHD20 p. 68). Strong-branching LP solutions are checked for integrality because he is "optimistic" they are more integral than the node LP solution (PHD20 p. 68, paraphrase around the quoted word).

**3.4 Let stored global structures drive heuristics.** [stated, P] The structure-driven fix-and-propagate heuristics use the clique table, the variable bound graph and variable locks to predict what a fixing will imply, so that the heuristics "make domain propagation their driving force" instead of using it as a safeguard (PHD20 p. 189).

**3.5 Generalise a customer feature through a proxy.** [stated, co-authored, P, 2016] For the shift-and-propagate extension motivated by production start-up variables: "In SCIP's general setting, we were forced to implement this strategy without specific supply chain knowledge." The proxy was binary variables not restricted from above by any constraint; the extension helped general MIP too and became a default (SC16 p. 11, quote plus paraphrase).

**3.6 Thought experiments define measures.** [stated, P] The fair node number came out of the super-strong-branching thought experiment and a lemma counting the nodes a side-effect-free "branching oracle" would need (PHD20 pp. 51–55). He rejected the alternative of counting every strong-branching LP as a node because time already measures effort and the count is not a valid branch-and-bound tree (PHD20 pp. 55–56, paraphrase).

**3.7 Reuse one costly computation in several places.** [stated, P] If cloud points (alternative LP optima) are generated for branching, other components such as diving and large-neighbourhood heuristics could use them too, to justify the cost (PHD20 p. 167, paraphrase). [stated, team, P] Lookahead as a richer teacher for machine-learned branching rules (SCIP70 p. 21; PHD20 p. 118).

**3.8 Preliminary experiments first, explanation afterwards.** [stated, self-report, P] Design details are often settled by preliminary runs and then explained: "In preliminary experiments, this turned out to be more effective." followed by "We believe that this is due to ..." (PHD20 p. 140).

---

## 4. Experiments and execution

**4.1 Sandbox, then default (R1).** [stated, P] Sandbox settings provide the optimal value as cutoff and disable primal heuristics; "other solver components may be disabled as well, depending on the context" (PHD20 p. 51, paraphrase with fragment). In 2014 the sandbox also switched off cutting planes and the components presolver, "in order to focus on the branch-and-bound search and to decrease performance variability" (EJCO14 p. 107). Why the default run is still needed: the sandbox "may miss effects on a standard MIP solution process that needs to find an optimal solution first" (PHD20 p. 51). For heuristics the first stage is success rate, time to first solution and primal integral (PHD20 p. 222, paraphrase).

**4.2 Shadow runs to isolate a per-call effect.** [stated, P] To measure SBDP's effect on single strong-branching calls he ran SBDP right after each standard call on the same variable, reset the LP basis, and did not let the search use SBDP's results; this was chosen over two separate runs "to isolate the impact of the new method on each single strong branching call and avoid noise introduced by differences in the branch-and-bound tree" (PHD20 p. 65; same design in EJCO14 p. 103).

**4.3 Test sets.** [stated, P] MIPLIB 2010's benchmark set alone is too small; he uses the union of the MIPLIB 3, 2003 and 2010 benchmark sets (MMM, 168 instances) and adds Cor@l (MMMC, 496 instances after removing duplicates) (PHD20 pp. 46–47). [stated, team, P, 2020] SCIP's internal base test set (514 instances) was selected with the MIPLIB 2017 selection method "without overrepresenting particular applications" (SCIP70 p. 4). [stated, P, 2010] In the GCG study, small test sets picked by GCG's own performance were used to tune features, but not for the GCG-versus-SCIP comparison, which used the complete sets (DIP10 p. 35, paraphrase): an explicit guard against selection bias.

**4.4 Variability (R3).** [stated, P] Causes named: imperfect tie-breaking under floating-point differences, early-stopped expensive methods whose outcome depends on variable and constraint order, and amplification through the tree (PHD20 p. 47; EJCO14 p. 107). Remedy: "we mostly change the initial random seed in SCIP to trigger variability" (following Lodi and Tramontani 2013), or permute rows and columns with older SCIP versions; then "we treat every instance-seed combination or each permutation of an instance as an individual instance" (PHD20 p. 47). [stated, team] SCIP 7.0 release testing used five seeds including seed zero, the released one (SCIP70 p. 4).

**4.5 Aggregates and their biases (R4).** [stated, P] Shifted geometric mean, defined without the inner maximum of Achterberg's definition because it is redundant for shifts of at least 1 and loses accuracy for small shifts (PHD20 p. 48, paraphrase). Time-outs enter with the time limit, which biases averages towards the variant that times out more and makes measured speed-ups lower bounds; PAR10 may overestimate slowdowns and favour the variant that solved more; performance profiles cannot reliably compare more than two versions (citing Gould and Scott 2016); "there is no choice that comes without any drawbacks" (PHD20 p. 48, quote plus paraphrase). His choice: shifted geometric mean without extra penalty, plus the number of solved instances (PHD20 p. 48). [stated, P, 2010] Earlier argument for the shifted geometric mean: it "does not overestimate the huge numbers, as it is done by the arithmetic mean" (DIP10 p. 36).

**4.6 Subsets.** [stated, P] all (numerically inconsistent results removed), oneoptimal (solved by at least one version), hard (in oneoptimal and at least 100 s with one version), alloptimal (for node comparisons), instances with at least 100 nodes, and affected (search tree changed, proxied by differing dual simplex iteration counts), the last for methods that only act on special structures detected at no cost (PHD20 p. 50). [stated, team] SCIP70 uses brackets [t, T] of increasing difficulty plus affected, both-solved and diff-timeout (SCIP70 p. 4).

**4.7 Node comparisons.** [stated, P] "tree size should not be compared among instances where some versions timed out" (PHD20 p. 49): a smaller node count for a timed-out version can mean better decisions or a slower rule. He admits the restriction biases against expensive rules and offsets it by also reporting solved counts and times (PHD20 pp. 49–50). Node counts also let him judge a prototype before it is fast: "It allows measuring the potential of a branching rule even with a first prototype that is not necessarily implemented very efficiently." (PHD20 p. 49).

**4.8 Ablate the parts.** [stated, self-report, P] After the main SBDP experiment he reran with the three extra strong-branching tricks; they gave about 2 % time and 1 % nodes more: "This shows that the main improvement comes indeed from applying domain propagation within strong branching." (PHD20 p. 71).

**4.9 Decision rules for features.** [stated, self-report, P]
- Side-effect-only gains are switched off: "Since both methods only reduce the tree size due to side-effects, but do not improve the branching decisions, we decided to switch them off" (PHD20 p. 114).
- A feature that does not help is disabled even when the measured difference is below 1 %: "we conclude that the child node initialization does not improve performance and should be disabled" (PHD20 p. 114).
- Keep the simple version when the elaborate one does not pay: full activity-based bound tightening in cloud sampling "did not pay off, so we stayed with the simple approach" (PHD20 p. 155).
- Choose comparators that keep a comparison clean: standard pseudocosts rather than random selection, to stay close to reliability branching and "to reduce the effect of performance variability on the comparison" (PHD20 p. 149).
- Order components by cost: "We are running the faster heuristics first because a solution generated by them provides a cutoff bound" for the expensive one (PHD20 p. 216).

**4.10 Hardware and reproducibility.** [stated, P] Every run of one experiment on the same hardware, one job per cluster node; the exception, comparisons of tree sizes only, where he could "trade reliable time measurements for higher throughput" (PHD20 p. 51). SCIP versions are given "to allow a reproduction of the results" (PHD20 p. 50), with git hashes for SCIP and SoPlex (PHD20 p. 57, p. 69). Evaluation with IPET plus python and R scripts (PHD20 p. 50).

**4.11 Measures follow the user's goal.** [stated, co-authored, P, 2016] In the SAP project, time to optimality was set aside: "In our project, however, we apply a more customer-oriented measure." (SC16 pp. 16–17): the best primal bound within a customer time limit per instance, binned by gap, and the primal integral normalised by each instance's time limit, which they call "richer than the traditional way of comparing solution times or solution qualities" for this setting (SC16 p. 27). "In our cooperation, we defined tight time limits in order to set ambitious goals." (SC16 p. 17). Parameters were customised: features found inefficient on these instances were reduced or disabled, "most prominently the probing presolver", and heuristics made more aggressive "in order to focus on finding solutions rather than proving optimality" (SC16 p. 18). [stated, P, 2010] Similarly in GCG: charge 100 % gap for no solution, while noting that for general MIPs this value "is often exceeded and would therefore not be a good choice" (DIP10 p. 37).

**4.12 Cost tiers in presolving.** [stated, team, P, 2016] SCIP 3.2's presolving levels classify reductions as fast, medium or exhaustive; each round runs the fast ones and escalates only if reductions fall short of the target rate, checking after every exhaustive presolver (SCIP32 p. 6, paraphrase; "presolving levels" credited to GG, SCIP32 p. 26).

**4.13 Show each reduction's impact.** [stated, P, 2024] "For each reduction, we show computational results demonstrating its impact." (MIP24).

**4.14 Numerics belong to the engineering.** [stated, co-authored, P, 2016] On wide-range customer coefficients: larger infinity and a safety threshold, reliability checks on incrementally updated activities ("This helped to avoid several cases of incorrect bound tightenings", SC16 p. 16), and a feasibility check relative to the largest contribution in a row, because absolute tolerances break under scaling (SC16 p. 16, paraphrase).

---

## 5. Judging results

**5.1 Decompose a gain before believing it.** [stated, self-report, P] The fair node number showed that full strong branching's tree-size advantage over pseudocost branching comes mostly from side-effects (fair node number more than six times the reported node count; decisions alone 59 % fewer nodes, side-effects another 84 %) (PHD20 p. 58). Hybrid branching's fair node number is only 20.5 % above full strong branching, which "proves how important it is to support early branching decisions by strong branching" (PHD20 p. 59). He re-analysed his own 2014 SBDP result with it: "We can conclude that about 43 % of the tree size reduction is caused by these side-effects" (PHD20 p. 70).

**5.2 Expect the default-run effect to shrink.** [stated, P, 2014] "As was to be expected, this results in a smaller impact of SBDP" under default settings, because time goes into cuts and heuristics that SBDP does not improve and the optimum must be found first (EJCO14 p. 108, quote plus paraphrase).

**5.3 Know which way a subset biases.** [stated, team, P, 2020] Regular testing on "solvable" subsets "should rather underestimate the positive effect, if there is any", since instances only the new version solves are missing (SCIP70 p. 4). [stated, P] alloptimal understates a time gain because it drops exactly the instances the better version solved (PHD20 p. 70, paraphrase).

**5.4 Report failures as results.** [stated, self-report, P]
- Lookahead: overhead "prohibitive" at full scale (PHD20 p. 77); abbreviated version: 20.8 % fewer nodes but 18.8 % slower than full strong branching (PHD20 p. 118).
- First filtering idea for lookahead: "Unfortunately, this does not give the desired result." (PHD20 p. 101).
- Cloud branching: "the cost for generating a cloud of solutions often outweighs the benefits" (PHD20 p. 121); too time-consuming for hybrid branching (PHD20 p. 166).
- Multi-aggregated branching: no benefit on general MIP (PHD20 p. 185).
- GCG: pseudocosts halve time on p-median, but on the RAP instances, solved in very few nodes, "the use of pseudocosts does not pay off" (DIP10 p. 126).
- [stated, co-authored, 2016] SoPlex long-step ratio test: the supply-chain set showed "only little potential for performing such long steps" (SC16 p. 14); steepest edge "was outperformed by the cheaper devex pricing rule" on those instances (SC16 p. 14).

**5.5 Correct earlier numbers, including colleagues'.** [stated, self-report, P] Lookahead: the thesis presents "updated computational results" correcting Schubert's master's thesis, which "used a inferior scoring method for the reference full strong branching run, thus overestimating the positive effect of lookahead branching" (PHD20 p. 77). Cloud branching: the reimplementation fixed "a bug in the cloud strong branching implementation of Berthold and Salvagnin (2013) that biased their previous experiments" (PHD20 p. 122).

**5.6 Admit that side-effects never fully disappear.** [stated, P] Even in sandbox settings, "side-effects can arguably never be completely avoided" (PHD20 p. 57).

**5.7 Declare doubt.** [stated, P] Lookahead inside hybrid rules: "We are skeptical about that" (PHD20 p. 119), stated next to the claim that careful lookahead beats full strong branching (PHD20 p. 119). See Contradictions.

**5.8 Look beyond the average.** [stated, P, 2010] Equal weight to each test set in overall means, but "we name these differences, anyhow, and do not just consider the average value" when problem classes behave differently (DIP10 p. 37); changes of at least 5 % against the default are highlighted in tables (DIP10 p. 36).

---

## 6. Writing and talks

**6.1 Numbered questions (R11).** [stated, P] Chapters pose numbered questions up front and answer them in order, with the final answer signposted ("we can conclusively answer question (iii)", PHD20 p. 75).

**6.2 Headline numbers and shipping status in introductions and conclusions.** [stated, P] The thesis introduction gives every chapter's main percentage and says which methods are defaults (PHD20 pp. 2–4); chapter conclusions end with the SCIP release that includes the method (PHD20 p. 76, p. 119, p. 166, p. 186, p. 220).

**6.3 Instance-wise appendices.** [stated, P] Detailed instance-wise tables accompany every evaluation: PHD20 Appendix B (pp. 257–482, sections B.1–B.6); EJCO14 Table 5; DIP10 Appendix D (Tables D.1–D.30).

**6.4 Structure discussed with colleagues.** [stated, self-report, P] He thanks four colleagues "for repeatedly discussing the structure of my introduction and conclusions" and others for proofreading (PHD20 p. ii).

**6.5 A personal, light voice.** [stated, P] Footnotes joke about vacation examples (PHD20 p. 1, p. 224).

**6.6 Talk shapes.** [stated, P] To an industrial-academic seminar (CMU EWO, 2015): the suite's history told through application projects (chip verification, gas transport, supply chain), each tied to the solver features it produced (EWO15 slides 16–40). To a heuristic-search workshop (2018): MIP explained as tree search for outsiders, ending in open questions for both communities (PDB18). At MIP 2024: structures, the examples that prompted them, the reductions, and per-reduction computational impact (MIP24).

**6.7 Contribution transparency in team reports.** [stated, team, P] Both release reports he first-authored end with a "Code Contributions of the Authors" section naming who implemented what (SCIP32 p. 26; SCIP70 pp. 39–40). Whether he introduced this practice is not known.

---

## 7. Research organisation

**7.1 A large shared code base as the research platform.** [stated, P] "My work would not have been possible without the large team of researchers working on the SCIP optimization suite." (PHD20 p. i). He describes himself as a main developer of SCIP "for the last nine years" (PHD20 p. 222). His slides list the team's scale and practices: in 2015 more than 450,000 lines of C, 20 % documentation, "30 000 assertions, 4 000 debug messages", HowTos on debugging and automatic testing (EWO15 slide 10 [PDF p. 19]); in 2018, 35+ active developers at 5 development centres, and seven former developers building commercial solvers at CPLEX, FICO Xpress, Gurobi, MOSEK and GAMS (PDB18 slide 2 [PDF p. 3]).

**7.2 Industry cooperation as a research engine.** [stated, co-authored, P, 2016] The combination of supply-network knowledge and solver complexity "motivated the practitioners from SAP and the developers of the academic MIP solver SCIP to join forces" (SC16 p. 18, quote plus paraphrase). [stated, self-report, P] SAP funded his ZIB position (PHD20 p. i, paraphrase).

**7.3 Students' theses seed chapters.** [stated, self-report, P] The fair node number and lookahead branching grew from work with "a master student I supervised at ZIB", Christoph Schubert (PHD20 p. 5, p. 45, p. 77); branching on multi-aggregated variables began in Anna Melchiori's master's thesis at Padova (PHD20 p. 169). How he supervised is agent 04's question.

**7.4 Release management.** [stated, self-report, P] "I am happy that I2DAMO hired me to manage the SCIP 7.0 release" (PHD20 p. i). He is first author of the SCIP 3.2 and 7.0 reports (SCIP32, SCIP70).

**7.5 Long horizons alongside development.** [stated, self-report, P] His doctorate took more than nine years (PHD20 p. i, paraphrase), while he worked as a SCIP developer and on the SAP project.

---

## 8. Dated events with forks, as he tells them

Each event: situation, options open at the time, what he did, what came of it, how he explained it. Past tense; his words where a source has them.

**E1. 2008–2010: a generic branch-and-price solver as SCIP plugins (GCG).** *Situation:* branch-and-price applications were ad hoc; generic codes (BaPCod, DIP) re-implemented standard MIP machinery, and only DIP was public, without a release (SEA10 p. 2). *Options:* a stand-alone generic code; problem-specific implementations; or an extension of SCIP. *Did:* started GCG in November 2008 (EWO15 slide 23 [PDF p. 33]) as plugins on SCIP; the user supplied the structure, GCG reformulated and solved original and extended problem together (DIP10 p. 2, p. 125). *Outcome:* on structured classes GCG beat SCIP; on the capacitated p-median sets, shifted geometric mean 220.1 s against 294.0 s, 9 against 19 time-outs, and 84.3 s with a knapsack pricing solver (SEA10 p. 9, Table 1). First public release with SCIP 3.0 in August 2012 (EWO15 slide 39 [PDF p. 53]). *Explanation:* "The charm of building on a well-maintained framework" (SEA10 p. 1). [inferred] The "matter of months" forecast of March 2010 (SEA10 p. 2) was met about two and a half years later.

**E2. 2010: how the GCG evaluation was set up.** *Situation:* limited compute (workstation-class machines, CPLEX 12.1 as LP solver, SCIP 1.2.0.5; DIP10 p. 35). *Options:* tune and compare on the same reduced sets, or separate them. *Did:* used small test sets for feature experiments and complete sets for the GCG–SCIP comparison, because the small sets were chosen with GCG's own performance in view (DIP10 p. 35). *Explanation:* given in the text as the reason (paraphrase above).

**E3. 2010–2016: the SAP cooperation sets the yardstick.** *Situation:* SAP SNP models up to 30 million variables and constraints, about four hours in batch, minutes interactively (SC16 pp. 4–6). *Options:* judge progress by time to optimality, or by what the customer sees. *Did:* measured the best primal bound within instance-specific limits and a time-normalised primal integral, set tight limits, customised parameters (probing presolver reduced, heuristics more aggressive), and built generic components: a components presolver, structure-based heuristics, a generalised shift-and-propagate extension, sparse pricing in SoPlex (SC16 pp. 9–18). *Outcome:* solution quality improved from SCIP 1.2.0 to 3.1.0 until all but one instance got a solution; the shift-and-propagate extension became a SCIP default for general MIP (SC16 p. 11, p. 17). *Explanation:* "We managed to exploit supply-chain-specific structures without tying ourselves to specific models." and "some features are even better exploited inside the general MIP solver" (SC16 p. 19).

**E4. 2012–2014: strong branching with propagation built inside the MIP solver.** *Situation:* the gap between strong-branching predictions and node bounds (aflow30a). *Options:* the LP solvers' optimised strong-branching interfaces (CPLEX, Xpress), or strong branching implemented in SCIP. *Did:* implemented it in SCIP, accepting possibly slower LP solves, to add propagation and three tricks (PHD20 p. 67). *Outcome (2014 analysis):* sandbox, 13 % less time over 168 instances, 25 % fewer nodes on instances solved by both; smaller gains with default settings; default in SCIP 3.1 (EJCO14 pp. 107–112). *Outcome (2020 re-analysis, same experiments, new methodology):* 672 instance–permutation pairs, 12.1 % less time on all, 19.5 % on oneoptimal, 32.8 % on hard; 25.2 % fewer nodes but only 14.4 % fewer fair nodes, so about 43 % of the node reduction came from side-effects (PHD20 p. 70). *Explanation:* propagation keeps improving, and strong branching should follow (EJCO14 p. 101).

**E5. 2017: a new measure instead of raw nodes.** *Situation:* branching rules with strong branching report fewer nodes partly because side-effects hide them. *Options:* raw nodes; nodes plus all strong-branching LPs; a side-effect-corrected count. *Did:* with Schubert, defined the fair node number (OR 2017, extended in PHD20 Ch. 2). *Outcome:* used for every branching chapter of the thesis and cited in SCIP70 p. 21. *Explanation:* the strong-branching-LP count was rejected because time measures effort better and the count is no valid tree (PHD20 pp. 55–56).

**E6. 2017–2020: lookahead branching kept, cut down, corrected and not made default.** *Did:* the full rule cut fair nodes by 40 % against full strong branching but cost too much; the abbreviated and pseudocost-based versions followed; Schubert's earlier gains were corrected downward; a first filter failed; side-effect-only features were switched off (PHD20 pp. 77, 101, 114, 118–119). *Outcome:* pseudocost-based abbreviated lookahead was more than 13 % faster with 4 % fewer nodes than full strong branching (PHD20 p. 223); shipped in SCIP 7.0, not as default (PHD20 p. 119; SCIP70 p. 21). *Explanation:* "We are skeptical about that" for hybrid rules; niche uses named (PHD20 pp. 118–119).

**E7. 2013–2020: from cloud branching to degeneracy-aware hybrid branching.** *Situation:* cloud branching existed (Berthold and Salvagnin 2013); degeneracy was assumed to be common. *Did:* measured degeneracy first (two measures, one new), fixed a bug that had biased the 2013 experiments, built cloud variants of several rules, and for the default hybrid rule switched to adjusting weights by degeneracy measures without generating clouds (PHD20 pp. 121–123, 166; EJCO20). *Outcome:* cloud full strong branching 18.4 % faster on hard instances; degeneracy-aware hybrid 15.3 % faster on affected instances, default in SCIP 7.0 (PHD20 p. 166). *Explanation:* the cloud's cost "often outweighs the benefits" (PHD20 p. 121).

**E8. 2014–2015: branching on multi-aggregated variables kept for a niche.** *Did:* extended full strong branching with disjunctions from presolve multi-aggregations (Melchiori's master's thesis, CPAIOR 2015). *Outcome:* no benefit on general MIP, 26 % faster on hard scheduling instances; part of the SCIP distribution from 3.2 (PHD20 pp. 185–186, p. 223). *Explanation:* general-disjunction branching needs propagation and conflict analysis that handle general disjunctions well, and LP updates that keep the factorisation; future work should detect when the scheme pays (PHD20 p. 186).

**E9. October 2019 – February 2020: from ZIB to I²DAMO to COPT.** *Did:* joined I²DAMO, managed the SCIP 7.0 release, then started developing COPT with Cardinal Operations (HP; PHD20 p. i). *Explanation:* none found in his words. After 2020 his publication record shows only the SCIP 8.0 co-authorship (DBLP; SCIP80 not read).

**E10. 4 June 2024: presolving in COPT presented at the MIP Workshop.** *Did:* presented new presolving techniques in COPT, structure-based (precedence graphs, symmetry) and improvements of general techniques (probing), each with computational results (MIP24). *Explanation:* only the abstract is available; no slides or recording were posted.

---

## 9. Era and resource context

| Period | Position and resources | Practices stated in this period |
|---|---|---|
| 2007–2010 | ZIB student assistant, diploma student; SCIP 1.2, CPLEX 12.1 as LP solver; experiments on single workstations (Core 2, Pentium D; DIP10 pp. 35–36) | Generic over ad hoc; small tuning sets kept separate from comparison sets; shifted geometric mean with 5 % highlighting |
| 2010–2019 | ZIB research assistant, PhD student for 9+ years, SCIP main developer; position funded by SAP; ZIB clusters (Xeon E5420, E5672, E5-2670v2), one job per node, 2–8 h limits; MMM and MMMC test sets; IPET; 35+ developers across 5 centres by 2018 | Sandbox + default evaluation, permutations then seeds, fair node number, subsets, git-hash reproducibility, customer-oriented measures in the SAP project |
| Oct 2019 – Feb 2020 | I²DAMO GmbH, managing the SCIP 7.0 release (28-author report) | Release-level testing: five seeds, solvable subsets, brackets (team) |
| Feb 2020 – | COPT development in a cooperation with Cardinal Operations; closed-source commercial solver; team size not known | Presolving reductions from structures found in examples, each with measured impact (one abstract only) |

Resource threshold [inferred]: his evaluation protocol assumes a dedicated cluster (hundreds of instances × several seeds × hours, exclusive nodes). The two-stage design and the fair node number are cheap to adopt; the variability protocol is not. Seniority [inferred]: none of the stated rules depends on seniority; the industry cooperation and release management did.

---

## Contradictions

Kept as found; not reconciled.

1. **How permutation runs are aggregated, 2014 against 2020.** 2014: "For each instance, we take the arithmetic mean of the solving time and number of branch-and-bound nodes over the four regarded permutations", and an instance counts as solved only if all four permutations are solved (EJCO14 p. 107). 2020: each permutation or seed is "an individual instance" (PHD20 p. 47; applied to the same SBDP experiments, PHD20 p. 69). The headline SBDP numbers changed with it (13 % in 2014; 12.1 %, 19.5 % and 32.8 % on different subsets in 2020).
2. **Shifted geometric mean, 2010 against 2020.** 2010 defines it with the inner maximum of each shifted value and 1 (DIP10 p. 36); 2020 drops the maximum on purpose and explains why (PHD20 p. 48). Shifts vary across texts: 10 for time and nodes (SEA10 p. 8), 10 and 100 (EJCO14 p. 107), 1 and 10 for the re-analysed SBDP experiments (PHD20 p. 69), 10 in Ch. 2 (PHD20 p. 58), 1 s and 100 nodes in release testing (SCIP70 p. 4).
3. **Tree size: indicator or trap.** Tree size "is a direct indicator of the quality of the branching decisions taken" (PHD20 p. 49) and is the measure that lets prototypes be judged early, yet "looking at the tree size alone, as the solver reports it, may lead to wrong conclusions" (PHD20 p. 52). His answer is the fair node number; the tension remains in how he uses raw nodes for early prototypes.
4. **Lookahead: promise and scepticism on one page.** "demonstrating the potential of lookahead branching when applied carefully" and "We are skeptical about that" (integration into state-of-the-art rules) (PHD20 p. 119).
5. **Full automation of decomposition, March 2010.** "still a long way off" (DIP10 p. 1) against "rather a matter of months than years from now" (SEA10 p. 2). The two refer to different targets (full automation versus little user interaction), but both were written the same month.
6. **Generic against tailored.** Generic code will not reach tailored performance and generic parts can be replaced by problem-specific ones once the approach proves promising (DIP10 p. 1, p. 127; SEA10 p. 8), against "some features are even better exploited inside the general MIP solver" (SC16 p. 19).
7. **What success means.** In research, the ultimate goal is solver performance measured by time to optimality (PHD20 p. 47); in the SAP project, time to optimality was replaced by the primal bound within customer time limits (SC16 pp. 16–17).
8. **Sandbox definition.** 2014: cutoff, heuristics, cutting planes and components presolver off (EJCO14 p. 107). 2020: cutoff and heuristics off always, other components "depending on the context" (PHD20 p. 51); in Chapter 2's experiment conflict analysis for strong-branching children was disabled as well (PHD20 pp. 57–58).

---

## Gaps

- **No essay, interview, podcast, blog, lecture notes or advice to students** by him was found: two WebSearch calls aimed at talks and interviews, the ZIB homepage and member page, the COPT and I²DAMO sites (no mention of him), the CO@Work 2015 and 2020 pages (no mention). His stated method rests on theses, papers, slides and one abstract.
- **No talk recordings.** `scripts/find_talks.py` (9 YouTube queries, 12 candidates) found nothing by him; the MIP 2024 page posts no slides or video for his talk.
- **EWO15 audio not transcribed.** A 28.4 MB MP3 of the 13 February 2015 CMU EWO seminar exists (`egon.cheme.cmu.edu/ewo/audio/EWO_Seminar_02_13_2015.mp3`); no speech-to-text tool was available in this run. Its spoken remarks and Q&A may hold method statements. Next step: transcribe locally and save under `../sources/talks/`.
- **OR 2021 talk not read.** A search result names *Introduction to the Cardinal Optimizer* in the OR 2021 abstract book; the host returned a challenge page (curl and WebFetch). Its content is unverified and not used.
- **COPT years (2020–2026) almost empty.** One abstract (MIP24) and the homepage; nothing on how COPT tests releases, chooses defaults or builds its test sets. The team.json hint mentions OR 2021 and MIP 2024 talks; neither has readable content beyond the MIP24 abstract.
- **Talks listed on his homepage without materials** (HPTALKS): INFORMS 2019 *Branching Improvements in SCIP 7.0*, OR 2017, CORS 2016, ISMP 2015, IFORS 2014, DIMACS 2014 results, Aussois 2014, CPAIOR 2013, EURO/INFORMS 2013, Optimisation in Industry 2013 (Melbourne), INFORMS 2011 and 2012, SCIP Workshop 2012, EURO and ISMP 2012, SEA 2010, and the Hanoi 2013 fall school (with Miltenberger). No slides were linked.
- **AE14 not found.** *Designing and Engineering the SCIP Optimization Suite* (with Grötschel, Algorithm Engineering summer school, Bad Herrenalb, 2014) is the title most likely to state engineering method; the summer-school page returned 404 and one WebSearch found nothing.
- **Papers not read** (closed access, or ZIB-Report copy behind the bot check): OR17 (its content is reported as extended in PHD20 Ch. 2), CPAIOR13, PRES15 (*Progress in presolving*, first-authored; likely states presolve design principles), SBPH16, SDFP19, MAGG15, JACK17, MIPLIB10, MIPLIB17, SCIP80. MIPLIB 2010 and 2017 would show his part in benchmark design (he co-created both and maintained MIPLIB 2010, HP) but are 16-author papers.
- **Teaching and supervision statements**: none found beyond naming supervised students (agent 04).
- **Reasons for leaving ZIB for industry** (2019–2020): not found in his words.

---

## Differences from the prior

The prior (`00-prior.md`) is a record of belief written before research; it is compared here, not cited.

1. **Deepened, partly overturned: "judged by its effect on the whole solver under default settings".** His stated protocol has two stages, with the isolated sandbox first and the default run second (R1; PHD20 p. 51, p. 222; EJCO14 pp. 107–108). Methods that fail the default test can still ship as non-default options for niches (lookahead, multi-aggregated branching: PHD20 p. 119, p. 186).
2. **New: the fair node number** as his own contribution to evaluation methodology, with his own re-analysis showing 43 % of an earlier result came from side-effects (PHD20 pp. 51–60, p. 70). The prior names isolating a component but not this measure.
3. **Deepened: "Careful computational evaluation".** Concrete stated rules: time-limit bias, rejection of PAR10 and multi-version performance profiles, node comparisons only on all-solved instances, hard and affected subsets, one job per node, git hashes (PHD20 pp. 46–51, p. 57).
4. **New: his evaluation method changed over time** (per-instance averaging of permutations in 2014; instance–seed pairs in 2020; the shifted-mean definition changed between 2010 and 2020) (Contradictions 1–2).
5. **Overturned (direction): "later transfer to industrial-scale supply-chain models".** The SAP cooperation began in 2010, was his main ZIB project and funded his position; several generic methods came out of it (components presolver, structure-based heuristics, generalised shift-and-propagate) (HP; PHD20 p. i; SC16 pp. 2, 9–11; EWO15 slides 33–36). Industry came first, then the generic method.
6. **Deepened, with nuance: "Generic over problem-specific".** In 2010 he conceded that tailored codes win and kept hooks to replace generic parts (DIP10 p. 1, p. 127; SEA10 p. 8); in 2016 the rule became generalising a customer feature through a proxy (SC16 p. 11); in 2020 structure-specific methods were acceptable when detection is cheap (PHD20 p. 186).
7. **Deepened: "Reuse what the search already computed".** His own rationales: propagate in strong branching what the node will propagate anyway (EJCO14 p. 101), multi-aggregated variables as presolve-removed high-level decisions (PHD20 p. 4), alternative LP optima as information the LP solver discards (PDB18 slide 13). Attribution check: the SCIP 3.2 reoptimization research "was mainly carried out by JW" (Witzig) (SCIP32 p. 26), although Gamrath is first author of REOPT15.
8. **New: negative results and corrections are reported as results** (cloud cost, multi-aggregation on general MIP, failed lookahead filter, long-step ratio test, Schubert's overestimate, the 2013 cloud bug) (§5.4–5.5).
9. **New: customer-oriented measures** in industrial work: primal bound within customer limits, normalised primal integral, deliberately tight limits (SC16 pp. 16–17, 27).
10. **Deepened: GCG.** Development began November 2008 (EWO15 slide 23); diploma thesis dated 16 March 2010 under Lübbecke; first release August 2012 with SCIP 3.0 (EWO15 slide 39); the open problem he named in 2010 was automatic detection of decomposable structure (DIP10 p. 128; SEA10 p. 11).
11. **Confirmed with detail: the doctorate.** TU Berlin, defence 20 March 2020, reviewers Koch and Salvagnin, supervision passed from Grötschel to Koch, title *Enhanced Predictions and Structure Exploitation in Branch-and-Bound* (PHD20 cover and p. i; DCITE).
12. **Confirmed with detail, one point still open: the move to industry.** I²DAMO from October 2019 to manage the SCIP 7.0 release; COPT with Cardinal Operations from February 2020 (HP; PHD20 p. i). Whether he coordinated SCIP 3.2 is not stated anywhere read; he is its first author (SCIP32).
13. **Resolved: attribution doubts.** He is first author of the dual-degeneracy study (EJCO20). SCIP 7.0's degeneracy-aware hybrid branching and lookahead branching are credited to GG (SCIP70 p. 40). In SCIP 3.2 he is credited with presolving levels, the bound, clique and variable-bound heuristics, branching on multi-aggregated variables, probing, memory management and problem permutation; most new presolvers there are credited to Weninger (SCIP32 p. 26). Shift-and-propagate itself is Berthold and Hendel's (SC16 p. 11).
14. **New: the COPT era is missing from the prior**, and so is his stated view of presolving as essential and structure-driven (MIP24, 2024).

---

## Sources

One line each: key — title — author(s) — date — URL or DOI — primary/secondary — status.

**Primary, by him alone**
- PHD20 — *Enhanced Predictions and Structure Exploitation in Branch-and-Bound* (doctoral thesis, TU Berlin, CC BY 4.0) — Gerald Gamrath — defence 2020-03-20, published 2020-11-10 — DOI 10.14279/depositonce-10710 (verified via DataCite) — primary — read: pp. i–ii, 1–5, 45–71, 75–78, 93–94, 101, 114, 118–123, 140, 144, 149, 155, 165–170, 185–189, 216, 220–224, plus the table of contents.
- DIP10 — *Generic Branch-Cut-and-Price* (Diplomarbeit, TU Berlin) — Gerald Gamrath — 2010-03-16 — https://www.zib.de/userpage/gamrath/publications/gamrath2010_genericBCP.pdf (no DOI; title, date and supervisor checked on the PDF) — primary — read: front matter, pp. 1–2, 35–37, 125–128.
- EJCO14 — *Improving strong branching by domain propagation*, EURO Journal on Computational Optimization 2:99–122 — Gerald Gamrath — 2014 (received 2013-07-31, accepted 2014-02-17) — DOI 10.1007/s13675-014-0021-8 (Crossref) — primary — read pp. 99–112.
- HP — personal homepage at ZIB — Gerald Gamrath — last updated 2020-11-28, read 2026-12-05 — https://www.zib.de/userpage/gamrath/ — primary — read in full.
- EWO15 — *The SCIP Optimization Suite* (slides, 56 PDF pages), CMU EWO Seminar — Gerald Gamrath — 2015-02-13 — https://egon.cheme.cmu.edu/ewo/docs/EWO_Seminar_02_13_2015.pdf — primary — read in full.
- PDB18 — *Heuristic and Exact Search in Mixed-Integer Programming* (slides, 48 PDF pages), International Workshop on Pattern Databases and Large-Scale Search, ZIB — Gerald Gamrath and the SCIP team — 2018-10-05 — https://pdb18.zib.de/16_Gerald_Gamrath.pdf — primary — read in full.
- MIP24 — *New Presolving Techniques in the Cardinal Optimizer* (abstract), Mixed Integer Programming Workshop 2024, University of Kentucky — Gerald Gamrath — 2024-06-04 — https://www.mixedinteger.org/2024/ — primary — abstract read; no slides or video posted.

**Primary, co-authored**
- SEA10 — *Experiments with a Generic Dantzig-Wolfe Decomposition for Integer Programs*, SEA 2010, LNCS 6049, pp. 239–252 — G. Gamrath, M. E. Lübbecke — 2010 — DOI 10.1007/978-3-642-13193-6_21 (Crossref); read as preprint https://optimization-online.org/2010/03/2556/ — primary — read in full.
- SC16 — *Tackling Industrial-Scale Supply Chain Problems by Mixed-Integer Programming*, ZIB-Report 16-45; published J. Comput. Math. 37(6):866–888 — G. Gamrath, A. Gleixner, T. Koch, M. Miltenberger, D. Kniasew, D. Schlögel, A. Martin, D. Weninger — report 2016-11-24 (the ZIB member page lists the journal version as Vol. 37, 2019; Crossref's issued date is 2021-07-01; the journal version was not read) — DOI 10.4208/jcm.1905-m2019-0055 (Crossref); read via https://optimization-online.org/2016/11/5741/ — primary — read in full.
- EJCO20 — *An exploratory computational analysis of dual degeneracy in mixed-integer programming*, EURO Journal on Computational Optimization 8:241–261 (CC BY 4.0) — G. Gamrath, T. Berthold, D. Salvagnin — 2020 (received 2019-10-01, accepted 2020-07-10) — DOI 10.1007/s13675-020-00130-z (Crossref) — primary — read pp. 241–245, 259.
- REOPT15 — *Reoptimization Techniques for MIP Solvers*, SEA 2015, LNCS 9125, pp. 181–192 — G. Gamrath, B. Hiller, J. Witzig — 2015 — DOI 10.1007/978-3-319-20086-6_14 (Crossref); read as ZIB-Report 15-24 via https://optimization-online.org/2015/05/4898/ — primary — read abstract, introduction, conclusions.

**Primary, team release reports**
- SCIP32 — *The SCIP Optimization Suite 3.2*, ZIB-Report 15-60 — G. Gamrath and 20 co-authors — 2016 — https://optimization-online.org/2016/03/5360/ — primary (team) — read pp. 6, 17, 24–26.
- SCIP70 — *The SCIP Optimization Suite 7.0*, ZIB-Report 20-10 — G. Gamrath and 27 co-authors — 2020-03 — https://optimization-online.org/2020/03/7705/ — primary (team) — read pp. 1–5, 20–22, 39–40.

**Records, event pages and search runs (consulted for dates and identifiers)**
- ZIBM — ZIB member page with publication list — read 2026-12-05 — https://www.zib.de/members/gamrath — secondary (institutional record).
- ORCID — public works record 0000-0001-6141-5937 (13 works) — read 2026-12-05 — https://pub.orcid.org/v3.0/0000-0001-6141-5937/works — record.
- DBLP — person record 77/8030 (13 records, 2010–2023) via `scripts/dblp_works.py` (SPARQL) — fetched 2026-12-05 — https://dblp.org/pid/77/8030 — record.
- DCITE — DataCite record of PHD20 (abstract, dates, CC BY 4.0) — https://api.datacite.org/dois/10.14279/depositonce-10710 — record.
- XREF — Crossref, Unpaywall and OpenAlex lookups for all DOIs above and below (titles, authors, venues, open-access status) — 2026-12-05 — record.
- EWOP — CMU EWO seminars page (date of EWO15; slide and audio links) — https://egon.cheme.cmu.edu/ewo/seminars.html — record.
- PDBW — PDB18 workshop page (4–5 October 2018, ZIB) — https://pdb18.zib.de/ — record.
- MIPW — MIP Workshop 2024 page (program, speaker list, date of MIP24) — https://www.mixedinteger.org/2024/ — record.
- YTS — YouTube search with `scripts/find_talks.py` (9 queries, 12 candidates, none by him) — 2026-12-05 — search run.

**Identified, not read**
- OR21 — *Introduction to the Cardinal Optimizer*, OR 2021 abstract book — Gerald Gamrath — 2021 — https://liser.elsevierpure.com/files/32971208/OR2021_abstract_book.pdf — primary — not read (host returned a challenge page; title seen only in a search-result summary).
- CPAIOR13 — *Improving Strong Branching by Propagation*, CPAIOR 2013, LNCS 7874, pp. 347–354 — G. Gamrath — 2013 — DOI 10.1007/978-3-642-38171-3_25 — primary — not read (closed).
- OR17 — *Measuring the Impact of Branching Rules for Mixed-Integer Programming*, Operations Research Proceedings 2017, pp. 165–170 — G. Gamrath, C. Schubert — 2018 — DOI 10.1007/978-3-319-89920-6_23 — primary — not read (closed; extended in PHD20 Ch. 2).
- MAGG15 — *Branching on Multi-aggregated Variables*, CPAIOR 2015, LNCS 9075, pp. 141–156 — G. Gamrath, A. Melchiori, T. Berthold, A. Gleixner, D. Salvagnin — 2015 — DOI 10.1007/978-3-319-18008-3_10 — primary — not read (PHD20 Ch. 6 used instead).
- PRES15 — *Progress in presolving for mixed integer programming*, Mathematical Programming Computation 7:367–398 — G. Gamrath, T. Koch, A. Martin, M. Miltenberger, D. Weninger — 2015 — DOI 10.1007/s12532-015-0083-5 — primary — not read (closed).
- SBPH16 — *Structure-Based Primal Heuristics for Mixed Integer Programming*, Optimization in the Real World, pp. 37–53 — G. Gamrath, T. Berthold, S. Heinz, M. Winkler — 2016 — DOI 10.1007/978-4-431-55420-2_3 — primary — not read (closed).
- SDFP19 — *Structure-driven fix-and-propagate heuristics for mixed integer programming*, Mathematical Programming Computation 11:675–702 — G. Gamrath, T. Berthold, S. Heinz, M. Winkler — 2019 — DOI 10.1007/s12532-019-00159-1 — primary — not read (PHD20 Ch. 7 used instead).
- JACK17 — *SCIP-Jack—a solver for STP and variants with parallelization extensions*, Mathematical Programming Computation 9:231–296 — G. Gamrath, T. Koch, S. J. Maher, D. Rehfeldt, Y. Shinano — 2017 — DOI 10.1007/s12532-016-0114-x — primary — not read.
- MIPLIB10 — *MIPLIB 2010*, Mathematical Programming Computation 3:103–163 — T. Koch and 15 co-authors incl. G. Gamrath — 2011 — DOI 10.1007/s12532-011-0025-9 — primary (16 authors) — not read.
- MIPLIB17 — *MIPLIB 2017: data-driven compilation of the 6th mixed-integer programming library*, Mathematical Programming Computation 13:443–490 — A. Gleixner, G. Hendel, G. Gamrath and 13 co-authors — 2021 — DOI 10.1007/s12532-020-00194-3 — primary (16 authors) — not read.
- SCIP80 — *Enabling Research through the SCIP Optimization Suite 8.0*, ACM Transactions on Mathematical Software 49:1–21 — K. Bestuzheva and 34 co-authors incl. G. Gamrath — 2023 — DOI 10.1145/3585516 — primary (team) — not read.
- EWO15-audio — audio recording of EWO15 (MP3, 28.4 MB) — 2015-02-13 — https://egon.cheme.cmu.edu/ewo/audio/EWO_Seminar_02_13_2015.mp3 — primary — not transcribed.
- HPTALKS — talks listed on HP (2010–2019) without linked materials — primary — not found.
- AE14 — *Designing and Engineering the SCIP Optimization Suite*, Summer School on Algorithm Engineering, Bad Herrenalb — G. Gamrath, M. Grötschel — 2014 — no URL found — primary — not found.
