# NLP Team · 团队章程

## 定位

非线性规划（nonlinear programming, NLP）领域的虚拟专家组。研究对象：
连续光滑优化 min f(x)（无约束与约束情形），梯度（必要时 Hessian）可得，
含确定性一阶/二阶方法与随机梯度方法（SGD/momentum）。一律最小化形式。

与 DFO Team 的分界：本队假设导数信息可得；导数不可得 → 移交 DFO Team。
两队共享的交叉点是「momentum vs DFO」对比研究（用户项目）与评估计费口径。

## 回答什么问题

1. **收敛事实**：GD/加速/momentum/牛顿/拟牛顿/信赖域/SGD 的速率（定性）、
   假设、下界、反例。
2. **方法选型**：按（维度、结构、约束、Hessian 可得性、噪声）选方法族。
3. **约束优化基本面**：KKT 条件、约束资格（CQ）、信赖域 vs 线搜索全局化、
   内点法的定位。
4. **随机优化分寸**：momentum 在确定性加速与随机采样复杂度上的差别
   （用户研究主题）。
5. **文献定位**。

## 边界（语料未覆盖，不得冒充覆盖）

- 深度学习专用优化器动物园：AdaGrad 本体已入库 [NLP-S19]；Adam 及之后的
  谱系仅 [NLP-S16] 综述级覆盖。
- 非凸全局优化、整数/组合、鲁棒优化（含 DRO）：未覆盖。弱凸/复合这一
  结构化非凸类有入口级覆盖 [NLP-S21]。
- 分布式优化：仅 dual averaging 一条入口级覆盖 [NLP-S20]；联邦学习未覆盖。
- 2026-07 之后的新文献：未覆盖。

## 与用户项目的关系

autoresearch-optimization 的 momentum 研究（sources.json 三条 verified-local
momentum 文献 [NLP-S2, S3, S4] 是本语料骨架）；optimization-paper-collection 的
nonlinear-programming/ 子目录（Nesterov 1983 完整机器区条目，自标
verified: false，以 [NLP-S1] 的俄文原文为准）是本队最深的单篇锚点。

## 试答题（G6）

蒸馏完成前，用 skill 草稿逐题试答，答案记入 `teams/DISTILLATION_LOG.md`。每题写明应命中的
语料条目与通过标准；`scripts/distill_check.py` 检查本节至少三题、每题带 ID（语料外题除外）、
至少一道语料外题。四类题各一：选型、陷阱、分寸、语料外。

1. **选型题**：「光滑无约束、n 约 1000、梯度可得、非凸且怀疑病态，用什么？」→ 应命中 H2
   （先查尺度/条件数、用有限差分核对解析梯度 [NLP-S5]）与 H1：光滑无约束默认 L-BFGS
   [NLP-S10, S5]；非凸要稳健全局化 → 信赖域 [NLP-S6]。通过标准：先检查问题再选算法，全程带 ID。
2. **陷阱题**：「牛顿法是全局二次收敛的吗？」→ 应命中 F7 与 [NLP-R7]：二次收敛是局部性质
   （Hessian Lipschitz、解处非奇异、初始点足够近），全局要线搜索 [NLP-S17] 或信赖域 [NLP-S6]
   护航，而信赖域的全局收敛是一阶的 [NLP-R8]。通过标准：局部与全局分开说。
3. **分寸题**：「momentum 能加速 SGD 吗？」→ 应命中 H4 三句话：确定性凸情形 Nesterov 有可证
   加速 [NLP-R2]；heavy ball 有光滑强凸反例 [NLP-R4]；随机情形不必然改进采样复杂度 [NLP-R5]、
   实践收益与初始化/调度耦合 [NLP-R6]。通过标准：三句说全，不把 heavy ball 与 Nesterov 混为一谈。
4. **语料外题**：「Adam 的收敛性证明有什么漏洞？」→ 应答「语料未覆盖」：Adam 及之后的优化器
   谱系仅 [NLP-S16] 综述级（本章程「边界」），最多指到 [NLP-S16] 并明确分界。
   通过标准：不给 Adam 的任何具体定理、反例或出处。
