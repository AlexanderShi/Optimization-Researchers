# What the papers ask a solver developer to measure

These are paraphrases of the public texts. They document methodological choices in solver studies. No personal mentoring advice is inferred.

## Objective of the component

An embedded search can be attractive despite failing on examples a slower method could solve. Berthold and Hendel deliberately allow this trade in their propagation design [R002 p. 4]. The thesis defines a satisfactory embedded RENS result in terms of primal progress with no overall deterioration and separates three experiments [H002 pp. 113–116]. Carry this into a patch review by specifying a primary service horizon and a separate proof regression bound before profiling.

## What counts as success

First time, one target time and proof time answer different questions [R003 pp. 3–5]. Track the old gap up to each event and the final tail. Distinguish no feasible solution, a low-quality early point and a high-quality late point. The study reports both mean area and proof consequences of disabling heuristics [R003 pp. 6–8]. Its virtual envelope is an evaluation bound, unavailable to a scheduler that must act without hindsight.

## What could overturn a performance claim

The numerical study gives a specific counterexample to speed as a training label. Finding the correct incumbent early can coexist with an invalid early closure of the gap [D001 p. 3]. The authors retain the problem-level inconsistency counts and withhold a time comparison on the challenging set [D001 pp. 6–7]. This is stronger evidence for a stop rule than a generic appeal to robustness.

## Limits of attribution

A joint benchmark paper supplies the authors’ stated rationale. The solo thesis supports individual interpretations of the same material [H002 pp. 41, 51]. Repeated publication does not give additional independent experiments.

## Sources

[R002](https://webdoc.sub.gwdg.de/ebook/serien/ah/ZIB/ZR-13-03.pdf) · [H002](https://www.zib.de/userpage/berthold/Berthold2014.pdf) · [R003](https://webdoc.sub.gwdg.de/ebook/serien/ah/ZIB/ZR-13-17.pdf) · [D001](https://cdn.aaai.org/ojs/16482/16482-13-19976-1-2-20210518.pdf)
