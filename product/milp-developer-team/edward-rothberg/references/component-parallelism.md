# Parallelism and determinism
Moved verbatim from references/solver-developer-playbook.md (TB); later edits are in the git history.

<a id="parallelism"></a>

## 8. Parallelism and determinism

### 8.1 Tree parallelism: where it pays

**What and when** — *Team*, Gurobi, 2013 and 2020 (*caption* for 2020). [H001 pp. 27–30] [T004 26:33–37:39]

**What it gained, what it cost** — 2013, MIPLIB 2010 benchmark subset: 2.18x on 4 cores, 3.28x on 12 [H001 p. 27]; models below about 1,000 nodes gained none. [T001 35:05–36:29] *Team* — That group accounted for about one-third of the 87 MIPLIB 2010 models in the 2013 plots. [T001 35:05–36:29] 2020, about 4,000 internal models, 16 cores: 4.22x above 1,000 s [T004 26:49–27:51]; above 5x on models over 1,000 s with 10,000 or more nodes. [T004 34:58–35:54] *Team, caption* — Just over a quarter of that 2020 internal test set explored more than 10,000 nodes. [T004 34:10–34:23]

**Pitfalls and interactions** — "Better MIP algorithms -> fewer opportunities for parallelism" [H001 p. 36]; a seed change took one model from 509 s to 23 s [H001 p. 29]; some models are a race to a leaf. [T004 36:45–37:39] *Stated, caption* — A branch-and-bound node can take 100 times as long to solve as another, so dividing nodes among 16 processors can still leave their loads badly out of balance. [T004 36:09–36:36] *Stated* — Choices about which variable to branch on, which cuts to generate, and which heuristics to apply often tie, and changing the random seed can break those ties differently and send the search down a different path. [T001 37:28–38:14] Rothberg attributed individual speedups near 14x on 12 cores in the 2013 MIPLIB 2010 results to search noise. [T001 39:40–40:07]

**Test it** — *Show how the answer moves with the threshold* (Heuristic 10): per-model speedup against nodes and root share, by runtime and node bracket; separate root share, node count, node-cost spread and tree shape. [H001 pp. 28, 30] [T001 35:58–39:39] [T004 28:07–37:39]

**Not in the record** — How tree work is balanced across threads.

### 8.2 Spare cores and determinism

**What and when** — *Team*, Gurobi 2013–2020 (*caption* for 2020) [T001 47:52–49:27] [T004 32:16–43:39]; *stated*, 2026. [D055 p. 12]

**Build it**

1. Count each engine's cores: single-core simplex leaves room for parallel work. [D055 p. 12]
2. Root helper: a copy with another seed or one parameter changed feeds cuts and solutions to the main root and is dropped after it. [T004 32:16–33:26]
3. Concurrent MIP: jobs with different settings on split cores; seeds worked best in 2013. [T004 38:34–40:39] [T001 47:52–49:05]
4. Distributed: run concurrently on all machines, keep the run that made most progress, spread its tree. [T004 42:55–43:39]

**What it gained, what it cost** — Seeds on MIPLIB 2010 models over 100 s: 1.72x on five cores, 1.89x on 25 machines [H001 p. 38] [T001 49:17–49:27]; the helper, single-digit percentages [T004 33:26–33:40]; distributed, about 10x on 16 machines for one large-tree model. [T004 44:05–44:21] *Team, caption* — In that 2020 MIPLIB `danoint` run, one four-core Intel Xeon E3 machine solved the model in just under 2,000 s and explored just under one million nodes, and 32 such machines gave roughly 15x speedup over one. [T004 44:05–44:21] *Team* — In the 2013 distributed branch-and-bound runs over Ethernet, the three test models needed on the order of one to ten million nodes to solve, and speedup was nearly linear on four and eight machines before tailing off at about 16. [T001 50:23–50:50] *Team, caption* — In the 2020 `dg012142` example, the default run had an optimality gap of about 78% at 30 s, and the concurrent run reached about 68% at 36 s using `MIPFocus=1` to prioritize feasible solutions and `MIPFocus=3` to prioritize improving the lower bound. [T004 40:39–41:53]

**Pitfalls and interactions** — Concurrent MIP was one of the few mildly non-deterministic algorithms kept in 2020 (a few discrete outcomes); highly non-deterministic algorithms stay out. [T004 3:54–4:52, 39:03] Seeds will not use a thousand cores well. [T001 49:09] *Stated* — In 2013 Rothberg put the practical scale of distributed tree search at dozens of machines and said models requiring hundreds of millions or billions of nodes could use more. [T001 50:54–51:09] *Team, caption* — In 2019 Rothberg reported that Gurobi’s distributed MIP solver could achieve a 50x speedup on 200 machines for rare models. [T002 48:41–48:59] *Stated, caption* — In the 2025 webinar Q&A, Rothberg cautioned that a GPU port of a single MIP phase might have little effect on total solve time. [T007 1:00:08–1:00:58]

**Test it** — *Spend spare cores on diversity, deterministically, and price the determinism* (Heuristic 1), or state the outcome set (§2.1).

**Not in the record** — How the distributed ramp-up measures progress.

