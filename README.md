# Optimization-Researchers

[English](README.en.md) | 中文

这里有 **36 位研究者、7 个圆桌、1 个总入口、1 个工程技能和 2 个封闭语料团队**。可以直接打开下表中的技能，也可以把选中的技能和所需成员一起[导出安装](product/README.md#安装)。

## 按问题选技能

| 想做什么 | 入口 | 可以这样问 |
|---|---|---|
| 还不确定该找谁，想得到一份综合建议 | [optimization-lead](product/optimization-council/optimization-lead/SKILL.md) | 让 Bertsimas 带队，比较仿真优化和显式建模，给出一个建议。 |
| 跨领域讨论，自己逐轮决策 | [council-roundtable](product/optimization-council/council-roundtable/SKILL.md) | 让 Bertsimas 主持跨队讨论，怎么验证近似模型值得用？ |
| 黑盒、带噪仿真、评估预算 | [dfo-roundtable](product/dfo-team/dfo-roundtable/SKILL.md) | DFO 圆桌，只有 200 次评估，部分仿真会失败，怎么选方法？ |
| 连续非线性规划、KKT、SQP、内点法 | [nonlinear-roundtable](product/nonlinear-team/nonlinear-roundtable/SKILL.md) | 非线性圆桌，为什么接近可行解后反复拒绝全步？ |
| 线性规划引擎、单纯形法、一阶法 | [lp-roundtable](product/lp-team/lp-roundtable/SKILL.md) | LP 圆桌，必须交付基时，怎么公平比较 PDHG 和单纯形法？ |
| 混合整数线性规划、分解、精确求解 | [milp-roundtable](product/milp-team/milp-roundtable/SKILL.md) | MILP 圆桌，先做哪个小实验判断列生成是否值得？ |
| 直接查代码、复现错误或对比运行日志 | [milp-solver-developer](product/milp-developer-team/milp-solver-developer/SKILL.md) | 找出第一条误删可行解的预处理规则，补一个回归测试。 |
| 讨论工业求解器组件、默认开关和性能回归 | [milp-developer-roundtable](product/milp-developer-team/milp-developer-roundtable/SKILL.md) | MILP Developer Team，节点少了却更慢，怎么分离分支和预处理的开销？ |
| 混合整数非线性规划、松弛、全局界 | [minlp-roundtable](product/minlp-team/minlp-roundtable/SKILL.md) | MINLP 圆桌，怎样判断应该先收紧变量界还是换松弛？ |

- **只想问一位专家**，可以直接说「用 Powell 的方法评审我的黑盒实验」。用下方命令查专长和文件位置。
- **需要语料 ID**，点名 [dfo-team](teams/dfo-team/SKILL.md) 或 [nlp-team](teams/nlp-team/SKILL.md)。只说「DFO Team」或「NLP Team」会先确认主持方式。这里的 NLP 指非线性规划。
- **要让技能继续变好**，说「转一圈飞轮」，或看[技能飞轮](flywheel/README.md)。
- **要新增或维护技能**，从 [RUNBOOK.md](RUNBOOK.md) 开始。封闭语料走 [DISTILL.md](DISTILL.md)，研究者和圆桌走 [TEAM-KIT.md](TEAM-KIT.md)。

在仓库根目录运行。先找技能，再按需查看目录、章节或打包范围。只有加了 `--out` 才会写入新目录。

```sh
python -X utf8 scripts/skills.py
python -X utf8 scripts/skills.py 信赖域
python -X utf8 scripts/skills.py --read michael-powell
python -X utf8 scripts/skills.py --read michael-powell "Method 2"
python -X utf8 scripts/skills.py --read tobias-achterberg "Roundtable Card"
python -X utf8 scripts/skills.py --pack milp-roundtable
python -X utf8 scripts/skills.py --pack milp-roundtable --out ../milp-skills
```

完整技能名或触发语优先于关键词匹配。`--read` 默认列出章节和行号，后接标题、锚点或唯一的标题前缀就能查看原文。例如，先看 `Roundtable Card` 中的适用场景和盲点，再按该技能的证据规则核实具体方法。

## 仓库与证据

`teams/` 保存 DFO 和 NLP 两队的封闭语料。蒸馏时每条事实都要能追溯到语料 ID，缺少证据时写明边界。`product/` 中的研究者技能各自使用研究笔记、论文卡片或证据台账，具体覆盖范围见[团队清单](product/README.md)。

## 与 nuwa-skill 的关系

不依赖外部 nuwa-skill 仓库，两条流水线都在本 repo 内自带：

- **团队级 skill**：nuwa 的「纯本地语料模式 + 主题Skill 变体」思想被吸收进
  [DISTILL.md](./DISTILL.md)，蒸馏协议、模板、质量门全在本 repo。
- **逐人研究者 skill**：nuwa 的研究 Skill / 研究团队工具链（team-kit）已整体内置
  （`scripts/`、`references/`、`product/`，逐字节同步自 AlexanderShi/nvwa-skill `eb012fa`），
  入口见 [TEAM-KIT.md](./TEAM-KIT.md)。

删除 nuwa-skill 不影响本 repo 使用。

## 目录结构

```
README.md、README.en.md   本文件（中文、英文）
DISTILL.md                蒸馏协议（自包含，从这里开始）
RUNBOOK.md                两条流水线共用的运行纪律：分支/worktree、用量窗口、Windows、常见坑
standards/
  grounding.md            接地标准：锚点规则、验证层级、数学声明纪律
  researcher-extraction.md 研究者档案提炼标准（nuwa 三重验证适配版）
  skill-template.md       团队 skill 的输出模板
  distill-gates.md        质量门 G1–G7 的机械部分（distill_check.py）与 G7 声明抽审协议（distill_audit.py）
flywheel/                 技能飞轮：问题队列 queue.json、题库登记 cases.json、一圈怎么走（README.md）
teams/
  dfo-team/               DFO Team 语料（00-charter … 05-failure-modes、researchers/）
    SKILL.md              由这份语料蒸馏出的团队级 skill（带语料 ID；复制到 ~/.claude/skills/dfo-team/）
    CLAIM-AUDIT.md        G7 声明→语料抽审记录（按日期追加；产物，不是语料）
  nlp-team/               NLP Team 语料（同构）+ SKILL.md + CLAIM-AUDIT.md
  DISTILLATION_LOG.md     每次蒸馏的记录（语料版本、质量门结果、试答）
TEAM-KIT.md               逐人研究者 skill 流水线（team-kit）入口
references/               team-kit 文档与模板：playbook、研究提炼框架、研究 skill 模板、
                          team-templates/；nuwa-SKILL.md 为冻结的 nuwa 根 skill 副本
scripts/                  team-kit 脚本：发表全表、全文、读卡、台账、团队状态；workflows/ 为 T1–T4；
                          本仓库新增 flywheel.py（飞轮）、check_loss.py（改动丢了什么）、check_citations.py（引用闭包）、audit_claims.py（声明抽审，协议 references/claim-audit.md）；
                          语料线的 distill_check.py（lint + G1–G6 + 版本戳）、distill_audit.py（G7 抽审，协议 standards/distill-gates.md）
product/                  team-kit 产物：逐人研究者 skill、各队圆桌和理事会（七个目录，见 product/README.md）
.agents/skills/
  optimization-researchers/ Codex 项目入口，与 Claude Code 共用选用和维护规则
.claude/skills/
  optimization-researchers/ 项目级 skill：选用、打包和维护技能，蒸馏流程见 references/maintenance.md
```

每个团队目录六个语料文件，编号即阅读顺序（`SKILL.md`、`CLAIM-AUDIT.md` 是蒸馏产物，不算语料）：

| 文件 | 内容 |
|------|------|
| `00-charter.md` | 团队定位：回答什么问题、边界在哪 |
| `01-canon.md` | 正典文献表（带 ID、验证层级、本地交叉验证出处） |
| `02-schools.md` | 流派：共识框架 + 各家分歧 |
| `03-heuristics.md` | 决策启发式（方法选型、基准测试纪律、报告规范） |
| `04-results.md` | 关键定理/速率（带假设、proved-vs-cited、结果 ID） |
| `05-failure-modes.md` | 已知胡说陷阱清单（蒸馏出的 skill 必须内置这些禁区） |
| `researchers/*.md` | 具名研究者档案（可选，每人一档）：身份、学派位置、核心贡献、方法论立场，全部 verified-web/local 锚定 |

## 维护者快速开始

```
团队级 skill（封闭语料）                     逐人研究者 skill / 圆桌（team-kit）
1. 读 DISTILL.md；distill_check.py --lint    1. 读 TEAM-KIT.md → references/research-team-playbook.md
2. 按协议蒸馏 → teams/<team>/SKILL.md        2. 加成员：team.json + scripts/new_team.py --add-member；
3. distill_check.py 0 ✗ + distill_audit.py     新团队：scripts/new_team.py --init
   抽审 unsupported 0（G1–G7）              3. 按 T1–T4 跑 scripts/workflows/，产物在 product/<team>/
4. 只复制这个 SKILL.md 到                   4. team_check.py / check_citations.py / audit_claims.py
   ~/.claude/skills/<team>/；--installed 核对
```

做任何一条之前先读 [RUNBOOK.md](./RUNBOOK.md)（分支与 worktree、用量窗口、Windows 编码、常见坑）。

两条流水线所需的一切（协议、模板、脚本、语料、已蒸馏产物）都在本仓库内；在本仓库启动
Claude Code 时项目级 skill `optimization-researchers` 会自动把蒸馏/扩展请求分流到对应入口。

## 两条铁律

1. **语料封闭**：蒸馏期间禁止 WebSearch/WebFetch；skill 里每条事实性声明必须
   可追溯到语料 ID（如 `[DFO-S2]`、`[NLP-R4]`）。语料没有的，写进诚实边界，
   不准补。
2. **锚点规则**（源自 `optimization-paper-collection/_EXTRACT.md`，见
   [standards/grounding.md](./standards/grounding.md)）：没有出处定位的声明
   不进语料库；不确定的元数据宁可标 `需核对` 也不编造。

## 语料维护

- 新增文献：在 `01-canon.md` 加一行（分配新 ID、标验证层级），相关结论进
  `04-results.md`。
- 发现语料错误：直接改正并在该条目加 `勘误:` 注记——语料库是活的。
- 改完语料先跑 `python3 -X utf8 scripts/distill_check.py teams/<team> --lint`（ID 重复、04 缺状态行、
  引用了不存在的 ID 都在这一步抓），再重跑 DISTILL.md 得到更新版 skill（蒸馏是纯函数：语料 → skill）。
  语料改了而 skill 没重蒸馏时，`distill_check.py` 会在 `stamp` 一项报 skill 过期。

## 本地证据源（已用于交叉验证）

- `C:\Users\sr881\repos\autoresearch-optimization\research_runs\deep-momentum-vs-dfo-v2\sources.json`
  （13 条带 DOI/URL 的确定性一手来源）
- `C:\Users\sr881\repos\optimization-paper-collection\`（锚点规范 `_EXTRACT.md` +
  Nesterov 1983 完整机器区条目）
- `C:\Users\sr881\repos\autoresearch-optimization\docs\reviews\2026-07-25-professional-research-audit.md`
  （失败教训的权威记录：只验证论文存在≠验证论文内容）
