# product/ · 逐人研究者 Skill（team-kit 产物）

[English](README.en.md) | 中文

本目录是各优化团队（七个队，见下表）的**逐人研究者 skill**，由仓库根的 team-kit
（`scripts/` + `references/`，见 [TEAM-KIT.md](../TEAM-KIT.md)）生产与维护。
与 `teams/<team>/SKILL.md`（按 DISTILL.md 从封闭语料蒸馏的团队级 skill）并列，两条流水线互不引用。

| 目录 | 团队 | 内容 | 档位 |
|------|------|------|------|
| `dfo-team/` | DFO Team（无导数优化） | Powell、Conn、Scheinberg、Vicente、Audet 五位 + `dfo-roundtable` | 深读档（356 篇全文精读、59 篇部分，1139 条摘录逐字核对；见 `DEEP-READING.md`） |
| `nonlinear-team/` | **NLP Team**（非线性规划；源目录名保留为 nonlinear-team） | Curtis、Nocedal、Wright、Ye、Wächter、Gill、Toint、Gould、Fletcher、Nesterov、Robinson 十一位 + `nonlinear-roundtable`（由 Nocedal 视角召集） | 混合档：Curtis 深读档（2026-10-10）、Nocedal 深读档（2026-10-17）；其余九位轻量档（公开来源调研，未做全文深读） |
| [`lp-team/`](lp-team/README.md) | **LP Team**（线性规划引擎） | Qi Huangfu、John J. H. Forrest、Robert E. Bixby、Haihao Lu、Ivet Galabova 五位 + `lp-roundtable` | 混合档：Haihao Lu 深读档（2026-12-01）；其余四位轻量档（公开来源调研，未做全文深读） |
| [`milp-team/`](milp-team/README.md) | **MILP Team**（混合整数线性规划：求解器里的分支切割、分解、MIP 基准测试） | Ambros M. Gleixner、Marco E. Lübbecke、Tobias Achterberg、Matteo Fischetti 四位，LP Team 的 Forrest、Bixby 作客座 + `milp-roundtable` | 深读档（2026-11-28：343 篇全文精读、8 篇部分，827 条摘录逐字核对；2026-12-04 Achterberg 增量后为 349 篇精读、8 篇部分、9 场演讲读完，854 条摘录；见 `DEEP-READING.md`；T1 的封存题验证做在深读之前，之后没有重跑）；Achterberg 另有[求解器开发手册](milp-team/tobias-achterberg/references/solver-developer-playbook.md)（2026-12-04）；客座 Forrest、Bixby 按 LP Team 的轻量档 · 2026-12-12 为 Gleixner、Lübbecke、Fischetti 增加[开发手册与 49 个排障入口](milp-team/README.md#use)，附[正确性复查与定价例子](milp-team/milp-roundtable/references/replay.md) |
| [`milp-developer-team/`](milp-developer-team/README.md) | **MILP Developer Team**（MIP 求解器开发：生产级求解器里造什么、怎么造、怎么知道值得） | Edward Rothberg、Gerald Gamrath、Michael Perregaard、Timo Berthold 四位，MILP Team 的 Achterberg 作客座 + `milp-developer-roundtable` | Rothberg 深读档（2026-12-05：30 篇全文精读、2 篇部分，7 场演讲读完，114 条摘录逐字核对；见 `DEEP-READING.md`；T1 的封存题验证测的是综合（T3.6）之前的基础版 skill，之后没有重跑），带[求解器开发手册](milp-developer-team/edward-rothberg/references/solver-developer-playbook.md)，预注册盲测三条判据全过（C 与 X 题评分点均值：带手册 1.61、手册之前 1.41、不带 skill 1.09）；Gamrath 深读档（2026-12-06：19 篇全文精读、7 篇部分，62 条摘录逐字核对，19 条演讲记录跳过；T1 的封存题验证测的是基础版 skill，之后没有重跑），带[求解器开发手册](milp-developer-team/gerald-gamrath/references/solver-developer-playbook.md)，预注册盲测合并两位评委三条判据全过（C 与 X 题评分点均值：带手册 1.19、手册之前 1.12、不带 skill 0.89；Opus 额度用完后答题与评委都是 Codex gpt-6.2-sol；单看第二位评委，无据细节一条不过）。2026-12-12 补入 Perregaard 和 Berthold 的专题手册，覆盖分裂割、并行搜索、原始启发式及评测。圆桌可调用四位成员与客座 Achterberg，另有能独立使用的[工程技能](milp-developer-team/milp-solver-developer/SKILL.md)。 |
| [`minlp-team/`](minlp-team/README.md) | **MINLP Team**（混合整数非线性与全局优化） | Grossmann、Leyffer、Sahinidis、Misener、Burer、Dey 六位 + `minlp-roundtable` | 混合档：Leyffer、Sahinidis、Misener、Burer、Dey 深读档；Grossmann 的深读停在 T3.2（全文已取，还没有卡片），按轻量档检查 |
| [`optimization-council/`](optimization-council/README.md) | **Optimization Council**（优化理事会：Bertsimas 召集并主持 LP、MILP、NLP、DFO、MINLP 五队的跨队讨论；MILP Team 2026-11-29 入座） | Dimitris Bertsimas 一位（召集人；技能按九个优化领域分为九个领域文件：LO、IO、RO、CP、SD、ML、DA、HS、AP）+ [`optimization-lead`](optimization-council/optimization-lead/SKILL.md)（总入口：他按领域与阶段门定性，把问题分派给该管的队，再审各队答复）+ `council-roundtable`（跨队讨论）；五队成员作为客座代表团入座，须与五队一并安装 | 深读档：Bertsimas（2026-10-29 深读并写九个领域文件，2026-10-31 写领域图；413 篇全文精读、59 篇部分，1125 条摘录逐字核对，另读 21 项书籍公开部分；见 `DEEP-READING.md`）；客座五队按本队档位（DFO 深读档；NLP 混合档；MINLP 混合档，五位深读；MILP 深读档；LP 轻量档）。首次会话记录：[`first-session-2026-10-31.md`](optimization-council/first-session-2026-10-31.md)（议题「精确性的代价」，四队十位代表，计划 v2 待你在检查点 4 批准） |

每个团队目录下的 `README.md`、`DEEP-READING.md`、`team.json` 是团队说明与成员清单，
`python3 scripts/team_status.py product/<team>` 可随时重算进度与覆盖表。

**怎么点名。** 说一个队的名字（「LP Team: …」「MILP Team: …」「NLP team: …」「DFO team: …」「MINLP Team: …」）时，
总入口 `optimization-lead` 先问一句：交给 Bertsimas 带队（他分派、复核、写一个答案），还是交给这个队的圆桌（成员讨论、
你逐轮拍板）。直接说「LP roundtable: …」「非线性圆桌：…」就跳过这一问。非线性圆桌由 Nocedal 视角召集：他开场、回应质疑、
起草方案，其余成员签认或保留意见。

**直接做求解器开发。** 用 [`milp-solver-developer`](milp-developer-team/milp-solver-developer/SKILL.md) 查代码、复现错误、审实验。例如「这个割让根界变好，却排掉了已知可行解。请找到第一条错误的行，修复并补回归测试。」也可以问「节点少了 30%，总时间反升。用我给的两组日志拆开强分支代价与实际选择收益。」[中文快速上手](milp-developer-team/milp-solver-developer/references/quickstart-zh.md)提供提示词和实测对照，另见[命令与使用说明](milp-developer-team/README.md#use)。需要多位成员一起评审时，点名 `milp-developer-roundtable`。

## 来源与出处层级

- **来源**：AlexanderShi/nvwa-skill 仓库 `product/dfo-team`、`product/nonlinear-team`，
  同步自提交 `eb012fa`（内容与 `ff2ef35`，2026-09-28 相同），2026-10-09 同步，
  文件逐字节一致（539 个文件）。目录名与 nvwa 相同，因此团队文档内的
  `product/...` 路径在本仓库内原样有效。
  之后在本仓库内用 team-kit 做的改动记在 `teams/DISTILLATION_LOG.md`：Curtis 深读档（条目 (10)），
  Daniel P. Robinson 以轻量档加入 nonlinear-team（条目 (11)，2026-10-17，不来自 nvwa 同步），
  Nocedal 深读档（条目 (12)，2026-10-17）。
- **蒸馏方式**：team-kit（网络调研 + 逐篇论文卡片 + 证据台账），标注日期
  `researched: 2026-09-27`。每位研究者的证据链在其
  `references/research/09-evidence-ledger.md`，论文卡片在 `references/research/cards/`。
- **与本仓库语料的关系**：这批 skill **不是**按 `DISTILL.md` 的封闭语料协议蒸馏的，
  其事实性声明不带 `[DFO-S*]` / `[NLP-R*]` 语料 ID，出处以各自台账为准。
  团队级 skill（`teams/<team>/SKILL.md`）仍以同目录的语料为唯一依据。
  若要把某位研究者纳入语料，按 `standards/researcher-extraction.md` 另写
  `teams/<team>/researchers/<name>.md`（目前已有 Scheinberg、Duchi）。

## 安装

在本仓库里，可以直接用项目技能 `optimization-researchers` 选入口。[Codex](https://developers.openai.com/codex/skills/) 从 `.agents/skills/` 读取，[Claude Code](https://code.claude.com/docs/en/skills) 从 `.claude/skills/` 读取。要在其他项目使用，在仓库根目录用 Python 3.10+ 和 Git 导出所需技能。

```sh
python -X utf8 scripts/skills.py LP GPU
python -X utf8 scripts/skills.py --pack milp-developer-roundtable
python -X utf8 scripts/skills.py --pack milp-developer-roundtable --out ../solver-skills
```

第一行按多个关键词共同筛选。第二行预览，第三行才写入新目录。把导出目录下的技能文件夹并排放入目标项目的 `.agents/skills/` 或 `.claude/skills/`，每个入口形如 `.agents/skills/gerald-gamrath/SKILL.md`。若目标目录还不存在，可直接用它作为 `--out`。工具拒绝覆盖已有目录，不改全局设置。

| `--pack` 后面写 | 导出范围 |
|---|---|
| `michael-powell` 或 `dfo-team` | 一位专家及其资料，或单个封闭语料技能 |
| `milp-solver-developer` | 工程入口及其脚本、样例和测试数据 |
| `milp-developer-roundtable` | 该圆桌、Rothberg、Gamrath、Perregaard、Berthold 和客座 Achterberg |
| `optimization-lead` | 总入口、理事会、五队圆桌与成员、两份语料技能。需要开发圆桌时可再追加 `milp-developer-roundtable` |
| `all` | 所有现有研究技能，不包含仓库维护入口 |

导出时把 `type` 和 `researched` 放入 `metadata`，调整跨队链接，保留语料技能原文。从工作区读取 Git 已跟踪的资料、脚本和样例，排除封存题、保真评测、审计记录和私有目录。MILP 两队沿用专用 ZIP 工具的证据筛选规则。多个圆桌共用的成员只导出一次。单人包中未选的跨队入口会显示仓库路径。更新后可用 `python -X utf8 tests/test_skills.py` 验证打包和链接。

**把 MILP 技能装到 Codex。** 在仓库根目录运行 `python scripts/export_milp_skills.py milp-skills.zip`，指定一个不存在的输出文件。脚本读取本地已提交的 HEAD，导出两个团队、两位 LP 客座和工程入口，共 13 个同级目录。先解压到空目录，再把需要的目录复制到 `~/.agents/skills/`，更新前保留已有的个人改动。只需代码与实验诊断时，可以单独复制 `milp-solver-developer`。脚本会适配技能元数据和内部链接，排除论文全文、原始字幕、私有目录和评测文件。旁引的仓库外部材料只标出处，需查原文时回到来源核对。

### 一条命令装到本机

```sh
python -X utf8 scripts/skills.py --install all              # 或只写要更新的名字
```

写进 `~/.claude/skills/`（`--to` 可换目录）。和上面的导出包不同，这是完整的一份：论文卡片、笔记和演讲转写都在，只去掉封存题和审计记录。跨队链接改成同级目录。换下来的旧副本整个挪到 `~/.claude/skills-replaced/<时间>/`，不删。`python -X utf8 scripts/flywheel.py status` 会报还有几个不是最新。

### 手动安装 Claude Code 技能

把某个研究者目录整体复制到 `~/.claude/skills/<name>/`（例如
`product/dfo-team/michael-powell/` → `~/.claude/skills/michael-powell/`）。

圆桌 skill 按**同级目录**解析成员（`../<member>/SKILL.md`），其次才找
`~/.claude/skills/<name>/`。因此要么把整个团队目录一起安装，要么把圆桌与成员
分别装到 `~/.claude/skills/` 下。`nonlinear-roundtable` 对 `dfo-roundtable` 的
链接是 `../../dfo-team/dfo-roundtable/SKILL.md`，仅在本仓库目录结构内有效。

有客座的团队（`team.json` 里有 `guests`：别队的成员坐进本队圆桌，他的 skill 只在他的主队
有一份，本队目录下没有他的文件夹）：在本仓库里，圆桌到 `../../<home>/<slug>/SKILL.md`
找客座，他的研究笔记和卡片也在那个文件夹里。装到 `~/.claude/skills/` 时，除了本队各目录，
还要从同一个 checkout 把每位客座的目录一起复制过去
（bash：`cp -r product/<home>/<slug> ~/.claude/skills/`；
PowerShell：`Copy-Item -Recurse product\<home>\<slug> "$HOME\.claude\skills\"`）。
本地有被 git 忽略的全文 PDF、`txt/` 时，只复制 `git ls-files -- <目录>` 列出的文件。
团队 README 的两段安装命令（bash 和 PowerShell）里都有这几行：每支主队的复制行上面单独一行注释
`# guest(s) from the <主队 title>: …, see product/README.md`，指回这里；复制行本身不带注释。
少装了谁，圆桌会说缺了谁，然后不带他继续。

## 版权材料不进仓库

仓库根 `.gitignore` 已按 kit 的规则忽略 `product/**/references/sources/` 下的
PDF/PS/DjVu/EPUB、`papers/txt/` 和 `private/`（README 除外）。跑
`scripts/acquire_fulltexts.py` 等下载脚本后不要 `git add -f`。
