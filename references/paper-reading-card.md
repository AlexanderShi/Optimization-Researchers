# 论文卡片（研究Skill · 全文深读用）

> 研究Skill深读阶段：每读一篇论文写一张卡片，追加到 `references/research/07-paper-cards.md`。卡片是「他怎么做研究」的逐篇证据，最后汇总回 SKILL.md 的研究方法。
>
> 结构改编自 [AppleCG/academic-research-workflow](https://github.com/AppleCG/academic-research-workflow) 的 `research-distiller`（MIT License）：借用了「先声明意图」「材料角色」「每个维度都写可迁移手法」「只追加、冲突标为变体」「保守更新」五个做法。原版的8个维度面向社科人文并明确排除数学推导；这里换成数学/计算类研究（优化、数值分析、理论CS等）的维度。
>
> **实际布局**（`product/dfo-team` 五个研究Skill的深读，2026-09，795张卡片）：卡片按阅读批次写在 `references/research/cards/<批次>.md`，旁边配一个机读的 `<批次>.digest.json`；`07-paper-cards.md` 只做索引。见第四节。

---

## 一、开读前：声明意图（必做）

每一批深读开始前写三行，写在该批次文件（`cards/<批次>.md`，见第四节）的开头：

```
本批目标：[想从这批论文里看清什么？例：Scheinberg 如何把确定性方法改造成随机oracle版本]
聚焦维度：[从下方 D1–D8 选；或自定义维度]
材料角色：[每篇论文的角色，见下表]
```

| 角色 | 读法 | 卡片 |
|------|------|------|
| **core** | 全文精读 | 完整卡片（所选维度全写） |
| **contrast** | 精读与核心样本不同的部分 | 只写差异 |
| **supplement** | 读摘要、引言、贡献段、结论 | 简版卡片（D1、D7、D8 + 一句话方法关联） |
| **background** | 不单独写 | 只在其他卡片里被引用 |

角色记录在 `references/sources/papers/INDEX.md` 的 Role 列（`scripts/fetch_fulltexts.py` 默认被引前20篇为 core，其余 supplement，可手改）。

用 `scripts/acquire_fulltexts.py` 建索引时，core 与 supplement 由 `scripts/plan_reading_batches.py` 写入：被引前25篇、SKILL.md 已提到的、近年的、访谈/回忆录/随笔为 core；其余有全文的为 supplement。skip（不写卡片）不由它判断：专利、不是 `T` 行的 talk（Scholar 上登记的报告摘要，没有录像）由 acquire_fulltexts.py 按 works.json 的 kind 设为 skip；`T` 行（演讲录像）定为 core，进 talk 批次（见第五节）；非本人作品用 plan_reading_batches.py --skip-ids 或手改 INDEX 的 Role 列；已有的 skip 会保留。它同时把论文切成阅读批次，一批交给一个深读 agent。

---

## 二、卡片维度（D1–D8）

每个维度最后一行都是 **可迁移手法**：这篇论文里，哪个做法是学生可以照着做的？写不出可迁移手法的维度，宁可留空。

| 维度 | 要提取的 | 证据位置 |
|------|---------|---------|
| **D1 问题与切口** | 从哪里切进来：旧方法的哪个假设太强？哪个现象没解释？哪个应用逼出来的？问题陈述的形式 | 摘要、引言前两段 |
| **D2 核心想法与算法设计** | 一句话关键洞察；相对最近的经典方法**改了什么、没改什么**；为什么是这个改法 | 引言末、算法章节 |
| **D3 假设与模型** | 光滑性、噪声/oracle 模型、约束类型；哪些假设是为了证明方便（作者承认的） | 假设段、定理前 |
| **D4 分析与证明技巧** | 证明骨架（势函数、随机过程、计数论证、反例构造……）；关键引理的模式；复杂度的形式与常数依赖 | 分析章节、附录 |
| **D5 数值实验** | 测试集、基线、比较口径（按函数评估数还是迭代数）、噪声设置、画什么图、是否报告失败案例 | 实验章节 |
| **D6 文献定位** | 自称延续/修正/推翻谁；如何评价前人（直接批评还是重新表述）；引谁不引谁 | 引言、相关工作 |
| **D7 写作与修辞** | 贡献句的典型句式；核心论点首次出现的位置；hedging 的密度；定理与直觉解释的配比 | 全文 |
| **D8 贡献与局限** | 贡献层次（理论/算法/软件/应用）；局限怎么写（具体还是套话）；给出的未来方向 | 贡献段、结论 |

**换领域时改维度。** D1–D8 是按数学/计算类研究定的。别的领域（看 `team.json` 的 `field`）按下面的办法换，把换法写进每批开头的「聚焦维度」；`cards/` 里已有批次的，先照已有批次开头的换法，让同一个人的各批口径一致。研究团队在 T0 就把换法写进 `team.json` 的 `card_dimensions`（如 `{"D3": "材料与史料批判", "D4": "论证结构", "D5": "反例与对话者"}`），所有读卡 agent 照同一份用，不必各自换、事后再抽查。不用改这份文件：
- D1、D2、D6、D7、D8 基本通用，照用。
- D3–D5 换成这个领域里「证据怎么来」的环节。例如实验科学：D3 实验系统与对照、D4 测量与统计分析、D5 实验与复现；社会科学：D3 理论与假设、D4 识别策略或研究设计、D5 数据与实证结果；人文或史学：D3 材料与史料批判、D4 论证结构、D5 反例与对话者；工程与系统：D3 需求与约束、D4 设计取舍、D5 评测口径与基线。
- 某一维度对某篇作品没有意义（例如没有证明），写 `n/a`，不硬凑。团队工作流 `team-read.js` 的 prompt 已允许这样写。
- digest 的字段名不变（改的是含义，不是键）：比如社会科学团队的 `proof_devices` 放识别策略、`experiments` 放数据与实证结果。`verify_card_quotes.py`、`mark_read_from_cards.py` 和汇总工作流按字段名读 digest，改了键它们就读不到。

### 卡片格式

```markdown
### [序号] 标题（venue 年份，arXiv/DOI）
**角色**: core / contrast / supplement · **合作者**: … · **在研究轨迹中的位置**: …

- **D1 问题与切口**: …（页码/章节）
  - 可迁移手法: …
- **D2 核心想法**: …
  - 可迁移手法: …
- …（只写本批意图选中的维度）

**方法关联**: 佐证 SKILL.md 的 Method N（实践证据 ✅）/ 与 Method M 矛盾（变体 ⚠）/ 新模式候选（记入候选池）
**原文摘录**（≤2句，带页码）: "…"
```

规则：
- 每条都带页码或章节号；摘录只用原文，不转述成引号
- 看不懂或没读到的部分写「未读」，不猜

---

## 三、汇总回 SKILL.md：保守更新

深读几十上百篇论文，最大的风险不是漏读，而是把SKILL.md写肿、写散。汇总时守住以下规则：

1. **只追加、不覆盖**：卡片只往 `07-paper-cards.md` 追加。新卡片与旧结论矛盾 → 标为「变体」，不删旧的
2. **已有方法只补证据**：卡片佐证了已有的 Method N → 更新它的「实践」证据和言行一致标注，不新增方法
3. **新方法的门槛**：同一模式在 **≥3篇** 不同论文的卡片里出现、且通过四重验证（见 `research-extraction-framework.md` 第三节），才进核心研究方法；否则留在候选池
4. **拒绝无增益的更新**：如果现有方法已经覆盖、或解释力更强，就拒绝更新，哪怕新材料很多。判断标准是框架的融贯性和解释力，不是新旧
5. **来源可追溯**：SKILL.md 里每条新增证据都指向卡片序号

汇总完成后重跑 `python3 scripts/quality_check.py <SKILL.md>`，并更新 `references/sources/RESOURCES.md`。

---

## 四、卡片文件布局（实际采用）

`product/dfo-team` 五个研究Skill的深读（2026-09）用的是下面的布局，后续深读照此执行：

```
references/research/
├── cards/
│   ├── <批次>.md                 # 一个阅读批次的全部卡片（给人读）
│   └── <批次>.digest.json        # 同一批卡片的机读版（给脚本读）
├── 07-paper-cards.md             # 卡片索引：每篇作品一行（阅读深度、所在批次文件、方法关联、一句话贡献）
└── 08-deep-reading-synthesis.md  # 汇总：第三节的保守更新先在这里写成提案，再改 SKILL.md
```

- **批次名**由 `plan_reading_batches.py` 生成，首字母是批次类型：
  - `c`：core
  - `s`：supplement
  - `b`：book，超过150页，按章读
  - `a`：abstract，没有全文，只写摘要级或元数据级卡片
  - `t`：talk，演讲录像的转写稿（`T` 行），按时长装箱，见第五节

  第1轮的批次名形如 `c01`，之后各轮形如 `c2-01`、`a2-03`、`s4-01`……（`--round N` 决定中间的数字）。
  - **增量**（`team-increment.js`，T4）接着已有的轮次编号：成员已有卡片最高到第4轮，增量就是第5轮，批次名形如 `c5-01`、`a5-01`。增量工作流用 `--core-ids` 把新条目定为 core，所以有文本、不到150页的书的开放部分（`B` 条目）落进 `c` 批次，没有文本的落进 `a` 批次。
  - **手工命名的批次**也可以，只要批次文件开头写清是什么。DFO 团队的书的开放部分是在有增量工作流之前手工读的，四位书作者各有一个 `k01`；`team-synthesize.js` 按批次文件开头识别它们。
  - 每轮用新的 `--round` 编号，否则批次名会和已有的卡片文件撞名（`team-read.js` 默认跳过已有卡片的批次）；还在读的轮次的计划要 `--exclude`，同一篇作品才不会被派两次（见 `research-extraction-framework.md` 第十二节）。用 `plan_reading_batches.py … --out-dir <scratch>` 时这两件事都自动做：轮次取已有计划和已有卡片批次的最大轮次加 1，scratch 里其他轮的计划自动排除。
- **作品 ID**（`works.json` 与 INDEX.md 里的 ID，卡片按它引用；`scripts/validate_works.py` 只认下面这些字母，别的字母要加 `--extra-id-letters`）：
  - `S`：Google Scholar 条目，按 Scholar 引用排序编号
  - `D`：Scholar 上没有、只在 DBLP / Crossref 等书目库里的作品
  - `H`：只在作者主页或简历上的作品
  - `R`：机构报告系列里对不上 Scholar 条目的报告
  - `X`：关于本人的外部文献：访谈、口述史、回忆录
  - `B`：书的开放部分，见下一条
  - `T`：本人出声的录音录像：报告、讲座、panel、播客、录音访谈、口述史录音（见第五节）。`X` 仍是关于本人的文字材料
- **`B` 条目只收合法开放的部分**：出版社或作者公开的目录、前言等前页、样章、勘误、增补，以及能公开读到的已发表书评。书的正文不开放就不读，不用影子图书馆。每条在 `works.json` 里带一个 `note`，写明是什么、是谁的话、怎么读：
  - **书评是书评人的话**，卡片按书评人的视角写（「书评人认为……」），不当作者本人的方法证据；它进同行批评（`05-peer-critique.md`）。
  - **目录只读标题**：可以推断全书结构（先讲什么、什么单独成章、什么没写），推断要标明；不编章节内容。
  - `team_status.py` 把 `B` 条目单独计入 Book material 列，不算进研究作品。
- **批次文件开头**写第一节的三行意图，再加一行「文件页码与印刷页码的对应」。页码一律用抽取文本里的 `[[page N]]` 标记。
- **卡片**按第二节的格式写，一篇一张。标题行后注明这篇读到什么深度：全文、部分、摘要、元数据，或无法读取。
- **`07-paper-cards.md`** 只做索引，每张卡片一行，内容取自 digest 字段（id、year、title、read_level、批次文件、method_links、contribution）。团队模式里由 `team-synthesize.js`（T3.6）用 python 从全部 digest 生成，`team-increment.js`（T4）给新卡片按原格式加行；手动深读时照相邻行的格式按 digest 写一行，卡片改了就同步改这一行。第三节的「只追加」在这种布局下，指的是往 `cards/` 追加新的批次文件，不改旧卡片。

### digest.json 字段

每个 `<批次>.digest.json` 是一个数组，每张卡片对应一个对象：

| 字段 | 类型 | 含义 |
|------|------|------|
| `id` | 字符串 | INDEX.md 里的 ID（如 `S012`） |
| `year`、`title` | 字符串 | 年份、标题 |
| `read_level` | 字符串 | `full` / `partial` / `abstract` / `metadata` / `unreadable` |
| `contribution` | 字符串 | 一句话贡献（07索引用） |
| `problem_entry` | 字符串 | D1 问题与切口 |
| `key_idea` | 字符串 | D2 核心想法 |
| `assumptions` | 字符串 | D3 假设与模型 |
| `proof_devices` | 字符串数组 | D4 证明手法，每条带页码 |
| `experiments` | 字符串 | D5 数值实验 |
| `positioning` | 字符串 | D6 文献定位 |
| `writing` | 字符串 | D7 写作与修辞 |
| `limits_future` | 字符串 | D8 局限与未来方向 |
| `method_links` | 对象数组 | `{method, relation, note, pages}`。relation 为 `evidence`（佐证）、`variant`（变体）或 `contradiction`（矛盾） |
| `new_pattern_candidates` | 对象数组 | `{pattern, evidence, pages}`，进候选池 |
| `transferable` | 字符串数组 | 可迁移手法 |
| `coauthors` | 字符串 | 合作者 |
| `quotes` | 对象数组 | `{text, page}`，原文摘录，最多2条 |

没读到的维度留空字符串或空数组，不猜。

`python3 scripts/mark_read_from_cards.py <skill目录>` 按 `read_level` 回填 INDEX.md 的 Read 列。同一篇有多张卡片时，取读得最深的一张。对应关系：

| `read_level` | Read 列 |
|---|---|
| `full` | `carded` |
| `partial` | `skimmed` |
| `abstract` | `abstract` |
| `metadata` | `metadata` |
| `unreadable` | `unreadable` |

### 摘录规则（硬性）

- `quotes[].text` 必须逐字取自抽取文本 `references/sources/papers/txt/<ID>-*.txt` 或 `abstracts.json`。`page` 用 `[[page N]]` 的页码。
- 演讲（`T` 行）的摘录写 `{"text", "t": "12:34"}`，取自转写稿，时间用 `[[t M:SS]]` 标记；自动字幕听错的词只在方括号里更正。脚本另查时间（见第五节）。
- 每写完一批，就跑 `python3 scripts/verify_card_quotes.py <skill目录>`。脚本比较前会统一 Unicode、连字、行末断词、引号、破折号和空白。
- 报 `NOT FOUND` 的摘录，要么改成原文，要么去掉引号改为转述。
- **全部通过才进入第三节的汇总。** DFO团队的1,139条摘录全部逐字通过。

### 引用规则（硬性）

SKILL.md、`09-evidence-ledger.md`、`technique-catalog.md`、学生模式文件和 `08` 里引用卡片的写法，以及 `scripts/check_citations.py` 查什么：

- 写法：`[S012 p. 9]`、`[S012 pp. 3, 8–9]`、`[card S012, pp. 20–21]`、`[cards S023, pp. 17–19; S104, pp. 26–30]`；圆桌里带成员：`[michael-powell card S093 pp. 3–4]`。页码是读的那个文件的 `[[page N]]` 页。
- 演讲（`T` 行）按时间引：`[T003 12:34]`、`[T003 12:34–15:10]`、`[T003 1:02:15]`、`[card T003, 12:34; S012 p. 9]`；时间不超过 INDEX.md 里的时长（Pages 列写 `48 min`），只引自读过的卡片（full / partial）；演讲引页码算错（`page-on-talk`）。
- **页码只引自读过全文的卡片**（read_level `full` / `partial`）。摘要级、元数据级、unreadable 的卡片只能引 ID，不能引页。
- **页码不超过** INDEX.md 的 Pages（读的就是那个文件）。
- **读的是替代版本**（技术报告版、预印本、后一版手册；索引里那个文件读不了或不是这篇）时写成**版本引用**：`[S025 TR pp. 3–12]`、`[S133 v2.0 p. 1]`、`[S012 arXiv pp. 4–5]`，卡片正文要写明读的是哪个版本（同一个词）。更规范的做法是把替代版本登记成自己的作品行（`R`、`D` 条目）再读。
- 引用的 ID 必须有卡片。只是说明「哪些行被排除」可以提 Role=skip 的 ID，但不带页码。
- 每次改动这些文件之后跑 `python3 scripts/check_citations.py <skill目录>`，0 problems 才往下走（`team_check.py` 的交付闸门里也查）。它证明的是「引得到」；「卡片真这么说」靠抽审：`scripts/audit_claims.py`，协议见 [claim-audit.md](claim-audit.md)。

---

## 五、演讲卡片（`T` 行：报告、讲座、panel、播客、录音访谈）

论文给的是他**做**了什么；演讲给的是他**说**了什么：为什么做这个问题、哪条路试过不通、怎么看别的方法和别的人、给学生的建议、对领域的预测，以及被追问时怎么想。很多在论文里找不到。2026-12 起深读档把本人出声的录像当作品读：编号 `T`，有转写稿、卡片、逐字摘录和带时间的引用，和论文一样过闸门。

### 怎么拿到

1. **找候选**：`python3 scripts/find_talks.py <成员目录> --out <scratch>/talks-<slug>.json`（用 yt-dlp 按几种问法搜 YouTube，标出标题里有没有他的姓、是否已登记、是否太短）。YouTube 之外的录像库（Simons、IPAM、Fields、BIRS、ICERM、SLMath、INFORMS / SIAM / ISMP 的大会报告、暑期学校、「Subject to」等访谈节目、口述史项目、本人主页的报告列表）另外找。脚本不判断讲者是谁。
2. **核对讲者**：标题、视频描述（`yt-dlp -J --skip-download <url>`）、频道或活动页要显示他是讲者、panel 成员或受访者。别人讲他的方法、同名的人、几分钟的片段不登记（片段里有明确表态的除外）。同一场报告传了两次的，登记一条，另一条 `dup_of`。
3. **登记 `T` 行**：kind `talk`（播客、访谈、口述史用 `interview`），venue 写场合（如 `ICM 2026 invited lecture`），urls 第一项是录像链接，`note` 写这是什么、谁的声音、问答从几分开始。`validate_works.py` 查 kind 和链接。
4. **取字幕**：`python3 scripts/acquire_talks.py <成员目录> --only <T 编号>`。优先人工上传的字幕，其次原声自动识别（`<语言>-orig`），再次与原声同语言的自动字幕；**机器翻译的字幕不用**（YouTube 给每个视频挂着几十种翻译轨）。它把原始字幕存到 `talks/`，把带 `[[t M:SS]]` 标记的转写稿写到 `papers/txt/<slug>.txt`（与论文同目录、同命名），在这一行写 `"talk"`（字幕种类、语言、时长、视频 ID、频道、上传日期）。没有可用字幕的记 `no-captions`；活动或节目自己发布的文字稿，加上时间标记后用 `--file <ID>=<路径>` 给。
5. **建索引、切批**：`acquire_fulltexts.py --only <T 编号>`（INDEX 行 Kind `talk`，Source `captions` / `auto-captions` / `manual`，Pages 写时长 `48 min`），`plan_reading_batches.py`（`T` 行定 core，进 `t` 批次，每批 ≤180 分钟、≤4 场；没有转写稿的进摘要批次，只写元数据级卡片）。

原始字幕和转写稿都和 PDF 一样不进 git（`.gitignore` 排除 `talks/*.vtt`、`talks/*.srt` 和 `papers/txt/`）。

### 读法与卡片

- **整场读完**，问答部分在内。转写稿开头的 `# ` 行写着标题、URL、频道、字幕种类、时长和提醒。
- **先核对讲者**：从主持人的介绍、自我介绍和内容确认是他在讲；panel 和访谈里只在上下文清楚时把一段话算到他名下，不清楚写「讲者不明」。不是他在讲：卡片标 `unreadable`，problems 写 `WRONG-TEXT <ID>`（之后在 INDEX 里把 Role 改成 skip 或删掉这一行）。
- **维度照 D1–D8，按演讲的含义读**（`team.json` 的 `card_dimensions` 有设定时仍以它为准；digest 字段名不变）：

| 维度 | 演讲里读什么 |
|------|-------------|
| D1 问题与切口 | 他自己讲的动机和来历：谁提的、哪个应用逼出来的、什么让他困惑 |
| D2 核心想法 | 对这群听众怎么讲这个想法：强调什么、用什么直觉或图 |
| D3 假设与模型 | 当众承认的前提和局限：方法在哪里失效、哪些话不敢说 |
| D4 讲解手法 | 类比、例子、图、证明梗概（digest 字段 `proof_devices`） |
| D5 结果与轶事 | 演讲里提到的结果、试过不通的路、随口说的数字（digest 字段 `experiments`） |
| D6 定位 | 对别的方法、别的群体、别的人的看法，原话归属要准 |
| D7 表达 | 报告的结构、反复出现的说法、怎么回答提问 |
| D8 局限与未来 | 开放问题、预测、给学生或领域的建议、他说自己改变过看法的地方 |

  问答单独记一行：被追问时的回答往往比准备好的部分更接近他真实的思路。
- **位置写时间，不写页码**：每条都带最近的 `[[t M:SS]]` 标记的时间（`12:34` 或 `12:34–15:10`）；卡片标题写场合和 URL：`### T003 · <标题>（<场合> <年份>，<URL>）`；digest 的 `quotes` 写 `{"text", "t"}`，`method_links[].pages` 写时间。
- **字幕会听错**：转写稿头部的 `Captions` 一行说明是人工上传还是自动识别。自动识别常把人名和术语听错（如把 Santanu Dey 听成 "shantanu day"、convexification 听成 "complexification"）。摘录照转写稿原样抄，听错的词只在方括号里更正（`"the [L-BFGS] update"`）；`verify_card_quotes.py` 跳过方括号里的字，其余部分要逐字找到，并查 `t`：同样的话出现几次就看几处，有一处所在那一段（最后一段到时长为止）前后各放宽 90 秒能包含 `t` 就过。全是非拉丁字母的摘录（如中文字幕）只认逐字匹配。优先选字幕明显没错的句子；不把乱码当他的原话。字幕没对过音频：Skill 的诚实边界要写明这一点。
- **读到什么程度**：full = 整场；partial = 一部分（写哪几分钟）；unreadable = 讲者不对，或转写稿乱到没法读（problems 写 `RECAPTION <ID>`：要换一条字幕或手给文字稿）。

### 证据的分量

- 演讲是**本人主张**（stated），论文和代码是**实践**（practice）。演讲讲到 Skill 已有的 Method N，算它的 Stated 证据；演讲和论文做法不一致，记为矛盾或言行差异，照实写，不替他调和。
- **单靠演讲不升级方法**：新的核心方法仍要 ≥3 篇不同作品并过四重验证，其中至少要有论文里的实践；只有演讲支持的说法留在候选池，或写成 Stated 证据、研究品味、建议。
- 引用照第四节的引用规则：`[T003 12:34]`；`check_citations.py` 查时间不超过时长、卡片读过全文；`check_ledger.py` 精简时查时间没丢；`audit_claims.py` 抽审时也抽带时间的声明。

