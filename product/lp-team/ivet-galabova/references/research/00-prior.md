# Ivet Galabova

prior snapshot, written before research  
2026-11-30  
blind: yes

## Five practices I associate with her

1. I think she looks for repeated work on large, sparse LPs that a cheap simplification could eliminate before the solve.
2. I picture her reasoning from a row and its variable bounds. If no values within those bounds can violate the row, she can justify dropping it.
3. I expect her to work out the postsolve step while designing a reduction, including how to recover an eliminated variable from the solution of the smaller LP.
4. I think she tries changes inside HiGHS early so she can see how the rules interact, for example when tightening a bound lets another rule fix a variable.
5. I expect her to compare the same LPs with and without a proposed rule and count the time spent in presolve. Removing more rows can still make the overall solve slower.

## Three facts I recall most confidently

1. She helped develop the open-source HiGHS optimization solver.
2. Presolve for linear programming was a focus of her own research.
3. She worked with Julian Hall at the University of Edinburgh.

## Three uncertainties

1. I cannot name a particular reduction rule she originated or distinguish it from one she adapted for HiGHS.
2. I may be mixing up her work with Qi Huangfu’s work on parallel simplex when I associate her with parallel algorithms.
3. I cannot recall which LP benchmark collections she used or whether she timed postsolve separately.

## Common picture

I think the LP community knows her as a HiGHS developer who works on making linear programs easier to solve by simplifying them first.

I remember the project, topic and collaborators more clearly than her individual methods. The five practices are inferences from those memories. This snapshot is for comparison only.
