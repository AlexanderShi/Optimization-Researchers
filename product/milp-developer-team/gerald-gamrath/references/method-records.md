# Method Records
Moved verbatim from SKILL.md (TB); later edits are in the git history.

<a id="method-1"></a>

### Method 1: Fair accounting before belief *(new)*

**Evidence** ([full evidence](research/09-evidence-ledger.md#method-1)):
- Stated (joint with Schubert): "When comparing node numbers between different branching rules, we must only take into account instances solved to optimality within the time limit by all of the rules." [D009 TR p. 4]
- Practice: against pseudocost branching, full strong branching's decisions cut fair nodes by 59 %, its side-effects by a further 84 %; reliability branching has almost five times the raw nodes of full strong branching but only about 34 % more fair nodes [D009 TR pp. 6–7]; on his own 2014 method 25.2 % fewer raw but 14.4 % fewer fair nodes [H012 pp. 69, 78]; printed corrections: the student's weaker baseline [H012 p. 85], a bug that biased earlier cloud results [H012 pp. 129–130].
- The thesis appendix also gives a sharply slower reversal. For neos-551991 the full strong rule goes from 37 reported to 7,029 fair against 3,649 under pseudocosts [H012 p. 268]. Table 2.1 is a separate shifted mean for each measure [H012 pp. 66–67].
- Say–do: ✅ stated + practised 2017–2020 (raw nodes only in his 2012–14 texts [D003 TR pp. 6–7; D004 pp. 9–13]); a SCIP code header still points to the student's numbers ([04 C3](research/04-mentorship.md)); full texts: 8 cards (4 evidence, 4 variants), 7 studies, one a team report.
- Variants/corrections:
  - ⚠ The 7.0 release table also averages nodes over subsets with time-outs; only its both-solved row fits step 1 [H011 pp. 5–6].



<a id="method-2"></a>

### Method 2: A partner's models pick the problem; the remedy stays generic *(overturned)*

**Evidence** ([full evidence](research/09-evidence-ledger.md#method-2)):
- Stated (team texts): "For the MIPLIB instances we obtain a speedup of 20 % on affected instances while not degrading the performance on the remaining problems." [D006] (abstract); real scenarios expose bottlenecks that public sets miss [H009 p. 4] (paraphrase).
- Practice: SAP funded his position [H012 p. 3] and supplied scenario models [H009 p. 4]; the partner's measure, best primal bound at each customer's limit (30–7,200 s), read in quality classes and as primal gap over normalised time [H009 pp. 19, 21, 29]; the project's proxy (binaries with no constraint-derived upper restriction stand for production start-ups) in shift-and-propagate, default in SCIP [H009 p. 13]; presolve: partner set 1,000.8 → 527.0 s; of 168 MMM models the 129 untouched at 346.4 against 346.6 s, the 39 affected 21 % faster (20 % in the published abstract above); restarts off [D006 TR pp. 16, 18, 24]; five releases tracked by the partner's measure [H009 pp. 19–20].
- Say–do: ✅ stated + practised 2010–2016; for COPT stated only (MIP24: instance examples prompted each reduction); full texts: 3 cards, 2 studies.
- Variants/corrections:
  - ⚠ The guard outside a partner: two 2015 start heuristics cost 0.30 % of presolve-plus-root time on unaffected models [H004 TR pp. 13–14].
  - ⚠ MIPLIB 2017 (committee work) keeps the general benchmark apart from application classes [D012 pp. 2–3].



<a id="method-3"></a>

### Method 3: Show the ceiling with the full-cost version, then cut it to the affordable part *(new)*

**Evidence** ([full evidence](research/09-evidence-ledger.md#method-3)):
- Stated (thesis): node counts measure a rule's potential even with a first prototype that need not be efficient (PHD20 p. 49); full lookahead is computationally prohibitive [H012 p. 126] (paraphrase).
- Practice: full lookahead with the extended product score, in the sandbox (SCIP 6.0) on the 65 MMMC instances with branching that every compared rule solved within 2 h, 52.6 % fewer raw and 40.2 % fewer fair nodes than full strong branching, at 348.0 against 59.0 s [H012 pp. 103–105]; its cost cut by a strong-branching shortlist [H008 p. 17] and reuse within a call (5.5 % less time), while a candidate filter raised fair nodes 13.4 % [H012 pp. 107–109, 113–114]; in 7.0 cached grandchildren and reliable pseudocosts [H011 p. 21]; under default settings, against full strong branching, the abbreviated rule trades time for smaller trees and its pseudocost variant saves both (PHD20 p. 223; figures in the lookahead anatomy); clouds (joint): at medium detail, OBBT-style intervals at 125 LPs per call for a 26.2 % candidate reduction against random sampling at 3.9 LPs for 24.2 % [H010 p. 30], the fuller tightening dropped because "a reduced domain alone provides no benefit to the cloud sampling procedure." [H010 p. 29]; for hybrid branching only cheap basis statistics enter the default rule [H010 pp. 34–36].
- Say–do: ✅ stated + practised 2017–2020; both lines joint (with Schubert; with Berthold and Salvagnin) [H008 p. 37; H012 pp. 85, 129–130]; full texts: 6 cards, 2 lines.
- Variants/corrections:
  - ⚠ Effort tiers without a full-cost ceiling: presolving levels escalate only when the yield falls short [H005 pp. 6, 26] (Hh2).



<a id="method-4"></a>

### Method 4: Default by evidence, option by niche *(deepened)*

**Evidence** ([full evidence](research/09-evidence-ledger.md#method-4)):
- Stated (joint, with four co-authors): "We see our results for general MIPs as an important negative result" [D005 p. 13], for a rule then shipped for the classes where it pays [H005 p. 10; H012 p. 194].
- Practice: "Therefore, the new method is used by default in SCIP 3.1." [D004 p. 14], after 4 % less time under the default hybrid rule [D004 pp. 12–13]; multi-aggregated branching, against the full strong branching it extends (not against the default hybrid rule): a scheduling win and a general-MIP time loss (figures in its anatomy) [D005 pp. 8–9, 11–12]; his 4.0 code: cycle detection ships off (only redundant bounds on standard sets), Locks ships on (72 against 70 solved, 3.7 % faster) [H006 pp. 9, 25–26, 74]; his 5.0 code: the clique-table analysis and the reworked start heuristics default, the latter with mean time flat but four more solves and 11 % less time to the first solution [H007 pp. 10, 22, 37]; degeneracy-aware hybrid branching (the joint method, his implementation) on below the root, the root kept for its restart-triggering bound changes [H011 pp. 18, 40].
- Say–do: ✅ stated + practised 2010–2020; full texts: 12 cards (7 evidence, 5 variants), 8 studies, one a team line (PaPILO).
- Variants/corrections:
  - ✗ Correction: on the same 521 affected of 1,693 pairs the degeneracy-aware rule saves 19.4 % in the 2019 report (stated there as a 24.1 % speedup) [H010 pp. 36–37] and 15.3 % in the thesis [H012 p. 173]; the 7.0 report's 18.6 % speedup comes from integration-time runs without times, so its relation to these pairs is unconfirmed [H011 p. 18].



<a id="method-5"></a>

### Method 5: Isolate first, then integrate *(deepened)*

**Evidence** ([full evidence](research/09-evidence-ledger.md#method-5)):
- Stated: "First, we measured the success in its immediate task." [H012 p. 230]
- Practice: 2010: root-only Farkas and reduced-cost pricing timed apart from unrelated work, then selected variants retested on the full tree, where some change rank [H001 pp. 66, 71, 115–123]; 2012–14: shadow calls, the propagated variant run after each standard call on the same variable and recorded only, instances with fewer than ten calls dropped [D003 TR p. 5; D004 p. 5], then sandbox, default full strong and default hybrid runs [D004 pp. 9–13]; 2015: on general MIPs with multi-aggregations nodes fall 13 % in the pure environment and rise 6 % in the default one [D005 pp. 9–10, 12]; 2017–19: "all variants were run one after the other, without applying primal solutions found by one of the variants during the process." [D010 p. 18]; the expensive intervals computed in both arms [H010 p. 16].
- Say–do: ✅ stated + practised 2010–2020; the sandbox's switched-off components changed between studies (cutting planes too in 2012 [D003 TR p. 5], conflicts from strong-branching children in 2017 [D009 TR pp. 5–6]); full texts: 13 cards (8 evidence, 5 variants), 10 studies, four of them team lines.



<a id="method-6"></a>

### Method 6: Wire in what the solver already knows *(deepened)*

**Evidence** ([full evidence](research/09-evidence-ledger.md#method-6)):
- Stated: "The only difference to “standard” strong branching is that domain propagation is performed before solving the LP." [D003 TR p. 4]
- Practice: the mismatch first: on aflow30a almost half of 87 nodes beat the predicted bound although every trial LP was solved to optimality [D004 p. 3]; rerun with propagation, wrong predictions fall from 47 % to 17 % of the nodes, while propagation costs under 5 % of trial time in the shadow calls [D004 p. 6]; by-products: tighter parent bounds on 94 of 147 instances, incumbents from rounded trial LPs on 19, the up child first because about 69 % of infeasible children were up children [D004 pp. 8, 12–13]; presolve's stored multi-aggregations as candidates [D005 pp. 5–8]; clique table, variable-bound graph and locks choose fixing order and direction [D010 pp. 5–6, 16–17, 21]; the premise tested before the rule: 385 of 440 final root LPs dual degenerate [H010 p. 7].
- Say–do: ✅ stated + practised 2010–2020; full texts: 16 cards (13 evidence, 3 variants), 10 studies, two of them team lines.

