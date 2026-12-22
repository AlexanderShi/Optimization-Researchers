---
name: optimization-researchers
description: |
  在 Optimization-Researchers 仓库内查找、选用、打包或维护优化研究技能。已点名专家、团队或圆桌时直接交给相应入口。
  触发：「查找优化技能」「打包研究团队」「蒸馏 X 加入 DFO team / NLP team」「加研究者」「加成员」「搭一个新团队」「重跑蒸馏」「更新语料」
  「转一圈飞轮」「改进这些 skill」「重新蒸馏 skill」「强化 / 加强 X 的蒸馏」「加上 X 的演讲 / talks」「强化蒸馏技能」「质量门」「抽审」「研究者 skill」「圆桌」。
---

# Optimization Researchers

从仓库根运行命令。先区分用户要用现成技能，还是要维护技能库。

## 使用已有技能

用 `python -X utf8 scripts/skills.py 关键词` 查名字、任务和入口路径。完整技能名和触发语优先。比较候选专家时，用 `python -X utf8 scripts/skills.py --read 名称 "Roundtable Card"` 查看适用场景和盲点。省略标题可列出章节与行号。选定后打开对应 SKILL.md，按其中的指引读取证据。遇到 Parts Map，查具体数据、失败案例和结果前先打开对应分文件。不要把尚无 SKILL.md 的成员当作可用专家。

| 用户意图 | 打开哪个入口 |
|---|---|
| 指定一位专家的方法、评审或导师建议 | `product/<team>/<member>/SKILL.md` |
| 想要一份综合结论，或仅点名 LP、MILP、NLP、DFO、MINLP Team | [optimization-lead](../../../product/optimization-council/optimization-lead/SKILL.md)，仅点名队伍时按其规则确认主持方式 |
| 要成员讨论、自己逐轮拍板 | [按任务选圆桌](../../../README.md)，跨领域用 [council-roundtable](../../../product/optimization-council/council-roundtable/SKILL.md) |
| 明确要求封闭语料或语料 ID | [dfo-team](../../../teams/dfo-team/SKILL.md) 或 [nlp-team](../../../teams/nlp-team/SKILL.md)，只用该技能允许的证据 |
| 查安装范围、导出技能包 | `python -X utf8 scripts/skills.py --pack 名称` 预览，追加 `--out 新目录` 导出。[安装说明](../../../product/README.md) |

NLP 指非线性规划。MILP 分解、精确求解与基准论文找 `milp-roundtable`，工业求解器设计评审和默认开关找 `milp-developer-roundtable`，直接修代码、回放错误剪枝或比较日志找 [milp-solver-developer](../../../product/milp-developer-team/milp-solver-developer/SKILL.md)。

## 维护技能库

要让已有技能继续变好，走[技能飞轮](../../../flywheel/README.md)。加成员、重跑蒸馏、更新语料、修改回答标准或检查质量门时，先读[维护与蒸馏](references/maintenance.md)，再按产物进入 DISTILL.md 或 TEAM-KIT.md。仅在调整长技能时另读[分文件规则](../../../references/skill-layout.md)。使用已有技能无需启动蒸馏。
