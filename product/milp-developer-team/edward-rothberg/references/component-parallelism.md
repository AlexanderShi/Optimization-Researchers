# Parallelism and determinism
Moved verbatim from references/solver-developer-playbook.md (TB); later edits are in the git history.

<a id="parallelism"></a>

## 8. Parallelism and determinism

### 8.1 Tree parallelism: where it pays

**What and when** — *Team*, Gurobi, 2013 and 2020 (*caption* for 2020). [H001 pp. 27–30] [T004 26:33–37:39]

**What it gained, what it cost** — 2013, MIPLIB 2010 benchmark subset: 2.18x on 4 cores, 3.28x on 12 [H001 p. 27]; models below about 1,000 nodes gained none. [T001 35:05–36:29] 2020, about 4,000 internal models, 16 cores: 4.22x above 1,000 s [T004 26:49–27:51]; above 5x on models over 1,000 s with 10,000 or more nodes. [T004 34:58–35:54]

**Pitfalls and interactions** — "Better MIP algorithms -> fewer opportunities for parallelism" [H001 p. 36]; a seed change took one model from 509 s to 23 s [H001 p. 29]; some models are a race to a leaf. [T004 36:45–37:39]

**Test it** — *Show how the answer moves with the threshold* (Heuristic 10): per-model speedup against nodes and root share, by runtime and node bracket; separate root share, node count, node-cost spread and tree shape. [H001 pp. 28, 30] [T001 35:58–39:39] [T004 28:07–37:39]

**Not in the record** — How tree work is balanced across threads.

### 8.2 Spare cores and determinism

**What and when** — *Team*, Gurobi 2013–2020 (*caption* for 2020) [T001 47:52–49:27] [T004 32:16–43:39]; *stated*, 2026. [D055 p. 12]

**Build it**

1. Count each engine's cores: single-core simplex leaves room for parallel work. [D055 p. 12]
2. Root helper: a copy with another seed or one parameter changed feeds cuts and solutions to the main root and is dropped after it. [T004 32:16–33:26]
3. Concurrent MIP: jobs with different settings on split cores; seeds worked best in 2013. [T004 38:34–40:39] [T001 47:52–49:05]
4. Distributed: run concurrently on all machines, keep the run that made most progress, spread its tree. [T004 42:55–43:39]

**What it gained, what it cost** — Seeds on MIPLIB 2010 models over 100 s: 1.72x on five cores, 1.89x on 25 machines [H001 p. 38] [T001 49:17–49:27]; the helper, single-digit percentages [T004 33:26–33:40]; distributed, about 10x on 16 machines for one large-tree model. [T004 44:05–44:21]

**Pitfalls and interactions** — Concurrent MIP was one of the few mildly non-deterministic algorithms kept in 2020 (a few discrete outcomes); highly non-deterministic algorithms stay out. [T004 3:54–4:52, 39:03] Seeds will not use a thousand cores well. [T001 49:09]

**Test it** — *Spend spare cores on diversity, deterministically, and price the determinism* (Heuristic 1), or state the outcome set (§2.1).

**Not in the record** — How the distributed ramp-up measures progress.

