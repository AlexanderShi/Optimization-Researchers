# Gerald Gamrath: prior snapshot, written before research

- Researcher: Gerald Gamrath (ORCID 0000-0001-6141-5937; DBLP pid 77/8030)
- Prior snapshot, written before research
- Date: 2026-12-05
- blind: yes (no research notes, skill or file about him seen in this session; unaided memory, no web search)

A record of belief, not a source. Nothing here may be cited.

## 1. Five characteristic practices

1. **Ideas become solver plugins.** Problems come from SCIP's own weak spots; the remedy is built in as a branching rule, presolver, propagator or heuristic and judged by its effect on the whole solver under default settings.
2. **Reuse what the search already computed.** Strong-branching LPs combined with domain propagation, reoptimization that keeps the tree across similar MIPs, branching on variables that presolve multi-aggregated away.
3. **Generic over problem-specific.** Methods must work on any MIP without user code: generic Dantzig-Wolfe reformulation and branch-and-price (GCG), fix-and-propagate heuristics driven by the model's variable-constraint structure.
4. **Careful computational evaluation.** MIPLIB-style test sets, shifted geometric means of time and nodes, subsets of affected or hard instances, attention to performance variability, isolating one component's effect (e.g., branching judged with the optimal value given as cutoff).
5. **Software and shared infrastructure as output.** SCIP Optimization Suite releases and their reports, MIPLIB 2017, the SCIP-Jack Steiner tree solver; results appear first as ZIB-Reports; later transfer to industrial-scale supply-chain models.

## 2. Most sure

1. Long-time SCIP developer at Zuse Institute Berlin.
2. Wrote the first GCG, the generic branch-price-and-cut solver on top of SCIP, as his diploma thesis around 2010 with Marco Lübbecke.
3. His algorithmic papers centre on branching, presolving and primal heuristics, each validated inside SCIP.

## 3. Unsure, or possibly confused

1. His doctorate: I believe TU Berlin around 2020, on predictions and structure exploitation in branch-and-bound, with Thorsten Koch; unverified.
2. Whether he later moved to industry (a ZIB spin-off, perhaps I²DAMO), how much of the SAP supply-chain work was his, and whether he coordinated the SCIP 3.2 and 7.0 releases.
3. Attribution among SCIP colleagues: I may credit him with work by Timo Berthold (heuristics), Jakob Witzig (reoptimization), Gregor Hendel (tree-size estimation), Dieter Weninger (presolving) or Christian Puchert (GCG); I am unsure whether the dual-degeneracy study with Berthold and Salvagnin includes him.

## 4. Common picture

A ZIB SCIP core developer and the original author of GCG who makes branching, presolving and heuristics in a MIP solver faster through generic, carefully benchmarked engineering.
