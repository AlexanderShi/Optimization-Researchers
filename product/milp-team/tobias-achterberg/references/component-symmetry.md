# Symmetry
Moved verbatim from references/solver-developer-playbook.md (TB); later edits are in the git history.

<a id="symmetry"></a>

## 8. Symmetry

### 8.1 Verify and consume symmetry generators

**What and when** — *Team.* Gurobi’s 2022 deck searches a colored bipartite row-column graph. [H001 pp. 59–64]

**Build it**

1. Color rows by RHS, columns by objective and integrality, edges by coefficient. Start potential orbits by color and proven orbits at singletons. [H001 pp. 59–62]
2. Refine potential classes by neighbor hashes, branch on a nonsingleton class at a fixed point and update proven orbits from verified generators. Stop on partition agreement or work limit. [H001 pp. 59–62]
3. Relabel the smaller part on a split. Update hashes before deleting singletons. On model changes, test old generators before re-detection. [H001 pp. 63–64]
4. For generator g, if no paired variables share a row or g fixes all integer indices, aggregate xⱼ with x_g(j) and maintain equivalence classes by union-find. [H001 pp. 63–64]

**What it gained, what it cost** — *Co-signed.* Gurobi 6.5 gated local symmetry recomputation on a matching structure. Disabling its orbital fixing increased ≥10 s time by 20% and time on 392 affected models by 77%. [R021 pp. 4–6, 62–63]

**Pitfalls and interactions** — *Team.* A work limit may leave symmetries undiscovered. [H001 pp. 61–62]

**Test it** — *Inferred.* *The do-no-harm default gate*. The deck describes rechecking generators and using them for aggregation [H001 pp. 62–64]. The presolve study reports an orbital-fixing knock-out [R021 pp. 62–63]. Time verification and reductions separately for aggregation and orbital fixing.

**Not in the record** — Neither the deck timing nor the orbital-fixing knock-out isolates generator verification. [H001 pp. 62–64] [R021 pp. 62–63]

