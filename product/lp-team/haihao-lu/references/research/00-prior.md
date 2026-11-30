# Haihao Lu

prior snapshot, written before research  
2026-11-30  
blind: yes

## Five characteristic practices

1. He chooses problems by asking which operation limits the size of instance a solver can handle. For large LPs, he asks how far sparse matrix-vector products can take a solver when factorization is too costly.
2. He chooses a reference function whose curvature fits the objective, then uses that comparison to prove a gradient step makes progress. I associate this practice with his work on relative smoothness.
3. He looks for geometry that explains when a simple method speeds up. In LP, he uses sharpness to relate a computable gap to distance from the solution set and justify restarts.
4. He treats scaling, step sizes, and restart triggers as choices worth testing individually. I would expect him to disable each in turn to see which accounts for a speedup.
5. He compares solvers by time to reach common feasibility and optimality tolerances on public instances. I expect him to count the instances that time out as well as those that finish.

## Three facts I am most sure of

1. He helped develop PDLP, a linear programming solver built around the primal-dual hybrid gradient method.
2. With Robert Freund and Yurii Nesterov, he analyzed first-order methods under relative smoothness.
3. He has worked on GPU implementations of first-order LP methods in the cuPDLP project.

## Three uncertainties

1. I am unsure which of PDLP's adaptive step-size and restart rules originated with Lu personally.
2. I may be conflating his analysis of how iterates identify an optimal face with work on recovering a simplex basis.
3. I do not know whether he typically asks a student to reproduce a solver benchmark before developing a proof.

## Common picture

I think most optimization researchers know Lu for helping make first-order methods competitive on large linear programs and explaining why restarts can accelerate them.

This records unaided belief for later comparison. My prior is strongest on his algorithms and weakest on how he supervises or divides work among collaborators.
