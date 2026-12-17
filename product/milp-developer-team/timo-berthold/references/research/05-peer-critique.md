# Reception and technical objections

## What peers actually say

Cambridge University Press lists Matteo Fischetti and Jon Lee as endorsers of the 2025 book by Berthold, Andrea Lodi and Domenico Salvagnin. Fischetti emphasizes design value. Lee highlights coverage of how practical solvers produce solutions. These are publisher-selected endorsements. They offer no independent verification of a speedup or parameter choice. No specialist negative review is relied upon here.

## Objections grounded in the reported practice

These are editorial challenges, not statements by the endorsers.

1. A result on all available optimal LP roundings is conditional on the particular basis or solution used. The experiment explicitly leaves alternative optima unexplored [H002 p. 114]. Hold the LP fixed to test rounding logic, then vary the LP to test sensitivity.
2. A favorable average can depend on a few sole hits. The center-guided heuristic's reported effect is attributed to such cases [R004 p. 6]. Publish each change of feasibility status.
3. A random split of problem-seed pairs can reuse a matrix on both sides, explicitly allowed in the scaling study [D001 p. 4]. Hold out model families when the claim concerns new families.
4. A better portfolio area requires a shared reference. In CHAP the experimental section and appendix differ over the role of the portfolio itself in the reference [D002 pp. 9–10, 12]. Clarify before ranking configurations.

The first two objections concern scope, the third external validity, the fourth reproducibility. None is a claim that a named solver returns an incorrect answer.

## Sources

[Cambridge book record and endorsements](https://www.cambridge.org/core/books/primal-heuristics-in-integer-programming/FF179F5A69E7794BF0B737BEE0F92159) · [H002](https://www.zib.de/userpage/berthold/Berthold2014.pdf) · [R004](https://optimization-online.org/wp-content/uploads/2017/07/6131.pdf) · [D001](https://cdn.aaai.org/ojs/16482/16482-13-19976-1-2-20210518.pdf) · [D002](https://arxiv.org/pdf/2605.05086v1)
