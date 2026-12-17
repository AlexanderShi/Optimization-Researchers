# Method Records
Moved verbatim from SKILL.md (TB); later edits are in the git history.

<a id="method-1"></a>

### Method 1: The do-no-harm default gate *(new)*

**Evidence** ([full evidence](research/09-evidence-ledger.md#method-1)):
- **Team, Gurobi 9.1.** PSD cuts stayed on by default despite five consistent losses alongside 28 consistent wins on the internal nonconvex MIQCP set. Report both counts when arguing for a default. [T005 1:19:09–1:21:12]
- Stated (co-signed): Bixby and Rothberg's remark, that a method should recognise its models and cost little elsewhere, is the Mcf paper's design rule [D011 p. 2]; design for practical instances, safeguard the worst case (SEA 2022 slides 20–21).
- Practice: a matrix detector with a numeric fit, no cuts when the fit is poor, tuning against slowing general MIPs, three numbers reported, `modeltype` detected by default [D011 pp. 11, 19–20, 27–34; R013 pp. 2–4, 28–30]; Gurobi presolve gates [R021 pp. 27–28, 36, 62; D030 pp. 4, 9, 12]; the hybrid branching default [D004 p. 84].
- Say–do: ✅ stated (co-signed) + practised; the detector form from 2009.
- Variants/corrections:
  - ⚠ The thesis sets defaults on a weighted total and accepts per-set losses, with no detector [D004 p. 336; D010 pp. 17, 19–20].
  - ✗ Four Gurobi presolve components stay on at no measured gain, one with more time-outs [R021 pp. 14, 18, 56, 65]; by step 5's threshold (this skill's) that one would be a default-off parameter.
  - ⚠ The looser gate helped only SCIP in the report's study [R013 pp. 27–29]; the journal's two-solver rerun has it worsen CPLEX [D011 pp. 34–37].
  - ⚠ 2022–25 (co-signed): implicit-product cuts split by class, with no detector of the classes where they pay and no stated default [D023 pp. 16, 21–22].



<a id="method-2"></a>

### Method 2: A proxy is not a payoff — split the time, then budget *(new)*

**Evidence** ([full evidence](research/09-evidence-ledger.md#method-2)):
- **Team, Gurobi 10.0.** Before paying for a strong-branching LP, skip symmetric candidates already represented and propagate implied bounds, cliques and SOS. Cheaper probes let the team increase their frequency. The look-ahead count in the talk is illustrative. [T007 12:51–15:28]
- Stated (sole, abstract): "On feasible MIP instances, the number of required branching nodes was reduced by 50% in the geometric mean. However, the total solving time increased by 15%." [R004 p. 2].
- Practice: basic, switching and conflict time per instance with clause counts; the dominant cost (continuing bound-exceeding LPs to optimality for initial conflict sets) and the side cost (switching time growing with the local constraints) named [R004 pp. 11, 15–18]; full strong branching smallest trees and about 100 % slower, local cuts at every node −70 % nodes and +137 % time [D004 pp. 83–84, 129]; Gurobi work limits in touched non-zeros, a capped conflict pool [R021 pp. 49, 64, 66].
- Say–do: ✅ stated + practised.
- Variants/corrections:
  - ✗ A thesis's experiment setting is not the release default: the thesis's conflict runs (propagation only, ≤ 10 per infeasible node, aging) are experiment settings, and SCIP 0.90f ran with conflict analysis off [D004 pp. 192–193, 386; D010 pp. 20–21]; check the release settings before citing a default.
  - ✗ (co-signed) Step 1's abstract rule holds in 2005 [R004 p. 2], not later: the 2008 verdict rests on solved counts (33 against 34) and the time ratios stay in the table [R009 pp. 2, 10].



<a id="method-3"></a>

### Method 3: Nest the incumbents in one parameter family and sweep it *(new)*

**Evidence** ([full evidence](research/09-evidence-ledger.md#method-3)):
- Stated (co-signed): "Note that you can obtain the original Feasibility Pump by choosing α0 = 0." [R006 p. 5]; reliability branching as a generalisation of pseudocost and strong branching (ZR 04-13 abstract; THESIS p. 2).
- Practice: one reliability parameter spans the old rules, the map drawn, the grid run, the knee (8, 4) named, the simplification the result [R002 pp. 8, 11, 13, 17]; the family tied to node-LP iterations, the product score against five weighted-sum weights [D004 pp. 79–83, 85]; the weighted-sum family holds the literature's weights and the product score beats it by 14 % [D010 pp. 16–19].
- Say–do: ✅ for 2002–2009; no evidence link after 2013 (one 2014 variant, D030).
- Variants/corrections:
  - ⚠ The 2002 rule is a bundle evaluated as a whole [R001 pp. 8–10].
  - ⚠ Dynamic reliability already ran in 2004, from about 1 % faster to 14 % slower than (8, 4) [R002 pp. 30–31, 37–40].
  - ⚠ Later studies (co-signed; D029 Shinano first) keep step 2 only, with no sweep or a conservative default [D011 pp. 35–38; D029 p. 21; D023 p. 13].



<a id="method-4"></a>

### Method 4: Knock-out from the default, read in brackets *(deepened; see Misreadings 1–2)*

**Evidence** ([full evidence](research/09-evidence-ledger.md#method-4)):
- Stated (co-signed): "In the discussion below, we will usually use the [10,10k] bracket, because this excludes the relatively uninteresting easy models but is still large enough to draw meaningful conclusions." [D030 p. 11]; sole: +100 % means twice as long when disabled (THESIS p. 2 fn. 1).
- Practice: the thesis protocol, time-outs at the limit with the bias stated [D004 pp. 16, 333, 335–336, 339–340]; master-solve-only switches, small sets refused or rechecked [R021 pp. 5–6, 19, 21, 40, 42]; brackets with all-optimal subsets in two codes [D023 pp. 14–22].
- Say–do: ✅ stated + practised.
- Variants/corrections:
  - ✗ Fix and state the mean before the runs: in Example A.1 one data set reads −27 % by the geometric mean (B better), +6 % and +89 % by the shifted geometric and arithmetic means (B worse) [D004 pp. 335–336].
  - ✗ Seeds: none in his sole-authored studies; co-signed ones use permutations or repeats (Misreading 1) [R015 pp. 13–15; D029 p. 20; D023 p. 14].



<a id="method-5"></a>

### Method 5: Instrument first *(deepened)*

**Evidence** ([full evidence](research/09-evidence-ledger.md#method-5)):
- Stated: two years of coding to get a basis for the actual research; research on branching needs the source of a state-of-the-art solver (THESIS p. ix); co-signed: "Just believing the result of some unknown software without even the possibility to check what actually happened will not qualify for a scientific experiment." [R007 p. 3].
- Practice: SCIP begun in October 2002 with SIP's ideas, the thesis set chosen by a frozen 0.82d and CPLEX 10.0.1 [D004 pp. 20, 333–334]; a feasibility check alone makes a handler correct [R003 p. 9; D010 pp. 7–8]; other solvers choose the 2009 set, disagreeing instances dropped [D010 p. 21].
- Say–do: ✅ stated + practised.
- Variants/corrections:
  - ✗ In 2002 the code under study filtered the test set [R001 p. 10].
  - ⚠ The selector by era: an effort window on a reference solver (2004–05), the code family itself (Gurobi), a selection model (2017), the detector under study (2025) [R003 p. 24; R021 p. 5; D021 pp. 24–36; D023 p. 13].



<a id="method-6"></a>

### Method 6: Import at the data-structure level, let the test decide *(deepened)*

**Evidence** ([full evidence](research/09-evidence-ledger.md#method-6)):
- **Co-signed practice, Gurobi 6.5.** Each thread kept up to 100 conflict constraints in a private pool. When adding one to a full pool, evict the constraint least recently discovered or used to tighten a bound. [R021 pp. 63–64] **Team, 2026 seminar.** A best-bound jump can change which conflicts are useful. Workers keep their conflicts local, avoiding locks on a shared pool. The seminar leaves the cap and eviction rule unspecified. [T001 27:20–30:11]
- Stated: Yakov Novikov explained conflict analysis and two watched literals; within days the watched literals were in the set-covering handler, within three weeks conflict analysis was generalised to MIP (THESIS p. x; INT 2023 30:45–32:18); co-signed: "In our implementation, a restart is performed if at least 5 % of the integer variables have been fixed." [R012 p. 11].
- Practice: bound changes as conflict-graph vertices, infeasible LPs explained along the dual ray [R004 pp. 9–14; D004 pp. 185–192]; restarts kept only after the root, since root fixings trigger more presolving [R012 p. 11]; implied literals carried by existing clique tables [D016].
- Say–do: ✅ stated + practised for 2003–2013. The 2026 account also corroborates the thread-local pools documented in Gurobi 6.5 [R021 pp. 63–64] [T001 27:20–30:11]. Co-signed variants include imports from network design and global optimization, each piece tested alone [D011 pp. 25–28; D023 pp. 15–21].
- Variants/corrections:
  - ⚠ In 2005 general integers stayed out of conflicts and the SAT pieces ran together [R004 pp. 14–15].
  - ⚠ Gurobi 6.5's conflicts are Farkas rows: 5 % against his 12 % in SCIP [R021 pp. 63–64].
  - ⚠ Reversed: MIP warm-start practice taken into an interval-methods code, the one co-signed part a text names as his ("Achterberg's heuristic", DM16) [D026 pp. 6–7].

