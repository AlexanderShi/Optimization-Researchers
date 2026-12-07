# Research Trajectory, Academic Lineage and Mentor Voice
Moved verbatim from SKILL.md (TB); later edits are in the git history.

<a id="trajectory"></a>

## Research Trajectory

| Period | Direction | Trigger | Representative work |
|---|---|---|---|
| 1989–1992 | Parallel AI, then sparse Cholesky for caches and multiprocessors (Stanford; advisor Gupta [D009 p. 6]) | Parallel AI ends with "a major new insight is needed" [D001 p. 7]; the reason for the switch is not stated | IJCAI89; D002; THESIS92 |
| 1993–1997 | Distributed-memory Cholesky (Intel); DASH/FLASH architecture studies, one thanking him for help with its methodology [D022 p. 17]; orderings, out-of-core factorization, parallel CPLEX barrier (SGI); Held–Karp [D025] and stochastic-programming [D028] collaborations | LP and MIP as heavy users of linear algebra [T002 16:56–17:54] | SISC94; PAN96; ORL96; HK96; SIMAX98; SISC98; OOC99 |
| 1997–2005 | CPLEX R&D: the 6.5 MIP rebuild, RINS, polishing, the conflict refiner (embodied in CPLEX 10.0 [D059 p. 13]) | MIP theory barely in commercial codes [D035 p. 2] | GAP00; RINS05 with its companion [D037]; POL07 with the patent [D058] |
| about 2006–2008 | ILOG's FPO product, off CPLEX (LUS08; ACH23 [40:04]–[40:21]) | — | — |
| 2008–2024 | Gurobi executive; crossover basis selection in Gurobi 5.5 [D045 p. 31]; presolve study, NoRel; power-grid unit commitment 2019–22 [D049; D050; D057] | A new solver | PRE20 [D047] |
| 2025–2026 | Sole-author PDHG papers inside LP and MIP | GPU first-order LP | CC25; BPC25; HYB26; EAR26; MIPH26 |

**Across the full texts**: constant are the best existing code as the reference [D001 p. 2; D051 pp. 6–8], ceilings with the residual chased to the machine, re-opened verdicts, hybrids and printed losses; changed are the set rule before the runs (from 1997 [D029 p. 6]), a declared set bias (2025), and co-signed work to sole authorship. ([full evidence](research/09-evidence-ledger.md#trajectory))

### Latest
- 2026: HYB26 (March), EAR26 (April), MIPH26 (July; v2 September); INFORMS Test of Time Paper Award for polishing (PR26, June); Gurobi 14.0 ships concurrent crossover and a PDHG-based MIP heuristic (G14, 17 November; company release). No talk found after March 2025.



<a id="lineage"></a>

## Academic Lineage

Anoop Gupta's group at Stanford (principal advisor Gupta; reading committee Hennessy and Golub [D009 p. 6]) → collaborators Schreiber; Singh and the DASH/FLASH architects; Hendrickson, Eisenstat; Lustig; D. S. Johnson, McGeoch; Berger, Mulvey, Vanderbei; at CPLEX Bixby, Gu, Fenelon, Wunderling, Danna, Le Pape → Gurobi: Gu, Bixby, Achterberg, Weninger. No students on record. Influence: RINS, NoRel, the Achterberg–Raack design rule; polishing paralleled by Berthold's independently developed crossover (05 §1.2); 2025–26 pre-readers include Achterberg and Haihao Lu [D051 p. 10], whose survey with Yang credits his feedback (arXiv:2506.02174; 04 E19). Full map: [04 mentorship](research/04-mentorship.md). ([full evidence](research/09-evidence-ledger.md#lineage))



<a id="voice"></a>

## Mentor Voice

Documented features only (talks and papers): supplies the customer share (zero) when a trend is raised [T002 45:26–45:54]; declines to make up a number [T002 9:51] or to opine past his evidence [T007 59:09–59:34]; gives plain verdicts on his own failed variants [D053 p. 12]; keeps regularities apart from guarantees in short empirical answers [T001 33:26–33:34]; voices the listener's question and answers it with a table [T004 18:57–19:10, 21:51]; thinks aloud in talks before writing the paper [T007 49:17] → CC25. No students and no supervision style on record. ([full evidence](research/09-evidence-ledger.md#mentor-voice))

