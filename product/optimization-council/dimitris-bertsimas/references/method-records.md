# Method Records
Moved verbatim from SKILL.md (TB); later edits are in the git history.

<a id="method-1"></a>

### Method 1: Formulation first, kept in the solver class {SD CP RO ML DA; LO and IO as engines}

**Evidence** (full evidence: references/research/09-evidence-ledger.md#method-1):
- Stated: "The theme in the paper is the thesis that better formulations lead to deeper understanding and better solution methods." (sole author) [S185 p. 1].
- Textbooks (stated jointly; no say–do count): formulate first (1997) [B001 p. 1]; strong formulations and duality (2005) [B006 p. 1]; the model before the spreadsheet (2004) [B014 p. 1].
- Practice: all five steps in one text [S185 pp. 1–3, 9–12, 21–25, 49–50]; moment bounds as SDPs, boundary printed [S018 pp. 5–6, 16–17]; the robust LP stays an LP [S001 pp. 3–4, 10].
- Say–do: ✅ stated (sole-author texts 1994–1995 [S580 pp. 5, 10; S185 p. 1]; C1) + practised 1988–2026; full texts: 346 linked works, 5 contradicting.
- ⚠ SD 1988–1993: the kept class is an analysable distribution or queue class [S239 pp. 1–2, 8, 12; S032 pp. 7–9].
- ⚠ Class left → his group builds the algorithm (outer approximation, custom branch-and-bound) [S105 pp. 7–9; S184 pp. 8–18] (C5).
- ✗ Outside it: some 2025–26 foundation-model papers [S426 pp. 4, 6; S474 pp. 2, 4, 8].


<a id="method-2"></a>

### Method 2: Quantified "why now" {IO ML; returns in SD HS RO}

**Evidence** (full evidence: references/research/09-evidence-ledger.md#method-2):
- Stated: "The belief that MIO approaches to problems in statistics are not practically relevant was formed in the 1970s and 1980s and it was at the time justified." [S010 p. 8; S105 p. 7]; jointly, the 2019 book's principles: practical tractability, NP-hardness as an opportunity [B009 p. 1].
- Practice: the figure rebuilt per flagship: 200 billion in arXiv v1 of best subset [S010 pp. 7–8], about 450 billion [S081 p. 4], 800 billion for trees [S011 pp. 5–6]; a belief refuted by solve times at n and p in the 100,000s [S061 pp. 2, 4, 13].
- Say–do: ✅ steps 1, 2, 4–6; ⚠ step 3 is this skill's rule, practised only in the 2014–2017 statistics flagships (C6); full texts: 94 linked works, 2 contradicting.
- ⚠ In about half the linked works [08 §3] the why-now is a named tool or data change, without a figure [S056 p. 3]; later papers repeat or borrow the figure [S480 pp. 7, 9].
- ⚠ His 1995 survey accepted hardness as the limit of exact work and answered it with relaxations and bounds [S185 pp. 49–50].


<a id="method-3"></a>

### Method 3: The price of X {RO AP ML IO; SD precursor from 1988}

**Evidence** (full evidence: references/research/09-evidence-ledger.md#method-3):
- Stated: "It is our belief that the “price” of fairness is effectively inescapable if the allocations prescribed by a given scheme are to be ethically acceptable and implementable." [S012 p. 14]; the 2004 abstract [02 G4].
- Practice: one knob per constraint, solution-independent bounds, the class kept, the PILOT4 bad case printed [S001 pp. 3–5, 9–16]; price-of-fairness bounds uniform over compact convex utility sets [S012 pp. 7, 11–14]; community satisfaction priced in buses and dollars [S262 pp. 10–11].
- Say–do: ✅ stated jointly (2004, 2011) + practised with one knob from 1990 [S597 pp. 36–38]; full texts: 205 linked works, none contradicting.
- ⚠ Precursor, 1988–1993: the price of simplicity, with no decision-maker's knob or violation bound; the thesis prices robustness in lost tractability [S048 pp. 12–13, 29, 40–44; S102 pp. 2, 14–18].
- ✗ Knobs set from data *later* → from moments in 2006 [S014 pp. 10–12]; sets from samples and the decision-maker's risk measure in 2009 [S024 pp. 3, 5]; hand-set knobs persist (C7).
- ⚠ The price of interpretability is usually one or two numbers [08 §3], with no curve or bound [S190 pp. 4, 7–8].


<a id="method-4"></a>

### Method 4: Warm start, exact solve, honest certificate, duel the incumbent {IO ML; HS as components}

**Evidence** (full evidence: references/research/09-evidence-ledger.md#method-4):
- Stated: "However, by design, the MIO approach maintains a suboptimality gap throughout computation and can therefore be terminated, before optimality is certified, with a certificate of suboptimality." [S225 p. 31].
- Practice: a 50-start warm start, a stated 500 s limit, gap curves and losing regimes printed [S010 pp. 27–40]; CART as warm start and opponent at matched depth on 53 data sets [S011 pp. 14–15, 26–36]; one stack, one machine, one limit for every method [S317 pp. 13–24, 39–43, 49].
- Say–do: ✅ protocol in his MIO methods papers; ⚠ the certificate is dropped at scale and in applied papers (Tension T1); full texts: 287 linked works, 24 contradicting.
- ✗ "Critic-informed checks, not his practice" → equal time is the yardstick of the 1992 review, for others' experiments [B020 p. 9; S005 pp. 3–4]; his own matched duels from 2002 [S070 pp. 9–15]; the critics' SNR grid adopted in 2020 [S095 pp. 3, 10, 21, 23] (C8).
- ✗ The certificate gap predates OCT (2004) [S031 p. 26]; applied trees are called optimal with no solver, gap or limit [S094 pp. 5, 9] (C9).
- ⚠ Scope: MIO-for-ML methods papers; clinical collaborations usually use tuned off-the-shelf ensembles [08 §3; S054 pp. 2, 4].


<a id="method-5"></a>

### Method 5: Judge by the decision, against the owner's current rule {DA AP; ML RO}

**Evidence** (full evidence: references/research/09-evidence-ledger.md#method-5):
- Stated: "what truly matters is the performance of the prescription in the problem" [S008 p. 29]; the 2019 book's sixth principle, prescription over prediction [B009 p. 1].
- Practice: practitioners' equal-split rule as baseline, cents per share as metric [S009 pp. 3–4, 13–25]; ISO New England staff supplying system, data and reserve practice, its own 6.14 h against 1.65 h printed [S006 pp. 1, 5–9]; length of stay compared, descriptively, after a staggered roll-out [S617 arXiv pp. 11–14, 22–25].
- Say–do: ✅ in OR, analytics and deployment papers; ⚠ narrowed (C11); full texts: 233 linked works, 15 contradicting.
- ✗ Fourteen prediction papers of 2014–2026, twelve clinical [08 §3], score predictions with no decision or current-rule baseline [S557 pp. 4, 8, 13]; a vaccine-site plan's headline gain is against its weakest constructed rule [S083 pp. 1, 17–18, 23].
- ⚠ Adoption designed in: the owner's inputs, format and standard kept [S114 pp. 4–5, 11–12].


<a id="method-6"></a>

### Method 6: Run research as programmes: impact gate → cohort → course → book → company {ALL}

**Evidence** (full evidence: references/research/09-evidence-ledger.md#method-6):
- Stated: the impact test, 11 statements on 5 occasions 2014–2026 (homepage essay; oral history pp. 6–7); courses become books; companies for scale, hedged in 2014 [02 T1, R1, R4, O8, C9].
- Practice: the thesis problem class came from his adviser's group [S048 pp. 18, 71, 125]; a cohort consolidated in a sole-author survey with open problems [S185 pp. 1, 4, 46, 48–49, 51]; an organ-allocation programme over successive theses [S476 pp. 1–2]; books with former students and colleagues, 2019–2025 [01 §1.9]; the 1997 text was developed while teaching an MIT graduate course [B001 p. 1]; publisher pages name MIT classes that use the 2004, 2005 and 2016 texts [B014 p. 1; B006 p. 1; B017 p. 1]; the 2019–2025 pages name none [B009 p. 1; B011 p. 1; B013 p. 1; B019 pp. 1–2]; Interpretable AI 2018.
- Say–do: ✅ for steps 2–5; ⚠ step 1 stated only: the pre-start test cannot be seen in papers, though students restate it [04 B.2, B.5]; full texts: 194 linked works, none contradicting.
- ⚠ The company before the paper [S050 pp. 1, 10]; teachability only after the fact [inferred]: textbooks said to ignore a bound [S018 pp. 4, 23].
- ⚠ Carriers the steps omit: the LO book's errata sheet by printing, last updated 2021 (at least six printings) [B003 p. 1]; RO taught in his graduate methods course 15.093J by 2009 [B021 pp. 1–2].


<a id="method-7"></a>

### Method 7: Bound before policy {SD IO CP RO; LO as engine}

**Evidence** (full evidence: references/research/09-evidence-ledger.md#method-7):
- Stated: "Furthermore, the quality of proposed heuristics is usually assessed by comparing their empirical performance with that of alternative heuristics, which gives little information about their degree of suboptimality." [S051 p. 1]; heuristic–relaxation gaps named as the next step (sole author) [S185 pp. 1–2, 51].
- Practice: bounds over all policies, then constant-factor routing policies [S016 pp. 3, 5–11]; policies read off achievable-region relaxations [S185 pp. 22–25, 29–32]; a primal–dual index policy with a suboptimality bound [S051 pp. 5–11].
- Say–do: ✅ stated (sole author 1994–1995; jointly 1994, 2000) + practised: 79 works 1988–2026, 45 of them 1988–2002; no card links it by name, so contradictions were not searched.
- ⚠ Steps skipped: Whittle's index, the named incumbent, is not graded [S051 pp. 3, 10]; no network policy is read off the bound [S072 pp. 27–30].
- ⚠ Exclusive only as a cross-domain loop [inferred]; the bound is often an asymptotic regime in 1988–2002 [08 §4; S130 pp. 4, 13, 22], the price of a policy class from 2010 [S134 pp. 6, 12–18; S176 pp. 13–14].
