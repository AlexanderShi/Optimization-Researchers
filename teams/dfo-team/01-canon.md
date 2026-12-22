# DFO Team · 正典文献表

验证层级定义见 `standards/grounding.md`。verified-local 的交叉验证工件：
`autoresearch-optimization/research_runs/deep-momentum-vs-dfo-v2/sources.json`
（下称 sources.json）。model-knowledge 条目**故意不写卷号页码**——写论文引用前核对。

## verified-local（含 DOI/URL，可直接引用）

| ID | 文献 | 定位 | 本语料中的角色 |
|----|------|------|---------------|
| DFO-S1 | Larson, Menickelly, Wild (2019), "Derivative-Free Optimization Methods", Acta Numerica | doi.org/10.1017/S0962492919000060 (sources.json: src-larson-2019-dfo) | 领域权威综述；滚雪球检索的根节点 |
| DFO-S2 | Moré & Wild (2009), "Benchmarking Derivative-Free Optimization Algorithms", SIAM J. Optim. | doi.org/10.1137/080724083 (src-more-2009-benchmarking) | 基准测试方法论：data profiles；实测了三个求解器：在 2–12 维的测试问题上，模型型的 NEWUOA 总体胜过 NMSMAX（Nelder–Mead）和 APPSPACK（模式搜索），带确定性噪声和分片光滑的问题上也是（预印本 ANL/MCS-P1471-1207 印刷页 3、12，mcs.anl.gov/papers/P1471.pdf 核实 2026-12-22） |
| DFO-S3 | Shi, Xie, Xuan, Nocedal (2022), "Adaptive Finite-Difference Interval Estimation for Noisy Derivative-Free Optimization", SIAM J. Sci. Comput. | doi.org/10.1137/21M1452470 (src-shi-2022-fd-noise) | 噪声下差分区间选择；平衡的是一次差分估计自身的误差界，假定每次评估各带有界误差、作差时不相消；作者说明方差有限的无界随机噪声也可用，结论改为以高概率成立（预印本 arXiv:2110.06380v2 p. 2 式 (1.1)、p. 4 式 (2.1)、p. 19 核实 2026-12-22） |
| DFO-S4 | Ghadimi & Lan (2013), "Stochastic First- and Zeroth-Order Methods for Nonconvex Stochastic Programming", SIAM J. Optim. | doi.org/10.1137/120880811 (src-ghadimi-2013-first-zeroth) | 随机 zeroth-order 非凸复杂度 |
| DFO-S5 | Gorbunov, Bibi, Sener, Bergou, Richtárik (2020), "A Stochastic Derivative Free Optimization Method with Momentum" | arxiv.org/abs/1905.13278 (src-gorbunov-2020-smtp) | zeroth-order + momentum（SMTP） |
| DFO-S6 | Hansen (2016), "The CMA Evolution Strategy: A Tutorial" | arxiv.org/abs/1604.00772 (src-hansen-2016-cma) | 进化策略派代表 |
| DFO-S7 | Berahas, Cao, Choromanski, Scheinberg (2019), "A Theoretical and Empirical Comparison of Gradient Approximations in Derivative-Free Optimization" | arxiv.org/abs/1905.01332 (src-berahas-2019-gradient-approximations)；期刊版 Found. Comput. Math.（model-knowledge, 需核对） | 梯度近似方式的统一比较 |
| DFO-S8 | Hansen, Auger, Ros, Mersmann, Tušar, Brockhoff (2021), "COCO: A Platform for Comparing Continuous Optimizers in a Black-Box Setting" | doi.org/10.1080/10556788.2020.1808977 (src-hansen-2021-coco) | 基准平台与 anytime 评估口径 |

## model-knowledge (high)（结论可用；元数据需核对后方可写进论文）

| ID | 文献 | 本语料中的角色 |
|----|------|---------------|
| DFO-S9 | Nelder & Mead (1965), The Computer Journal | 单纯形法原文 |
| DFO-S10 | McKinnon (1998), SIAM J. Optim. | NM 收敛到非稳定点的反例 |
| DFO-S11 | Lagarias, Reeds, Wright, Wright (1998), SIAM J. Optim. | NM 仅有的正面收敛结果（低维/严格凸限定） |
| DFO-S12 | Torczon (1997), "On the Convergence of Pattern Search Algorithms", SIAM J. Optim. | 模式搜索全局收敛理论 |
| DFO-S13 | Kolda, Lewis, Torczon (2003), SIAM Review | 直接搜索综述 |
| DFO-S14 | Audet & Dennis (2006), "Mesh Adaptive Direct Search…", SIAM J. Optim. | MADS：非光滑约束问题的 Clarke 稳定性 |
| DFO-S15 | Powell：COBYLA (1994, 会议文集章节), UOBYQA (2002, Math. Programming), NEWUOA (2006, ⚠️书章节/报告，venue 需核对), BOBYQA (2009, **剑桥 DAMTP 技术报告 2009/NA06，非期刊论文**) | 模型型信赖域方法谱系；强实证基线指 NEWUOA [DFO-S2]，BOBYQA 把它的做法推广到界约束（2009/NA06 p. 3），COBYLA 只用线性模型，没有约束时很慢（他的 DAMTP 报告 1998/NA04 印刷页 46，原因另见 2007/NA03 p. 9）。Powell 没有给发布的代码证明收敛：NEWUOA、BOBYQA 见 2009/NA06 p. 3，COBYLA 见 2007/NA03 p. 8（三份报告 damtp.cam.ac.uk/user/na/NA_papers/ 核实 2026-12-22） |
| DFO-S16 | Conn, Scheinberg, Vicente (2009), *Introduction to Derivative-Free Optimization*, SIAM | 模型型方法理论基础（fully-linear 模型） |
| DFO-S17 | Audet & Hare (2017), *Derivative-Free and Blackbox Optimization*, Springer | 教材级参考 |
| DFO-S18 | Kiefer & Wolfowitz (1952), Ann. Math. Statist. | 随机逼近差分路线起点 |
| DFO-S19 | Spall (1992), "…Simultaneous Perturbation Gradient Approximation" (SPSA), IEEE Trans. Autom. Control | 每步 2 次评估的随机扰动路线；两次测量各带自己的噪声项，不要求用同一个随机样本（p. 333）；保证是渐近的几乎必然收敛（p. 335 Prop. 1），条件含目标三阶连续可导（p. 334 Lemma 1）和步长条件 A1（p. 334，列在 03 的 H4）（jhuapl.edu/SPSA/PDF-SPSA/Spall_TAC92.pdf 核实 2026-12-22） |
| DFO-S20 | Nesterov & Spokoiny (2017), "Random Gradient-Free Minimization of Convex Functions", Found. Comput. Math. | 高斯平滑随机无梯度方法（每步取两次函数值作差），凸情形复杂度 |
| DFO-S22 | Moré & Wild (2011), "Estimating Computational Noise"（SIAM J. Sci. Comput.，需核对）| ECNoise：计算噪声估计 |

## verified-web（联网核实，注明核实日期与一手页面）

| ID | 文献 | 定位 | 本语料中的角色 |
|----|------|------|---------------|
| DFO-S21 | Duchi, Jordan, Wainwright, Wibisono, "Optimal rates for zero-order convex optimization: the power of two function evaluations"；期刊版 IEEE Trans. Inf. Theory 2015（venue 据 Scholar 个人页） | arXiv:1312.2139（abs 页核实 2026-10-09） | 两点估计（同一步的两次评估用同一个随机样本）的收敛速率 √d 退化因子 + 信息论下界 sharp；每个样本只评估一次时只给出下界，因子至少是 d；详见 researchers/john-duchi.md |
| DFO-S23 | Duchi, Bartlett, Wainwright, "Randomized Smoothing for Stochastic Optimization" (2011/v2 2012)；期刊版 SIAM J. Optim.（model-knowledge，需核对——arXiv 页未列期刊引用） | arXiv:1103.4296（abs 页核实 2026-10-09） | 随机平滑：非光滑凸随机优化的方差最优速率（期望+高概率），可分布式；查询的是随机次梯度，属一阶随机方法，手上只有函数值的问题用不上这条速率 |
| DFO-S24 | Bandeira, Scheinberg, Vicente, "Convergence of trust-region methods based on probabilistic models" (2013)；期刊版 SIAM J. Optim.（model-knowledge，需核对——arXiv 页未列） | arXiv:1304.2808（abs 页核实 2026-10-09） | 随机模型信赖域：模型以概率≥1/2 足够准即可（非期望正确），鞅论证几乎必然收敛；函数值无噪声 |

## 具名研究者档案

| 研究者 | 档案 | 核实基础 |
|--------|------|---------|
| John Duchi (Stanford) | `researchers/john-duchi.md` | Scholar 个人页 + 2 篇 arXiv abs 页（2026-10-09）；2026-12-22 补读 [DFO-S21] v2 pp. 1–13、24–25 与 [DFO-S23] v2 pp. 1–5 |
| Katya Scheinberg (Georgia Tech) | `researchers/katya-scheinberg.md` | Georgia Tech 主页 + 2 篇 arXiv abs 页（2026-10-09）；NLP 侧另有支线档案 |

## 本地项目工件（非文献，但可引用的证据）

| ID | 工件 | 角色 |
|----|------|------|
| DFO-L1 | autoresearch-optimization/docs/reviews/2026-07-25-professional-research-audit.md | 「(d+1) 口径改变排名」「只验证存在≠验证内容」的记录；(d+1) 口径指每取一次解析梯度记作 d+1 次函数评估（定义见 [DFO-L2] deep-momentum-vs-dfo-v2/finding.json） |
| DFO-L2 | autoresearch-optimization/research_runs/*/（evidence_report、protocol 等） | momentum-vs-DFO 实验的本地数据 |

## 更正记录

- 2026-12-22 对照原文更正：04 的 DFO-R1、R2、R10；03 的 H1、H2、H5；05 的 F3、F5；02 的流派表与共识
  第 1 条；给 H4 和 DFO-R7 补了适用范围。核对过的页码写在各条目里。
