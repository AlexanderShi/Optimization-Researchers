# Paying for a disjunctive separator

**Intent** Find the actual unit of cut work, the point at which a local improvement can disappear, and the smallest diagnostic for that loss.

**Dimensions** D1–D8. D3 is the model and eligible domain, D4 the solver procedure and validity argument, D5 the experiment with costs and exceptions. Transfer lines are engineering inferences.

**Roles** Core, targeted reading. R001 is the 1997 solo report. D008 TR is the revised April 2000 manuscript. D009 is the 2003 journal article. These are related works, not three independent replications.

**Pagination** R001 and D008 TR use the printed page ends 1–24 and 1–34 in the open CiteSeerX text. D009 file page 1 corresponds to printed 221 and file page 25 to printed 245 in the author's public upload. The text layer has damaged mathematics. Only the readable passages indicated below support claims. No unread derivation is certified.

<a id="r001"></a>

### R001 · Enhancements of Lift-and-Project Cuts

**Source** Michael Perregaard, sole author, manuscript dated 12 December 1997. [Public text](https://citeseerx.ist.psu.edu/document?doi=ac09c9e6035a53969d3d3c3bc7070910bde68c0e&repid=rep1&type=pdf#page=1). **Read level** partial, pp. 1, 4–7, 9–12, 14–24, selected passages and tables.

**Contribution** In a controlled separator swap, recovering many more rows can lower the final LP bound and reduce nodes without saving time.

- **D1** Obtaining the first deep cut from a disjunction already costs an LP. Can a set produced for the same disjunction amortize that cost (p. 1)?
  - Transfer: Start a cost log before the first cut, then record the marginal cost of each extra round.
- **D2** Follow adjacent bases in the cut generating LP (CGLP), or repeatedly separate a working relaxation whose minimizer moves. The first exploits a tight face. The second changes the target after adding a violated cut (pp. 9–11).
  - Transfer: Record both the basis space traversed and whether the point being separated changes.
- **D3** The reduced-space experiment uses a mixed binary model, valid source rows and lifting back to the original coordinates (pp. 4–7). Bounding the cut RHS alone can leave the separation problem unbounded. Normalization 4 controls the nonnegative multipliers together (p. 6). For the experiment rank fractional binaries by min(x, 1−x), partition into groups of one to three and solve the 2^|J| possible bound patterns on the same LP with reoptimization (pp. 12, 14).
  - Transfer: Distinguish original bounds from branch fixings, plus the outer iteration cap from every individual LP limit.
- **D4** In the pivot procedure use depth-first traversal of productive columns, undo each pivot on return, and account for degeneracy and different solutions mapping to a proportional cut (pp. 9–10, 14). In the iterative procedure minimize α·x−β in the CGLP at the new LP point, append the separating inequality, reoptimize and repeat (pp. 10–11). It stops when the CGLP yields no further violated cut or the working LP is infeasible (p. 11). Dominance by combinations was checked before lifting. The author suggests a subspace dominance relation can disappear on lifting (pp. 14–15). Alternative starts blend the original point with term optima and can return the same cut. The parallelism screen uses an angle near 5.7 degrees, but the inequality glyph is damaged (pp. 15–17). Compare S1, using the LP point and a best disjunctive optimum, with S2, taking account of all the term optima, and the full space. This comparison uses a single CGLP on the most fractional binaries and drops cuts with basic slack at the end (pp. 17–18). Its results led the author to use S2 in the later tests and to set a five-iteration limit there. By his account the iterations required were almost always fewer than five, and the limit is there to avoid special instances with slow convergence (p. 18). The comparison itself had no such limit, as its counts show. One cut is added per iteration (p. 11), and with three binaries Table 5 lists up to six in S1 and seven in S2 (p. 18). A common minimal subspace avoids repeated setup. Limiting rows to those tight at a reference LP or disjunctive optimum while retaining bounds is a separate restriction (pp. 18–21).
  - Transfer: Preserve discarded candidate IDs and rerun the filter on the final lifted coefficients before blaming the separator.
- **D5** Only the separator changed in MIPO 0.91 on an HP Apollo 720. The exploratory preprocessed MIPLIB runs used 1,000 seconds, separation once per eight nodes, up to 40 most fractional binaries and strengthening unless stated otherwise (p. 12). Table 2, one binary, depth 0 to 1, shows BM23 going from 6 to 142 cuts found and 21.11 to 21.04 in lower bound. FXCH3 goes from 17 to 85 and 156.78 to 156.36 (pp. 14–15). Table 5, two binaries on FXCH3, gives S1 41 variables and 63%, S2 49 and 98%, full 282 and 100% of the LP-to-disjunction gap. This denominator differs from a global integer gap (pp. 17–18). The experiments distinguish a 5,000-iteration inner CGLP limit, five outer iterations and numerical failures (pp. 18–20). Table 10 uses 2,000 seconds, one binary, normalization 4 and the same one-in-eight frequency. Compare the common one-iteration baseline against common five, separate iterative five, multistart depth-one pivots and plain branch-and-bound. P0201 baseline 445 nodes in 283.86 seconds, separate iterative 191 in 625.34, pivot 265 in 278.87. P0291 baseline 73 in 8.57, pivot 39 in 14.01. P2756 baseline 581 in 1,712.68, common five 551 in 1,839.40, two alternative runs unfinished. TSP43 baseline 565 in 657.67, common five 105 in 132.98. Parentheses indicate bounds and the table marks inner limits, instability and nontermination separately (pp. 21–22).
  - Transfer: Keep an instance-level counterexample for every aggregate recommendation.
- **D6** The comparator is the original single-round lift-and-project approach implemented through the common subspace. Plain tree search answers a second question about the whole cutting component (pp. 21–22).
  - Transfer: Include both an incumbent implementation and an off switch in the baseline design.
- **D7** The discussion explains the disappointing return through cut handling and where the experiment spent its pivot work. The code used an LP solver to perform the pivots (pp. 23–24).
  - Transfer: Describe an implementation artifact that might change the result before promoting a mathematical conclusion.
- **D8** The pivot approach produced roughly five times as many rows as the iterative alternative, with corresponding management cost. Computing depth-one rows directly and changing frequency or search depth are proposals for a new experiment (pp. 23–24).
  - Transfer: Make a direct depth-one implementation compete with the same accepted rows and measure end-to-end time.

**Method links** Method 1 evidence (pp. 14–18), Method 2 evidence (pp. 21–24), Method 3 evidence (pp. 14, 17–21).

**Quote** “it is not worth the extra effort” (p. 23).

<a id="d008"></a>

### D008 · Lift-and-project for Mixed 0-1 programming: recent progress

**Source** Egon Balas and Michael Perregaard. [Journal record, 2002](https://doi.org/10.1016/S0166-218X(01)00340-7). **Read level** partial. D008 TR in this skill means the [April 2000 revision](https://citeseerx.ist.psu.edu/document?doi=6501b6ca2d455de86fb2c51a33b6b1b0d03606a1&repid=rep1&type=pdf#page=1) of the September 1999 Carnegie Mellon manuscript. Selected pp. 14–20, 23–27, 30–32. Credit for the older MIPO routine stays with the earlier work surveyed.

**Contribution** A tableau seed reduces the multiplier search, while adjacent LP solutions change the separator objective to obtain additional rows.

- **D1** Having a cut generator leaves two expensive choices. How much of its LP must be solved, and how to extract several useful cuts per split (TR pp. 23–27)?
  - Transfer: Treat reducing the first LP and changing the objective for a second row as distinct switches.
- **D2** Build a starting solution from a fractional tableau row. Price the two multiplier families and restrict the nonbasic candidates. To diversify, move to an adjacent original LP point and solve a new separation objective (TR pp. 23–27).
  - Transfer: Count restricted columns, objective changes, and delivered rows independently.
- **D3** With Ax ≥ b, nonnegative variables and fractional binary x_j use x_j ≤ 0 or x_j ≥ 1. In the shortened model choose nonnegative u,v,u₀,v₀, sum all these multipliers to one in normalization (iii), set β = ub = vb + v₀ and minimize α·x̄−β. Use α_h = max(u a_h, v a_h) for h ≠ j and α_j = max(u a_j−u₀, v a_j+v₀), with a_h the h-th column. A restriction keeps fractional binaries and positive continuous coordinates. Lifting an omitted zero coordinate uses the same maximum. That guarantee does not imply equality to a full-space optimum. Bounding the RHS alone can fail. A bounded objective for nonnegative x̄ gives no automatic facet guarantee (TR pp. 14–17, 19–20).
  - Transfer: Store the exact normalization with the objective and both term certificates.
- **D4** Restore the original domain when lifting. To strengthen an eligible other binary h, let m = (v a_h−u a_h)/(u₀+v₀) with positive denominator. Use min(u a_h+u₀ ceil(m), v a_h−v₀ floor(m)) in this convention (TR pp. 16–17, cross-check D009 pp. 4–5). The earlier MIPO loop restores a node LP, brings back tight or violated pooled rows, reoptimizes, then decides whether to separate. After the root it spaces rounds according to average depth, often eight. Filter angles on lifted, strengthened rows, reoptimize and branch. Repeated cutting can flatten progress or introduce numerical trouble (TR pp. 18–19). In the reduced CGLP derivation, start with a tableau of basic structural variables and nonbasic surpluses after suppressing nonbasic structural variables and nonbinding basic surpluses. For split RHS f, equation (7) sets u₀ = 1−f and v₀ = f before scaling. These two sum to one but all multipliers need not. Keep basic columns and screen nonbasic u_i,v_i by negative reduced cost (TR pp. 23–26). Zero reduced costs may lead through severe degeneracy. Forcing a multiplier to zero made little progress. The alternative varies the original LP point by one pivot (TR pp. 26–27).
  - Transfer: Compare a seeded full model against the screened version with identical original columns, bounds and split.
- **D5** Table 2, 13 hard preprocessed MIPLIB instances, one CGLP per fractional binary, normalization (iii) and no variable-subspace reduction. On p2756 the full and reduced LPs average 1,984 and 313.4 columns, 5.39 and 0.08 pivots, with the same resulting bound 2,880. Bounds differ on p0548 (5,713 to 5,709) and mod010 (6,533 to 6,543). No timing ratio follows (TR pp. 30–31). Table 3 uses the MIPO comparison at matched frequency, single target versus q+1 targets with q capped at half the basic count. Of seven longer cases, five are faster. CPU seconds go from 413 to 113 on c-fat-200-1, from 2,358 to 1,751 on san200-0.9-3 despite 495 to 609 nodes, and from 1,335 to 1,789 on stein45. The 10teams baseline took 1,490 seconds and its alternative reached a time or memory limit (TR pp. 30–32).
  - Transfer: Separate a bound comparison from a tree timing comparison. Preserve exhausted resources as censored outcomes.
- **D6** The survey separates the earlier MIPO integration from additional attempts to reduce the LP and to diversify cuts. A failed search among alternate optima motivates the latter (TR pp. 18–19, 26–27).
  - Transfer: Identify the failed mechanism before explaining a replacement.
- **D7** Nearly equal overall quality is reported alongside nonidentical per-instance bounds (TR pp. 30–31).
  - Transfer: State the resolution of the equality claim and give the worst visible exception.
- **D8** The reduced search is heuristic. The extra-target table contains gains and a limit hit, and the paper supplies no portable frequency rule (TR pp. 25–27, 30–32).
  - Transfer: Reject an unpriced extension from one split or one historical solver to a default.

**Method links** Method 1 evidence (TR pp. 23–26, 30–31), Method 2 evidence (TR pp. 30–32).

**Quote** “These coeﬃcients always yield a valid lifted inequality” (p. 16).

<a id="d009"></a>

### D009 · A precise correspondence between lift-and-project cuts, simple disjunctive cuts, and mixed integer Gomory cuts for 0-1 programming

**Source** Egon Balas and Michael Perregaard. [Mathematical Programming 94, 221–245, 2003](https://doi.org/10.1007/S10107-002-0317-Y). [Public author upload](https://www.researchgate.net/publication/220588838_A_precise_correspondence_between_lift-and-project_cuts_simple_disjunctive_cuts_and_mixed_integer_gomory_cuts_for_0-1_programming). **Read level** partial, selected pp. 2–9, 16, 18–25. Page references count from the first article page.

**Contribution** The normalized split separation LP can be explored through original tableau pivots, but fewer pivots can still cost more seconds.

- **D1** A first mixed-integer Gomory row is cheap. Is it a starting point for a better cut from the corresponding disjunction (pp. 2–5)?
  - Transfer: Match the same row, split, target and normalization before comparing algorithms.
- **D2** Represent a basic normalized CGLP solution by a tableau and a sign partition of the nonbasics. Use the latter representation to compute reduced costs and price candidate pivots without assembling the whole CGLP (pp. 5–9, 16, 18–20).
  - Transfer: Write the map in both directions and list where several representations produce the same row.
- **D3** The base form uses Ax ≥ b, x ≥ 0 including binary upper bounds. With basic binary k and row x_k + Σ a_kj s_j = f, 0 < f < 1, s_j ≥ 0 covering nonbasic structural variables and slacks, take π_j = max((1−f)a_kj, −f a_kj), RHS f(1−f). For another eligible binary use r = a_kj−floor(a_kj) and min((1−f)r, f(1−r)) instead. Equation (10) includes the identity-row multipliers in the normalization, unlike the shortened presentation (pp. 2–5). Theorems 4A and 4B concern nonsingular tableau bases, the fractional split, and the associated CGLP bases with basic α,β and positive split multipliers. A zero coefficient can change the basis choice without changing the row (pp. 5–9).
  - Transfer: Exercise a negative fractional coefficient, an exact zero and a continuous column in the same test.
- **D4** At each basis use its current nonbasic set J and the fixed original LP optimum (x̄,s̄) expressed in those coordinates. Let f = a_k0. For a row i ≠ k, put negative a_kj in M1, positive in M2. Assign a zero to M1 if a_ij > 0 for the u price, or if a_ij < 0 for the v price, otherwise M2. With d = Σ_M2 a_ij−Σ_M1 a_ij and σ = (Σ_M2 a_kj s̄_j−f(1−x̄_k))/(1+Σ_J |a_kj|), equation (25) gives r_u = σ(d−1)−Σ_M2 a_ij s̄_j+a_i0(1−x̄_k) and r_v = σ(−d−1)−Σ_M1 a_ij s̄_j+a_i0 x̄_k, with the appropriate partition for each (pp. 16, 20). Choose a row with a negative price. For each nonzero a_iℓ consider γ = −a_kℓ/a_iℓ with positive or negative sign and 0 < f′ = f+γa_i0 < 1. In the composite row the entering coefficient vanishes, the departing variable i has coefficient γ, and J has a_kj+γa_ij. Score the simple unstrengthened cut at (x̄_i,s̄_J) with its signed margin divided by 1+|γ|+Σ_J |a_kj+γa_ij|. The most negative of the two sign searches wins, then pivot and reprice. The working basis may lose LP feasibility (pp. 18–21). Step 5 assigns different powers of a small ε to zero entries, retries and removes perturbations before generating a cut. The implementation omits this slow step. Passing the tried partitions alone cannot certify global optimality (pp. 20–21).
  - Transfer: Retain the original point independently of the moving tableau. Use the normalized margin to replay one pivot before adding strengthening.
- **D5** Table 1 uses 20 selected MIPLIB cases screened for individual CGLPs solvable within 2,000 iterations. This was a selection rule. One root round per fractional binary compared custom C implicit pivots and equivalently seeded explicit CGLPs with CPLEX 6.5 preprocessing and LP solves on a Sun Ultra 60, 360 MHz UltraSPARC-II and 512 MB. The reported average pivot advantage was about seven to eightfold. On p2756 with 63 cuts, implicit versus explicit yielded 55 versus 12,231 pivots, 1.96 versus 60.55 seconds, bounds 2,933.11 versus 2,915.78. On genova6xs the figures were 4,621 versus 37,794, 152.04 versus 87.05 and 10,220 for both. On stein45 they were 830 versus 4,783, 3.88 versus 1.48 and 18.83 versus 18.99. Seven cases favored each method on bound (pp. 21–23). The altered stein15 objective Σ j x_j breaks symmetry, LP 35 and integer optimum 45. In round one the five initial mixed-integer Gomory cuts reach 39, five improved rows reach 41.41, and all 17 initial and intermediate rows give the same solution as the final five. After ten rounds the bounds are 42.73 and 44.85 (pp. 23–25).
  - Transfer: Pair original and improved rows at the same point, then measure the solver with only final rows and with every intermediate one.
- **D6** The equivalence connects three named families within this binary split formulation. It does not license a general multi-term claim (pp. 2–9).
  - Transfer: Keep the eligibility statement attached to a theorem when turning it into a separator.
- **D7** A small, deliberately modified instance follows the wider comparison and makes an otherwise hidden cost question testable (pp. 21–25).
  - Transfer: Publish any objective change with the instance ID and give both initial and final sets.
- **D8** The measured root results leave the net cost in a full tree open. Omitting the perturbation also narrows the optimization claim (pp. 20–25).
  - Transfer: Reserve an end-to-end decision for a separate tree experiment.

**Method links** Method 1 evidence (pp. 3–9, 16, 18–23), Method 2 variant (pp. 21–25).

**Quote** “in practice we run it without step 5” (p. 21).
