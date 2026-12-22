# NLP Team · 正典文献表

验证层级定义见 `standards/grounding.md`。verified-local 工件：
`autoresearch-optimization/.../deep-momentum-vs-dfo-v2/sources.json`（下称
sources.json）。`optimization-paper-collection/nonlinear-programming/` 的条目自标
verified: false，只作线索，不算 verified-local（见 NLP-S1）。
model-knowledge 条目**故意不写卷号页码**——写论文引用前核对。

## verified-local

| ID | 文献 | 定位 | 角色 |
|----|------|------|------|
| NLP-S2 | Sutskever, Martens, Dahl, Hinton (2013), "On the Importance of Initialization and Momentum in Deep Learning", PMLR v28 | proceedings.mlr.press/v28/sutskever13.html (sources.json: src-sutskever-2013-momentum) | momentum 实践面：初始化与调度依赖 |
| NLP-S3 | Kidambi, Netrapalli, Jain, Kakade (2018), "On the Insufficiency of Existing Momentum Schemes for Stochastic Optimization" | openreview.net/forum?id=Sk0uMIqef (src-kidambi-2018-momentum) | 随机情形 momentum 不必然优于调好的 SGD |
| NLP-S4 | Ganesh, Deb, Thoppe, Budhiraja (2023), "Does Momentum Help in Stochastic Optimization? A Sample Complexity Analysis", PMLR v216 | proceedings.mlr.press/v216/ganesh23a.html (src-ganesh-2023-momentum) | 二次+持续噪声下 momentum 不改进采样复杂度 |

## model-knowledge (high)（结论可用；元数据需核对）

| ID | 文献 | 角色 |
|----|------|------|
| NLP-S5 | Nocedal & Wright, *Numerical Optimization* 2e (2006), Springer | 领域教科书基线 |
| NLP-S6 | Conn, Gould, Toint, *Trust-Region Methods* (2000), SIAM | 信赖域理论全书 |
| NLP-S7 | Polyak (1964), heavy ball 方法, USSR Comput. Math. & Math. Phys. | 动量方法原点 |
| NLP-S8 | Nesterov, *Lectures on Convex Optimization*（2004 初版 / 2018 二版）, Springer | 凸优化速率体系 |
| NLP-S9 | Boyd & Vandenberghe, *Convex Optimization* (2004), Cambridge | 凸分析与建模基线 |
| NLP-S10 | Liu & Nocedal (1989), L-BFGS, Math. Programming | 大规模拟牛顿：原文讨论 n 很大、梯度可得的情形，存储量与每步代价由用户控制（作者主页预印本印刷页 1–2，https://users.iems.northwestern.edu/~nocedal/PDFfiles/limited-memory.pdf，核实 2026-12-22） |
| NLP-S11 | Wächter & Biegler (2006), IPOPT 内点滤波线搜索算法, Math. Programming | 约束 NLP 求解器基线 |
| NLP-S12 | Karush (1939, 学位论文); Kuhn & Tucker (1951, Berkeley 研讨会文集) | KKT 条件出处（注意 Karush 在先） |
| NLP-S13 | Nemirovsky & Yudin (1983), *Problem Complexity and Method Efficiency in Optimization*, Wiley | 一阶方法下界/信息复杂度 |
| NLP-S14 | Lessard, Recht, Packard (2016), IQC 分析, SIAM J. Optim. | heavy ball 全局收敛反例；算法统一分析框架 |
| NLP-S15 | Robbins & Monro (1951), Ann. Math. Statist. | 随机逼近/SGD 原点 |
| NLP-S16 | Bottou, Curtis, Nocedal (2018), "Optimization Methods for Large-Scale Machine Learning", SIAM Review | 随机优化综述（arXiv:1606.04838v3，§4.1–4.2、§4.5 的 p. 37 与 Inset 4.3 核实 2026-12-22；SIAM Review 版元数据仍需核对） |
| NLP-S17 | Armijo (1966); Wolfe (1969) | 线搜索条件出处 |
| NLP-S18 | Bertsekas, *Nonlinear Programming*, Athena Scientific | 约束优化与对偶教科书 |

## verified-web（联网核实，注明核实日期与一手页面）

| ID | 文献 | 定位 | 本语料中的角色 |
|----|------|------|---------------|
| NLP-S1 | Nesterov (1983), "A method of solving a convex programming problem with convergence rate O(1/k²)", Dokl. Akad. Nauk SSSR 269(3):543–547；英译 Soviet Math. Doklady 27(2):372–376 | 俄文原文 https://www.mathnet.ru/eng/dan46009（全文核实 2026-12-22；英译的卷与页据 zbMATH Zbl 0535.90071，英译本未读）；本地条目 optimization-paper-collection/nonlinear-programming/nesterov-1983-accelerated-gradient.md（完整机器区：问题设定/假设/机制/主结果/局限，**该条目自标 verified: false，常数标注 unanchored**）与原文不符处以原文为准：条目称 L 必须已知、没有回溯、不含强凸，均与原文相反（见 NLP-R2） | 加速方法原点；本语料最深锚点 |
| NLP-S19 | Duchi, Hazan, Singer (2011), "Adaptive Subgradient Methods for Online Learning and Stochastic Optimization", JMLR 12:2121–2159 | jmlr.org/papers/v12/duchi11a.html（核实 2026-10-09） | AdaGrad：按坐标自适应步长/动态 proximal function，regret 与事后最优可比，擅长稀疏梯度 |
| NLP-S20 | Duchi, Agarwal, Wainwright, "Dual Averaging for Distributed Optimization: Convergence Analysis and Network Scaling"；期刊版 IEEE Trans. Autom. Control 57(3):592–606, 2012, DOI 10.1109/TAC.2011.2161027 | arXiv:1005.2012（abs 页核实 2026-10-09，期刊引用为该页所列） | 去中心化优化：优化收敛与网络效应分离，谱隙反比缩放，含下界 |
| NLP-S21 | Duchi, Ruan, "Stochastic Methods for Composite and Weakly Convex Optimization Problems" (v3 2018)；期刊版 SIAM J. Optim.（model-knowledge，需核对——arXiv 页未列） | arXiv:1703.08570（abs 页核实 2026-10-09） | 随机 prox-linear/次梯度 → 复合与弱凸问题的一阶稳定点；非光滑 phase retrieval |
| NLP-S22 | Duchi 等 (2008), "Efficient projections onto the l1-ball for learning in high dimensions", ICML | Scholar 个人页快照（2026-10-09；仅题目/venue/年份） | 高维投影原语 |
| NLP-S23 | Paquette, Scheinberg, "A Stochastic Line Search Method with Convergence Rate Analysis" (2018)；期刊版 SIAM J. Optim.（model-knowledge，需核对——arXiv 页未列） | arXiv:1807.07994（abs 页核实 2026-10-09；假设与定理条件据 v1 正文核实 2026-12-22） | 随机 Armijo 线搜索：估计以固定高概率、动态精度可得，函数值估计另须满足方差条件；期望复杂度匹配一阶方法，凸（另设有界区域等条件，见 NLP-R13）/强凸达确定性 GD 速率 |

## 具名研究者档案

| 研究者 | 档案 | 核实基础 |
|--------|------|---------|
| John Duchi (Stanford) | `researchers/john-duchi.md` | Stanford 主页 + Scholar 页 + JMLR 页 + 2 篇 arXiv abs 页（2026-10-09）；DFO 侧另有档案 |
| Katya Scheinberg (Georgia Tech) | `researchers/katya-scheinberg.md`（支线档案） | arXiv:1807.07994 abs 页 + Georgia Tech 主页（2026-10-09）；v1 正文（假设与定理条件，2026-12-22）；主档案在 DFO 侧 |

## 本地项目工件

| ID | 工件 | 角色 |
|----|------|------|
| NLP-L1 | optimization-paper-collection/_EXTRACT.md | 锚点规范出处 |
| NLP-L2 | autoresearch-optimization/research_runs/（momentum 因子实验、sign-reversal 观察等） | 本地实验证据（注意其审计限定：探索性信号，非确证） |
