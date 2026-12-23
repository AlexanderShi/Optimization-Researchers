# 蒸馏记录

## 2026-12-22 (52) · 飞轮题库补进 13 道求解器开发决策题，LP、NLP、MILP 分开

- 用户要求给飞轮补决策题，三类分开。分支 `decision-cases`，从 main `b61cfb8` 开出。没有新蒸馏，没有改任何 skill。用户 2026-12-22 批准合入 main 并推送。
- **题目。** `scripts/answer_eval/cases/decisions-{lp,nlp,milp}`：LP 4 道、NLP 4 道、MILP 5 道，覆盖 12 位研究者，每道 3 到 4 条是非判据。题目取材于求解器开发中的决策，情节和数字都重新设定过，判据写明正确判断要满足什么。「我们」只是提问口吻，不指任何具体产品。题库从 5 组 14 题增加到 17 组 27 题，有题的 skill 从 2 个增加到 14 个。
- **旧版先考。** 带 skill 和不带各答一份，两位评审逐条判：带 skill 通过 46/47，不带 45/47。没有暴露失误，按规则登记为回归题（`guard`）。作答和评审用的是定稿前的题面和判据。定稿时换掉了 MILP2 的一条判据，改了 LP4 的补丁，另有几条判据改写过，所以这些分数不能直接当作现在这版题的成绩。
- **队列证据。** F-006：13 份带 skill 的回答全都带读者查不到的内部编号，不带的没有。F-004：另用一批新题比过，圆桌在单个会话里模拟，和直接作答多半没有可测的差别；例外是 MILP 的预测题，圆桌的误差大约低四分之一。标题也随之改过。F-007、F-013 也补了一句。
- **检查。** 单元测试飞轮、丢失检查和安装三组 56 项全过。七队 team_check 0 失败，703 份文档 0 断链，48 个技能 278 条触发语无冲突，回答标准 46 个一致。没参与出题的人把题面里的数字重算了一遍，也逐条读了判据。
- **没做的。** 题面定稿之后没有再作答一遍。这批题对现在的模型偏容易，拉不开带和不带 skill 的差距，只能看有没有退步。
- **运行教训。** 数字对得上不等于题目没毛病。请没参与出题的人逐条读判据，查出十几处：题面没问却要求回答，要求过严会判错内行的答法，例子和前一条判据矛盾，一句话里塞了两个要求。都改了。

## 2026-12-22 (51) · 飞轮第二次自查：其余 40 个 skill 和自己的出处对过一遍，257 处改正

- 用户原话「把剩下的没查过的skill都跑一圈飞轮」。分支 `flywheel-scan-rest`，从 main `6485d35` 开出。没有新蒸馏。用户 2026-12-22 批准合入 main、推送，并装到本机的 Claude Code（43 个更新，4 个本来就是最新）。
- **自查。** 40 个 skill 由 43 位读者把正文和自己的卡片、账本、笔记对了一遍，提出 350 处疑点，独立的反驳者留下 256 处，其中 161 处会让照着做的人做出不同决定。MINLP 圆桌一处也没有。最常见的来由和第一次一样：压缩原文时丢了条件、例外或范围。例如 Scheinberg 的概率门槛 p > 1/(m + 1) 只在函数值精确时成立，写成了通用规则；Bertsimas 的静态鲁棒解 2 倍界只对右端项不确定的覆盖型两阶段问题成立，写成了一般结论；DFO 语料把 √d 的速率差说成评估次数差 √d 倍，折算后是 d 倍；开发圆桌把「关掉时间变 1.13 倍」写成「打开省 13%」。
- **修订。** 41 个 skill 各走一轮（39 个有问题的，加上第 (50) 条遗留的 Galabova 和这次查出的 Achterberg 圆桌卡），257 处采用，1 处（F-223）核对后不成立。归档 `scripts/answer_eval/runs/2026-12-22-f-*`。34 个成员和语料 skill 由写手修、每改一遍换人复读；七个圆桌、理事会和总入口由操作者照成员改后的说法改。两份封闭语料先改语料条目再改 SKILL.md，语料版本改为 `690f5d2`，更正处没有重新做 G7 抽审。
- **同一个错在别处的副本。** 修订会话这次要列出别的 skill、圆桌和团队页里重复的同一个错。据此又改了 11 位成员、MINLP 圆桌、两份团队页和三份研究者档案，例如「默认设置会自己关闭」在 MILP 圆桌和团队 README 里还各有一份。
- **收尾。** 三遍复读之后 34 个里 28 个还有意见（22 处较重，74 处较轻），处理完又请 15 位没参与过的人只核对收尾这一段的改动，查出 36 处（4 处较重），全部改正。较重的有：把一句转述放进引号当原话，把没有导数时的做法记到论文名下。Bixby、Lübbecke、Ye 三位另有单独核对，共 6 处，也改了。
- **工具。** `flywheel.py scan` 把特别长的 skill 分给几位读者（Bertsimas 的正文约 48 万字符，分给四位），没对到的条目记进 `scanned.json`，下次从那里开始。修订会话会拿到本机已有的论文全文路径（只写进轮次目录，不进归档），封闭语料多一道 `distill_check.py --strict-stale`。`team-improve.js` 的修订阶段改为正文一处只补一句、第二遍起只读新改的句子，报告里单列「不成立的条目」和「别处的副本」。`test_flywheel.py` 26 项。
- **检查。** 41 个候选都过了 `flywheel.py candidate` 的闸门，删减逐条申报。七队 team_check 0 失败，703 份文档 0 断链，48 个技能 278 条触发语无冲突，回答标准 46 个一致，两份封闭语料在 `--strict-stale` 下 0 ✗。单元测试飞轮、丢失检查和安装三组 56 项，MILP 组 47 项，导出与账本搬移两组，全过。`selftest.sh product/dfo-team` 全过。新提交里没有本机路径、用户名或私有项目名。
- **没做的。** 40 个 skill 都还有没打开卡片核对的条目，清单在 `scanned.json`；改过的 41 个按规则也要再查一遍。队列里 F-002 到 F-006 仍要先写开发题才能盲测。新的修订做法还没有成批跑过。
- **运行教训。**
  - 用量估错了。按上次每个 65 万到 160 万估算，实际每个约 300 万，修订共约 1 亿 token，跑满一周的用量，13 个子会话中途失败。贵在每遍都请新人通读，他们对着原文提出补充，补充又引来下一遍的意见。先修三五个量出单价，再决定一次放多少。
  - 中断时写手多半已经改完，只差收尾：四个停在半路的 skill，逐条对过最后一遍意见后都可以直接用。
  - 两位会话搜索时把 `--include` 写在 `--exclude` 后面，屏幕上打出了 Achterberg 封存文件的几行。内容没有进 skill，提示里已写明先后顺序。以后拿那几道封存题测 Achterberg 要当作已经公开。
  - 操作者的临时脚本目录里有一个 `queue.py`，和标准库重名，被误加载后覆盖了工作区的 `queue.json`，从提交恢复。临时脚本不要和标准库同名。
- 执行使用 Claude Code（Opus 5.6）及独立的自查、反驳、修订、复读和核对会话，子会话合计约 1.32 亿 token：自查 2,300 万，修订 1.02 亿，收尾和核对约 720 万。

## 2026-12-21 (50) · 技能飞轮：自查出处、重现失误、盲测、判定连成一圈；内容只增不缩由脚本把关

- 用户原话「给optimization-researchers设计一个飞轮能够不断提升这些个skill 上次解决了为了应对不断被压缩的问题也优化一下」。分支 `skill-flywheel`（worktree `../Optimization-Researchers-flywheel`），从 main `96c9f28` 开出。没有新蒸馏。用户 2026-12-22 批准合入 main、推送，并装到本机的 Claude Code。
- **原来为什么转不动。** 2026-11-29 起的改进流程只有一段说明，跑过两轮，零采用。七位只读调查员（只看开放文件）查出的原因：
  - Powell 那一轮要求候选在留出题上严格胜过旧版，旧版在那道题上已经 5/5，任何候选都不可能通过。
  - 题目先饱和后花钱：第 (45) 条的 12 道新题三版几乎全部满分，没有「旧版先考一遍」这一步。
  - 盲测查出的错不回流，遗留事项散在 49 条日志的「没做的」里，没有队列。
- **飞轮。** 协议 [flywheel/README.md](../flywheel/README.md)（有英文版），入口「转一圈飞轮」。`scripts/flywheel.py` 排队、冻结版本、匿名打包、判定、归档，状态全在磁盘上；`scripts/workflows/team-improve.js` 跑自查、作答、盲评、出题、修订。两种错两种修法：正文和自己的出处矛盾的，对着出处修，不盲测；回答的毛病才盲测，目标题要测同一机理、先考旧版，评审逐条判是非并能看到作答会话真正执行过的命令。队列起始 26 条（`flywheel/queue.json`），题库 4 组 10 题（`flywheel/cases.json`）。
- **第一次自查，六个 skill 随后修好（2026-12-22 采用）。** 7 个 skill 各由一位读者把正文和自己的卡片、账本对一遍，提出 32 处矛盾，两位反驳者留下 24 处（Gamrath 0 处）。六个 skill 各走一轮：写手、复核、收尾三人对着原文修，操作者看过差异才提交，全部过闸门后采用。合并之前，六位没参与过的读者又打开原文逐句复读了一遍，另改 10 处，最要紧的一处是开发圆桌的分歧线还留着旧说法。修订阶段因此改成每改一遍都换人复读，读到没有意见为止。归档 `scripts/answer_eval/runs/2026-12-21-f-027`、`-032`、`-034`、`-040`、`-044`、`-045`。
  - 修 Achterberg（5 处）和 Powell（6 处）的两组会话各自查出，多数错误是同一个来由：压缩原文时丢掉了让那句话成立的条件、例外或范围。例如只对两个子集用的筛选规则写成对全部实例生效，「运行中不试短步」漏了结束时那一步例外。
  - 修订会话还找到同一个错的其他副本。开发队 DEEP-READING.md 的两句当场改了，另外三处进了队列（F-051 到 F-053）。
- **第一圈盲测停在动手之前。** F-001（Powell 的终止半径）：原题重测，带 skill 三份错两份，不带 skill 三份全错，失误还在。换成同一机理的题，公开的 4 道旧版对 3 道，独立出题者新写的 4 道也对 3 道，旧版两次都对了四分之三，按规则停手，条目搁置。这条规则不是开圈前定的：开圈时的版本要旧版全对才停，圈中复核之后改成对 3 道就停（见归档 `round.json` 的 note），按原来的规则这一圈会继续到修订。新题里没过的那一份是拒绝先填一个数，判断本身没错。归档 `scripts/answer_eval/runs/2026-12-21-f-001`。盲测的「修订后新旧对比」这一段只用编造的裁决走通过，还没有真实跑过。
- **为什么要两条路。** 在副本里故意把 Powell 的初始半径规则改错，又故意加一条「首答不给数值」，六份带 skill 的回答全都没有照做，还指出那句话和 skill 自己引的原文矛盾。单句的错靠盲测查不出来，要对着出处查。作答会话发现的矛盾现在也收进归档（`noticed.md`）。
- **压缩问题的续作。** 第 (41)–(46) 条解决了「写满后往哪放」，还剩两处：
  - **删减没有闸门发现。** 在副本里逐项植入删改：一条启发式、一个组件条目、一整节、2,783 词无引文正文，T4 的全部闸门照样通过。新增 `scripts/check_loss.py`，拿每个旧句子到新文本里找对应的话，整句没了、被截短、少了或换了数字、出处、符号、限定语，或只剩在没人会读到的文件里，都要放回去或写明理由和出处，长度不是理由。
  - **第一版闸门自己就漏了压缩。** 它拿改过的句子和整个新段落比，只要丢的不是数字或限定语，截掉四成的词也算「改写」。独立复核用真实删改 `70244df` 查出这一点：当时被压掉、后来补回的 13 处里它只报了 4 处；逐个去掉 7,677 个英文否定和限定词，漏 14%，中文漏 33%。重写成逐句对位，又由两位审查者专门攻击一轮（漏掉加了新从句就看不见的丢词、√ 和「或」、引用截短后的原句就能过关等 17 条，都改了）。现在在 10 个真实文件里逐处试：3,066 处小损失漏 2 处，754 处无损改动没有误报；把 453 处藏进四次真实的大改，漏 1 处（新文本另有同义的话）。两次纯搬动（`f34c611`、`7b08ded`）仍报 0，`70244df` 从 37 处变成 79 处。
  - **写满后要等人迁移。** 新增 `skill_layout.py ensure`，动笔前自动原样搬动或分页。在副本上对最满的 Audet（12,753 词）跑一次，腾出 3,016 词，丢失 0 处，quality 12/12，引用 0 问题。顺带修好两位成员（Berthold、Perregaard）不能迁移、拆页时盖掉手写导航文字这两处。没有替任何成员迁移，留到下次加内容时。
  - 飞轮的候选、T4 与 T3.8 都必须过 `check_loss.py`；T3.6 首次深读会有上百条变化，清单交复核员逐条看。
- **安装。** `skills.py --pack` 是给别人用的包，会去掉 MILP 几位的论文卡片和笔记，拿它装本机等于又压缩一次。新增 `skills.py --install`：除封存题外全部装上，跨队链接改成同级目录，旧副本挪开不删。`flywheel.py status` 改为和装出来的样子比，不再把改写过的链接报成落后。
- **试过又撤回的：续读提示。** 对话被压缩后，每个用过的 skill 只带回开头 20,000 个字符，圆桌的后半段流程和研究者的方法都不在内，于是给 44 个入口加了一段「重读文件」的提示。按真实压缩记录的格式做对照：DFO 圆桌、LP 圆桌、Powell，有提示和没提示各 3 个会话。第一次统计说没提示的圆桌只有 1/3 重读，是识别规则漏了 `sed` 和 `awk`。逐条核对命令后，12 个圆桌会话全部重读了剩下的部分，6 个 Powell 会话重读了 62%–100%，因为 Claude Code 自己会附一句可以用 Read 重读。提示只让 DFO 圆桌多了一段开场复述，不值得改 44 个文件，全部撤掉。
- **检查。** `selftest.sh product/dfo-team` 全过（含 `test_check_loss.py` 21 项、`test_flywheel.py` 23 项）。七队 team_check 0 失败。699 份文档 0 断链，48 个技能 278 条触发语无冲突，回答标准 46 个一致。第一版另由四位复核者分头查过判定、闸门、工作流接入和文档，共 64 条意见，已处理。合并前又请人查了最后写的脚本（11 处，多在收自查结果和归档这两步，例如一份坏报告会让整次自查白跑）和将要公开的全部提交（没有私有内容，4 处说过头的话），都改了。
- **没做的。** 还有 40 个 skill 没自查。队列里 F-002 到 F-006 要先写开发题才能盲测。圆桌和 Lead 在作答会话里只能单模型模拟。Codex 用的 `~/.agents/skills` 没有动。两份根 README 里更早写进去的本机路径没有动。
- **运行教训。** 闸门要请人来攻：自己种的 49 处删改报出 47 处，看着很好，外人一试漏掉一到三成。作答会话用 max 强度会为一道题跑半小时数值试验并占满 CPU，固定用 high，只许一分钟内的小计算；出题也一样，要跑模拟才能定的题不要。出题会话的返回值会把封存题带回主会话，只回传数量。副本里种错做对照时，git 历史会泄底，要新建仓库。
- 执行使用 Claude Code（Opus 5.6）及独立的调查、复核、出题、作答、评审、自查和修订会话，合计约 2,000 万 token，其中自查 310 万，六个 skill 的修订约 700 万，盲测一圈约 275 万。

## 2026-12-16 (49) · 合并本地 main 后的检索、章节阅读和工程包验证

- 合入本地 `d99b920` 的 15 个提交。现在有 36 位研究者、7 个圆桌、1 个总入口、1 个工程技能和 2 个封闭语料技能。Perregaard 和 Berthold 已有完整技能，开发圆桌按四位成员和客座 Achterberg 入座。第 (48) 条的缺席说明仅适用于合并前。
- 对照 `d99b920` 逐一核对 45 个产品入口。原触发短语均保留，描述总长由 36,441 降至 17,974 字符。除描述与两份布局的导航表外，研究正文、手册和分文件清单中的分配与重组信息保持不变。
- `scripts/skills.py` 优先识别完整名称或触发语，区分团队、封闭语料、圆桌和工程入口。`--read` 按标题、锚点或唯一前缀读取章节。通用目录包和 MILP 专用 ZIP 共用工程文件清单规则，保留脚本与样例，修正公开资料的相对链接。目录包读取 Git 已跟踪文件的工作区版本，ZIP 读取 HEAD。
- 七组 team_check 全部通过。46 个适用入口的回答标准一致，独立工程入口跳过。使用 PySCIPOpt 6.3.0 跑 `python -X utf8 -m unittest discover -s tests`，62 项通过。47 个导出入口与两个项目入口通过 quick_validate。完整目录包运行 `check_links.py --strict --no-default-excludes`，993 个文件无断链。另验独立工程包、Powell、Bertsimas、MILP 圆桌和非线性圆桌包，均无断链。验证范围为程序、结构与检索，未做真实客户端自动选取或答复质量盲测。

## 2026-12-16 (48) · 研究技能的选择、分文件和导出（合入本地 main 前，以 8661dd7 为基线）

- 本次调整使用入口，未新增研究结论或重跑蒸馏。Codex 和 Claude Code 共用选用规则，蒸馏说明移到项目技能的 `references/maintenance.md`。中英文首页按问题列出总入口、圆桌和封闭语料技能。
- `product/` 下 42 个描述按 `check_triggers.description` 统计，从 35,177 字符降到 16,813 字符。逐个对比 `8661dd7`，原触发短语全部保留。MILP 开发圆桌的成员说明和首次声明改为只让已有技能的三人入座。未改研究者方法、证据或回答标准。
- Bertsimas 与 Achterberg 用 `skill_layout.py migrate` 分文件，随后精简 Parts Map。按 `answer_standard.py --words`，两人的入口分别从 13,001 降到 10,412 预算词、12,157 降到 9,655 预算词。重新合并后，两份 SKILL.md 除头部描述外的正文及 Achterberg 整份手册与原提交逐字节一致。两人分别有 4 和 13 个分文件，15 和 24 个指针通过检查。Achterberg 的 c3-01 卡片原有两个未入库 PDF 链接，仍需本地全文。
- `scripts/skills.py` 从现有入口和 team.json 解析成员、客座、代表团和总入口依赖。五项 `scripts/test_skills.py` 测试通过。临时导出的 44 个技能与两个仓库入口均通过 skill-creator 的 quick_validate。完整包按 `check_links.py --strict` 的默认排除范围检查 529 个文件，0 断链。另测 Powell、Bertsimas、MILP 圆桌和非线性圆桌独立包，均为 0 断链。
- `check_triggers.py` 默认范围内 259 个短语无冲突，`answer_standard.py --check` 44 个通过。七组 team_check 中六组通过，MILP 开发组仍有 Perregaard 和 Berthold 两个 T0 脚手架引起的四项失败。两份封闭语料的机械检查均无错误，DFO 有 7 条警告，NLP 有 4 条。未在新客户端会话中测试自动选取，也未做回答质量盲测。

## 2026-12-12 (47) · MILP Developer 四人增量、回代与冲突证明回放

- 用户原话「继续强化MILP Developer的技能 没蒸馏的继续蒸馏」。沿用第 45 条的 `milp-solver-practice` 工作树，以 `74aae7c` 为阅读基线。按 team-kit 深读档手工做 T4 与 T3.8。`720bd79` 补读四位成员并更新手册、圆桌和工程入口。合入本地 main 的 `6003a6b` 后又核对团队路由、证据与分歧，`b17cf75` 补入子问题未决时的处理和整除性回归。未改另一个 checkout 上的 MINLP 工作。
- **新增证据。** [阅读增量与出处](../product/milp-developer-team/DEEP-READING.md#increment-2026-12-12)按每人去重，合著可跨成员重复。125 → 131 项，全文或部分阅读 72 → 82 项，其中全文 63、部分 19。仍有摘要 23、题录 6，另跳过 20 项，七份有卡的录音另计。Berthold 加 R005 部分和 R006–R009 全文，覆盖局部学习、受限原始积分、树内分离、可行性泵和冲突消解。Perregaard 补 D005 全文及 D001、D003 TR、D010 TR 选页，核对二次算界、重启时未完搜索域及组合调参。D001、D005 有重复实验。Rothberg 新读 X001 中本人回顾，区分获取 LP 的成本和错误固定，出版方网页与 PDF 核对，直接下载返回 403，未留原文或摘录。D040、D042 仍仅摘要。Gamrath 重读 H012 选页，分清辅助问题限制与真实分支，附表 459 组中 331 组有精确整数且复算一致，另 128 组数字缩写，未作相等断言。
- **抽审。** 两位独立审查者按卡片核对改动中的 63 项，另裁决一处分歧。初判充分支持 57、部分支持 6、无支持及无法核对均为 0。四份 `10-claim-audit.md` 保留初判和修订。另两人复核涉及六项修正及相邻叙述的八处引证，七处通过，含原六项。剩下 R008 旧目标的排序依据经裁决后对原文第 9 页补入卡片与摘要。独立复核发现使用手册仍未写清取前两名，已将按全部约束违反量之和取最小两项的条件写入手册并复核一致。 未重跑历史封存题，未作普遍效果或求解速度提升的推断。
- **实现与试用。** [中文指南](../product/milp-developer-team/milp-solver-developer/references/quickstart-zh.md)给出回放命令。有限整数枚举定位最优值 7 不变而最优解从 2 个变成 1 个的步骤。独立试用另外构造了消元丢失奇偶约束、最大化撤回目标界两题，均能定位。对偶脚本依赖完整导出行列和适用条件。PySCIPOpt 6.3.0 / SCIP 10.0.2 / SoPlex 8.0.2 的真实 LP 回调给出射线 (1, −1)，放宽上界后余量 1 → 0，恢复可行点 (1, 2, 1)。对过 SCIP 源文件与 `b8eaf989` 的对象哈希，没有编译 C 库。独立代码复查发现积分 5.8 和 5.800000000000001 误报排名反转，已加入容差判断及平局和反转回归。成员示例另核对 720 种任务分配、1,000 条积分曲线和 1,536 组冲突消解枚举。
- **检查与提醒。** `uv run --no-project --isolated --with pyscipopt==6.3.0 python -X utf8 -m unittest discover -s tests -p 'test_milp*.py'` 通过 47 项。开发队 41/41，四位各 12/12，199 条摘录中 198 条精确匹配，1 条忽略空格或符号匹配。书目提醒含 Rothberg、Gamrath、Perregaard 各 5、5、1 处相近版本，保留版本映射。Rothberg 的 D044 和 Gamrath 的 14 条缺外链记录保留原状，未补猜测网址。Rothberg 的四条 D019 引用只标记跳过的历史条目。回答标准检查保留独立工程入口的跳过。客座所在 MILP Team 41 项零失败，唯一跳过是客座联动提示，开发队已复核。产品区 594 份文档无断链，48 个技能共 274 条触发语无冲突。
- **本机与分发。** `export_milp_skills.py --developer-only` 导出七个技能、170 个文件，含客座 Achterberg。七个入口通过 `quick_validate.py`，39 条触发语无冲突，117 份文档无断链。完整双队包另验 170 份文档。安装前逐项比对旧包，仅开发圆桌有第 46 条的三处差异，均已保留。原 124 个文件和校验清单备份在 `~/.agents/backups/milp-developer-20261212-b17cf75`。本机只更新六个开发队目录，沿用双队包的跨队链接，54 个文件改动、18 个新增，安装后 142 个文件逐字节相符，客座不变。安装目录和解包目录分别复跑回代、对偶、配对与 SCIP 回调，两个故意出错的样例都按约定返回 1。
- **运行教训。** 对照测试要覆盖相同最优值下的不同解集、撤回局部前提和舍入平局。新证据应核对同一实验的不同报告，局部试验不能确定组合调参中每一项的贡献。执行使用 Codex（GPT-6）及独立资料、抽审、裁决、试用和复核会话。没有可核对的 token 数和费用。

### 2026-12-12 · Activation Rules 变动原文

仅同步三位成员首次激活的公开阅读量与日期，保留适用范围、身份说明和回答位置。对照 `74aae7c` 逐项核过保护段落，未改 Research Integrity Rules、Student Mode 或 Gamrath 的激活规则。Rothberg 仅许可描述元数据与激活数字，Perregaard 和 Berthold 的英文数词改成数字，逐行检查了首次声明，Berthold 同时更新描述元数据。

**edward-rothberg**

- 改前 `- On first activation say once: "This is distilled from Edward Rothberg's public work, not his own advice: 32 of his 57 indexed works read in full or in part, 24 known only from abstracts or metadata (the RINS and polishing journal papers among them), seven of his eight recorded talks read in full (six only as automatic captions, not checked against the audio) and colleagues' accounts, researched on 2026-12-05." Do not repeat it. In the reply it is one sentence in the Basis footer, not an opening paragraph (Answer Standard).`
- 改后 `- On first activation say once: "This is distilled from Edward Rothberg's public work, not his own advice: 33 of his 58 indexed works read in full or in part, 24 known only from abstracts or metadata (the RINS and polishing journal papers among them), seven of his eight recorded talks read in full (six only as automatic captions, not checked against the audio) and colleagues' accounts, researched on 2026-12-12." Do not repeat it. In the reply it is one sentence in the Basis footer, not an opening paragraph (Answer Standard).`

**michael-perregaard**

- 改前 `- On first activation: "This reconstruction of public work draws on three full readings including one slide deck and three partial readings without claiming to represent Michael Perregaard's own advice." In the reply it is one sentence in the Basis footer, not an opening paragraph (Answer Standard).`
- 改后 `- On first activation: "This reconstruction of public work draws on 4 full readings including one slide deck and 6 partial readings without claiming to represent Michael Perregaard's own advice." In the reply it is one sentence in the Basis footer, not an opening paragraph (Answer Standard).`

**timo-berthold**

- 改前 `- On first activation say once: "This advice is distilled from Timo Berthold’s public work and a SCIP source check, with five selected texts read in full and three in part, and is not his personal advice." Do not repeat it. In the reply it is one sentence in the Basis footer, not an opening paragraph (Answer Standard).`
- 改后 `- On first activation say once: "This advice is distilled from Timo Berthold’s public work and a SCIP source check, with 9 selected texts read in full and 4 in part, and is not his personal advice." Do not repeat it. In the reply it is one sentence in the Basis footer, not an opening paragraph (Answer Standard).`

## 2026-12-12 (46) · 按需展开技术答复，已有证据默认原样保留

- 用户原话「优化一下Optimization Researchers的技能结构 使得不该压缩的时候就不要压缩」。在 `preserve-skill-depth` 工作树从本地 main `74aae7c` 开始。属于 team-kit 结构与协议维护。没有新蒸馏、修改论文卡或重写语料结论。
- **布局。** 36 位研究者中只有 Bertsimas 超限（13,001 预算词）。`1d2cd03` 将七种方法的证据、SW3–SW6 案例、履历与来源原样分到四个文件，操作步骤、领域图和圆桌卡留在入口。核心为 10,706 预算词，15 个指针可解析。从提交的 Git 对象重新组装的 92,683 字节与原文相等，SHA-256 为 `fe61fdec7f5701a6e61ae0019b377f40a285890f257c309f35b8af688908b27c`。案例与履历分件保留分节末尾空行供还原，默认 `git diff --check` 仅报这两处。质量 12/12，引用与账本检查通过。独立检索试用从 SW3 找到操作和 PILOT4 例外及 S001 的页码。全库研究者现有四份布局，大小检查均通过。
- **简报。** `20a1075` 调整七个圆桌、模板与总入口。简短摘要和用户指定篇幅保留。技术正文、分歧、证据和实施步骤按问题展开。生成的回答标准与受保护的成员段落原文保留。两个独立试答会话分别使用旧版与新版团队简报，比较同一短题与九种需求下的最坏成本、平均成本和实现题。两版短题都只给一句，长题选择一致，新版给出更多边界测试与切换条件。这是定向试用，未作盲评，也未验证普遍提升。
- **工作流。** `23a50ce` 将首稿参考词数与布局上限分开。在 T2 发现主队已有深读记录或主队卡片读取失败时阻止轻量档替换团队文档。T3.7 默认跳过，只有明确要求搬证据入账本、`move_to_ledger: true` 并附原话时才运行。快照含原账本，原来无账本则留空文件。`--verbatim` 逐行计数并核对保留的账本、指针与既有保护项。段落顺序、适用条件是否还在原主张旁和搬移范围另行复核，严重问题修复后再独立检查。
- **验证。** Windows Git Bash 跑 `scripts/workflows/selftest.sh product/dfo-team` 通过。首次发现模板轻量说明不符历史基线，已保留原说明并把新约束独立成行。另测仅改 T3.6 目标到 1,000 或 14,500 词均在 13,000 词以上才报 FULL，显式设为 13,200 时按设置。七队共 238 项通过、0 失败、24 跳过（2 条客座联动提示，22 项新工作树无本地文本）。产品 592 份文件无断链，48 个技能的 274 条触发语无冲突，回答标准 46 通过，独立工程入口跳过。两个语料团队机械检查均 0 错误，沿用原有的 7、4 条提醒，未改两队文件。PySCIPOpt 6.3.0 隔离环境单元测试 39 项全过。验证了 MILP 导出中的两份圆桌简报。工作流用模拟调用测试，没有对真实成员启动整轮蒸馏。
- **摘录。** 另取其他工作树已有的本地文本，与当前版本的卡片及摘要核对。18 位可部分或全部复查的研究者共 4,453 条，4,376 条精确匹配，11 条忽略空格或符号后匹配。Scheinberg 的 34 份文件本地没有，相应 66 条未核实。Powell、Conn、Vicente、Audet 本地缺全文，未重验。Bertsimas 的 1,125 条均匹配。原摘录与索引不动。
- **本机。** Codex 更新九个已有技能目录，Claude 更新八个。旧版本只改相关规则和扁平安装下的引用路径，保留现有团队路由。Codex 的 Bertsimas 核心原为 12,904 预算词，保留原布局。Claude 的入口原文与迁移前一致，已同步分件。原文件和校验清单另存于本机备份。执行使用 Codex 与独立的审查、实现和试用会话，没有可核对的费用统计。

## 2026-12-12 (45) · MILP 两队的求解器开发手册、直接工程入口与实机回归

- 用户原话「继续强化MILP TEAM的蒸馏  必须让solver developer的技能好用」。原 checkout 在 `minlp-team` 且有未提交工作，另建 `../Optimization-Researchers-milp-practice`，分支 `milp-solver-practice` 从核对过的 `origin/main`（`8661dd7`）开出。采用 team-kit 研究者路径。原 MILP Team 做开发手册、布局与集成增量。MILP Developer Team 做两位缺席成员的定向 T1、T3 阅读与合成、T2 和 T3.8 手工集成。没有声称完成两人全部生涯收录，也没有重跑历史封存题。
- **两队八人均有开发手册。** Perregaard 的 15 条登记中全文 3、部分 3，Berthold 的 8 条中全文 5、部分 3。两份新手册分别有 8、11 个实现条目。补齐 Gleixner（数值、精确证书与排错）、Lübbecke（分解、定价与分支）、Fischetti（割循环、邻域与实验）的手册，分别为 13、11、13 条。Achterberg 原手册拆成 10 个组件，另分出方法记录与生平等页面，重建时两份逻辑文件与拆分页前逐字节相等。核心预算词从 12,157 降到 10,019，之后为 Codex 缩短描述至 9,963。布局工具移出的 12 个文件保留原始末尾空行以便还原。未手改已有成员的激活、诚信或学生模式分节。四位原成员的 `check_ledger --before --before-ledger` 通过，只有 Achterberg 用到允许的描述差异。
- **抽审与原文。** 两位独立审计员逐题核对，第三位处理 9 个分歧。两位新成员核心各抽 24 条，五本手册各抽 32 条。共 208 条，174 条充分支持、32 条部分支持、0 条无支持、2 条在单人包内不能判。各 `10-claim-audit.md` 保留原判和逐项处理。跨成员两项另查 Gamrath D010 文件 p. 27 与 Rothberg D055 pp. 2、15 的本地文本和公开 PDF。Gleixner S029 的文本抽取会把 ≥ 识别成 >，按排印版 p. 9 引理 3 订正为 α ≥ 2，并分清可行性与互补性误差界。S022 p. 7 的失败分支是取消目标限值后重求浮点 LP。Lübbecke S006 p. 74 的触发依据是连续节点的分数比例。明确区分公开机制和建议的实验。
- **使用入口。** 新增 `milp-solver-developer`，直接接代码、模型、原解、推断日志和配对数据。附[中文上手](../product/milp-developer-team/milp-solver-developer/references/quickstart-zh.md)、[SCIP 10.0.2 源码索引](../product/milp-developer-team/milp-solver-developer/references/scip.md)与标准库脚本。研究圆桌增加定价回放，开发圆桌补齐四位成员和一位客座的路由。原研究材料保留，运行包不带封存评测或原始论文。工程脚本是独立构造，不能据此推断商业实现。
- **小样本盲评。** 先定题与规则，三种条件分别作答，每题匿名打乱给两位独立评审。首轮四题均判无技能 6/8、原三位顾问 8/8、扩充后 7/8，失分在割重放未锁定容差。q2 在匿名副本生成后一秒有一次改写，两份已评分副本逐字一致，以副本计分，晚到稿未计。加通用控制条件后换六道题，两个主题各 24/24，三个条件及两位评审均满分。另六道研究员开发题，两位评审对无技能均给 47/48，对原版给 47/48、46/48，对新版均给 47/48。没有达到任何一组预设的双对照提升门槛。关于聚合行不能唯一反推逐步误差的补充在测后加入，未经新题重测。各轮分开保留，不合并、不择优。这些试答衡量定向任务，不衡量人物保真度。
- **可运行验证。** PySCIPOpt 6.3.0、SCIP 10.0.2、SoPlex 8.0.2。局部割被错误推广时，返回可行目标 2.00，关闭与提升后同为 2.25。定价重放含普通与 Farkas 两路，受限值 7、可用早期下界 3、完整最优值 5。RENS 的受控三次实验计入调用 0、1、0，观察者只验证同一时机的根 LP 状态。分支内核独立试修把误剪后的 11 修到 5，五项测试由失败转通过，另验 81,920 组有限输入。原模型复算使用 SCIP 已解析的线性行，不能发现同源解析错误或证明最优性。
- **实测对照。** 两次独立跑 `flugpl`、`p0201`、`air05`，两个种子，两种配置，每轮 12 次求解，90 秒上限。只改 `separating/maxroundsroot` 从 −1 到 0。原解复算均通过，目标与 MIPLIB 页面相符，两轮非时间字段一致。时间移位几何均值比 0.963、0.961，而总耗时分别从 60.33 到 67.13、59.81 到 66.28 秒。小样本且机器共用，不支持切换默认值。见[运行表与方法](../product/milp-developer-team/milp-solver-developer/references/pairs.md#measured-example)。独立试用者只拿两个模型也跑通两遍，指出简报缺少分模型结果，现已列出逆向变化。Windows SCIP 墙钟只到整秒，改用外部高精度计时并保留原值。此构建直接读 gzip 失败，改在临时目录解压。原生 JSON 未转义 LP 路径，改为稳定内部标识，实际安装路径重测通过。
- **闸门和告警。** 两队各 41 项，均 0 失败。研究队唯一跳过项是客座联动提示，开发队已同步集成并独立检查。八人质量均 12/12。引文共 1,044 条，1,042 条精确匹配，2 条忽略空格或符号匹配，未找到 0。产品区 588 份文件链接全通，48 个技能 274 条触发短语无冲突，回答标准 44 通过、1 跳过（独立工程入口）。`uv run --no-project --isolated --with pyscipopt==6.3.0 python -X utf8 -m unittest discover -s tests -p 'test_milp*.py'` 共 32 项全过。默认 `git diff --check` 的 12 个布局文件末尾空行如上，忽略此项后无其他空白告警。
- **资料登记告警。** 依 Gleixner、Lübbecke、Achterberg、Fischetti、Rothberg、Gamrath、Perregaard、Berthold 的顺序，近同名组为 9、6、15、9、5、5、1、0，缺外链登记为 2、15、1、14、1、14、0、0。沿用已有登记，不从题名推断版本或捏造链接。Perregaard 的 D011、D013、R002 是会议、期刊、报告材料，保留不同形态。无页码的历史 skip 提及按原范围保留，未作分页证据。Gleixner 的 S059、S107 各 1，Lübbecke 的 S017 为 7、S079/S098/S099/D005 各 5、S103 为 3，Fischetti 的 S176 为 3，Rothberg 的 D019 为 4。新成员和新手册没有新增此类警告。
- **部署与成本。** `scripts/export_milp_skills.py` 从已提交 HEAD 导出 13 个同级技能，本机仅装两个 MILP 队的 11 个，保留原 LP 客座和总入口。原 5 个目录共 73 个文件完整备份，安装的 197 个文件逐个核对哈希，两个范围的链接和技能元数据均通过。盲评卷、评分原件、运行输出与分支试修另存本地，未放进技能。执行使用 Codex（GPT-6）和隔离的编写、审计、裁决、出题、试答和评审会话，按运行手册分工。没有可核对的逐会话 token 或费用统计。仅本地交付，不推送。

## 2026-12-07 (44) · kit：skill 满了按结构分配（status / migrate / split / refresh），工作流提示不再为字数删内容

- 用户问「现在Skill满了会自动翻页吗」，答案是还不会（读的时候靠模型自己翻页；写的时候只有规则文档，工作流提示仍是旧的），用户说「现在做吧」。分支 `layout-workflows`（worktree `../Optimization-Researchers-layout-kit`），从 PR 18、19 合入后的 main `c4a26a4` 开出。全部由 Codex gpt-6.2-sol（xhigh，Fast 档）实施，主会话写契约、调度、本机实测。
- **工具** `scripts/skill_layout.py` 新增：`status`（逐文件报词数、估算 token、核心预算词；核心超 13,000 报 FULL，其他文件超 2 万估算 token 报 SPLIT 警告、超 2.5 万报错；profile 和 sources 超限时说明需要人来分配）；`propose`（按固定规则起草清单：方法的 Evidence 块进 method-records.md，生平师承进 profile.md，来源进 sources.md 并把开头段落留在核心；有手册的按组件拆、作品解剖按共同的卡片引用归到组件，平局或零重合留在核心并说明；没手册的前两个解剖留核心，其余进 anatomies.md）；`migrate`（起草、应用、对 git HEAD 逐字节校验、check，一步完成；有未提交改动就拒绝；任何失败把成员目录恢复原样）；`split`（超限文件按 `###` 条目拆成连续几页，更新清单、Parts Map 和组件表）；`refresh`（工作流或手工加了新方法、新条目、新文件后，一条命令对齐清单、移走新方法的 Evidence、补路由行）。`check` 另查：布局文件名的文件必须登记且有路由；引用式链接的副本与原定义一致；链接只在搬动后新断时判错，原来就不通的（比如指向未入库 PDF）只提示。
- **闸门**：`team_check.py` 给每位成员加 size 一行（核心超限即失败，SPLIT 警告只显示；圆桌和总入口不在 13,000 词预算内，不查），有 `layout.json` 的另有 layout 一行；`team_status.py` 超预算时提示 `skill_layout.py migrate`，不再提示 T3.7。
- **工作流提示与文档**：T3.6（`team-synthesize.js`）、T4（`team-increment.js`）对有布局的成员把新证据、实测结果、限定条件、更正、解剖完整写进布局文件（更正改在拥有该句的文件里，新方法的步骤在核心、证据在 method-records.md），写完跑 `refresh`、`check`、`status`；没布局的成员核心写满时不删不压，报 FULL，收尾说明给出 `migrate` 命令；size 和 layout 结果缺失时工作流不再判成功；大小问题不进通用修复循环。T4 的增长量改用 `answer_standard.py --words`。T3.7（`team-tighten.js`）只在用户要求把证据挪进账本时才跑，不得为凑数字缩短。T3.8、T2 的文件清单含布局文件；T3.8 写明原位增量、不压缩仍然正确的文字。方法数 3–7 仍是 `quality_check.py` 的闸门：合格而排不进的候选记在 08 并上报，不丢。`references/developer-playbook-template.md`（有布局时手册写成组件文件加索引，3,500–6,500 词说的是索引和初版，被采纳的评审意见要写进去）、`references/skill-layout.md`（新增 “When a file is full”）、`research-team-playbook.md`、`TEAM-KIT.md`、`RUNBOOK.md`、`scripts/workflows/README.md` 与 `README.en.md` 同步。
- **审查**。实现后一个零上下文的 Sol 会话独立审查整份改动：18 条（6 blocker、10 major、2 minor），包括迁移会弄断引用式链接而两道检查都不报、混合换行被改成统一 CRLF、没布局的成员不查大小、修复员漏报大小结果时工作流仍判成功、未登记的新组件文件拼回时丢失、status 对 profile 和 sources 推荐了会被拒绝的拆分命令。两个修复会话全部改正。再由一个会话在完整副本里本机复验：15 条已修好、3 条部分修好，另发现 3 个新问题（成员里有指向未入库 PDF 的旧链接时迁移被拒；重放拆分页时漏带未改文件；引用定义的副本会漂移）。第二轮修复后主会话本机实测：从 `git archive HEAD` 的副本里对 Achterberg（12,157 → 10,019）、Bertsimas（13,001 → 10,706）、Scheinberg（11,803 → 10,013）各跑一条 `migrate`，都逐字节可还原，quality 12/12，citations 0 problems；有未提交改动时拒绝且目录不变；Achterberg 最大的组件文件拆成两页后 check 通过。Gamrath 用 `f34c611` 的清单对 `2ca8e78`、Rothberg 用 `7b08ded` 的清单对 `56519ac` 的逐字节校验仍通过。
- **现状与没做的**。全库 42 个 skill 里只有 Bertsimas（13,001 预算词）被报 FULL，`team_check.py product/optimization-council` 因此多一项失败，命令已给出；没有替他迁移（他是总入口的召集人，没有手册的成员用的那种拆法只在 Gamrath 上分项测过，没在他身上做过对比）。其余成员没有迁移。08、09 仍未分页。工作流的改动只跑过 dry run 和夹具，没有在真实成员上完整跑过一次 T3.6 或 T4。读取端的翻页仍靠模型自己（探针里都翻了）。
- 闸门：两位已迁移成员 layout check、quality 12/12、citations 0 problems、status 通过；team_check 七个团队里只有 milp-developer-team 的 4 项 T0 失败和 optimization-council 的 Bertsimas size；selftest 通过；九个工作流 dry run 通过；kit 文档 21 个文件 0 断链。

## 2026-12-07 (43) · Rothberg 迁到新结构，手册当初因字数上限没写进去的内容补写并审计

- 用户在 (42) 之后选了 "Migrate Rothberg"。分支仍是 `skill-structure`。实施全部由 Codex gpt-6.2-sol（xhigh，Fast 档）完成，主会话调度、复跑闸门、按审计意见做最后几处手改。
- **迁移**（`7b08ded`，纯搬动）。SKILL.md 成为操作核心，12,254 → 9,298 预算词；九个组件文件（presolve、LP 引擎与根 LP、根节点切平面循环、冲突、原始启发式、搜索控制、对称、并行与确定性、数值与精度），各含手册对应章节和该组件的作品解剖（Closing the Gap 归搜索控制）；手册留作索引（用法、组件表、10–13 节）；`method-records.md`、`profile.md`、`sources.md`；点名封闭文件的两段留在 SKILL.md 的 Sources 标题下（工具为此加了 `keep_intro`）。`skill_layout.py verify` 对 `56519ac` 逐字节重建 SKILL.md 和手册，四种篡改都被抓到；卡片引用前后都是 4,189 条。
- **补写**（`1dd6b6b`）。这批内容和 Gamrath 的不同：不是写了又删，而是手册两轮复核里因 6,500 词上限被拒的评审意见（会话 scratch 的 `playbook-cap-cuts.json`，39 条；(39) 里说的 37 条是当时的数法）。规划器把它们拆成 223 个小项：143 项要写、31 项已在文件里、47 项是两轮意见的重复、2 项因贴近封存题扣下（D003 的拆分参数、D035 封存页旁的消融）。十个写作者各管一个文件，对着卡片和原文页或演讲时间写：134 项照记录写入，9 项收窄到原文支持的范围；新条目六个（1.4 其他 presolve 缩减、2.8 PDHG 作为 LP 引擎、5.4 guided dives、6.2 根节点的整数目标停止、6.3 分支、启发式与节点 LP 的动态选择、6.4 根 LP 求解与子节点重优化），索引的症状表和 11、12 节也有补充。
- **审计**。11 个零上下文审计员逐条判 548 条新增声明：497 supported、44 partial、7 引用页码不对、0 unsupported；没有丢失旧文字，没有封存内容；6 处与旧句子的口径冲突。各文件的修复会话改正全部 57 处；再审这些改正：46 supported、6 处冲突已消除、5 处仍 partial，由主会话按审计给的写法改好。组件文件加索引 6,362 → 19,057 词；卡片引用 4,189 → 4,584 条；SKILL.md 9,343 预算词（Parts Map 和组件表点名了新条目），之后加一行验证记录。
- **工具**。往组件文件里加新条目后，`skill_layout.py check` 报“标题与迁移时不一致”。改为：check、assemble 接受搬动块内新增或扩写的小节，仍要求各文件在、有映射、锚点和指针可解析、块的首标题在；迁移时的 verify 仍逐字节严格（对 Gamrath 的 `f34c611` 重跑过，篡改一个字节即失败）。
- **三臂对比**（预注册 sha256 `db104c6c…`，写于迁移结果核对之前；Rothberg 冻结的 8 题 sha256 `eee0ba30…`；未拆分 `56519ac`、纯搬动 `7b08ded`、补写后 `1dd6b6b`；每臂 2 次，Sol 答题与两位 Sol 评委；这些分数与 2026-12-05 那次 Opus 的盲测不可比）。C 与 X 题均值 1.036 / 1.107 / 1.064；红旗都是 0；无据细节每（运行，评委）1.25 / 1.75 / 1.00；声称做过而没跑的计算三臂都是 0；B1 都是 3.0。按预注册：纯搬动臂的 A3 不过（1.75 > 1.25），补写后的臂五条全过；单看第一位评委，补写后的臂 A3 也不过（1.00 > 0.50）。纯搬动臂多出的无据细节是答题层面的小毛病（“至少 10,000 节点”对“多于”、“要省下多于 Δ 才回本”、一处归属），未拆分臂也有同类条目。评委一致率 95%。完整性：48 个答题会话 551 条命令、16 个评委会话，0 联网、0 越界。
- **对 (41) 的更正**。(41) 写“两轮里稳定的差别是无据细节，拆分后更少”。Rothberg 上没有复现：纯搬动后是 1.75 对 1.25，更多。所以能说的只是：拆分没有让评分点均值下降（两位成员上都在评委噪声之内），无据细节的增减不稳定。
- **没做的**。两项贴近封存题的内容没写；T3.6、T3.7、T4 与手册步骤的工作流提示仍未按新结构改；其余 32 个研究者 skill 未迁移；08、09 未分页；两个分支都没推送。
- 闸门：两位成员的 layout check，quality 12/12（拼回全文），citations 0 problems，ledger 37 个锚点引用，links 0 断链，answer-std 3/3，selftest 通过；team_check 27 项里 4 项失败，都是 Perregaard 和 Berthold 的 T0 脚手架。

## 2026-12-06 (42) · Gamrath：把为字数上限删掉的内容放回组件文件

- 用户在 (41) 之后选了 "Restore cut content"。清单取自当时的复核记录：`70244df` 修手册时为守 6,500 词所做的 30 处改动（其中 4 处被判为删掉了别处没有的正确内容），加上 `5894947` 因预算挪进账本的两处措辞。
- Codex gpt-6.2-sol（xhigh）逐条对卡片和原文页核实后放回新结构里的对应位置：30 项里恢复 23 项（11 项纯删节、12 项混合改动里的删节部分），7 项不动（3 项内容已在别处、2 项是当时的更正、1 项混合改动无可恢复、1 项不是删节）；两处措辞放回 `component-branching.md` 的 multi-aggregated 解剖和 `profile.md` 的 Academic Lineage。四处当时判错的删节都已恢复：dominance 3.53% 与 stuffing 0.86% [D006 TR p. 24]、shadow call 的 81.0 → 77.5 次 LP 迭代 [D004 p. 6]、五个 cpmp200 无解算 100% gap 的说明 [H001 pp. 43, 128]、SCIP 3.2 的 buffer memory（与 Hendel、Pfetsch）[H005 pp. 16–17, 26]。没有一条与封存题 H1–H4 重合。之后的声明审计所做的收窄和更正都保留。
- 另一个零上下文的 Sol 会话独立审计全部改动：48 条里 42 supported、4 partial、2 wrong-citation、0 unsupported，没有丢失的文字，没有封存内容。6 条由主会话按审计给的写法改好（补上实验条件、把引用页码改对：全树 Farkas 变体的设定、五项加速的联合消融、根节点与之后的列数、aflow30a 的页码、211 对 200 的页码、+602% 量的是什么）。各文件头的 "nothing reworded" 改为 "later edits are in the git history"（`skill_layout.py` 的生成与校验同步改）。
- 结果：卡片引用 3,865 → 3,898 条；组件文件与手册索引共 8,895 词（原手册上限 6,500），SKILL.md 仍为 9,734 预算词。闸门：layout check、quality 12/12（拼回全文）、citations 0 problems、links 0 断链、selftest 通过；team_check 仍只有两个 T0 脚手架的 4 项失败。
- 没做的：Rothberg 手册的 37 条受限记录要等他迁到新结构后再放回；重复出现的数字（同一文件里手册条目和解剖各有一份）按用户「不要压缩」的要求都保留，是否去重由用户定。

## 2026-12-06 (41) · skill 结构：操作核心 + 按组件的记录文件（Gamrath 先行），不再靠压缩守上限

- **用户请求**。Gamrath 的 SKILL.md 卡在 13,000 预算词，验证记录行被压短，手册也有因 6,500 词上限删掉的有据内容。用户问能不能超了就另起一个 skill 接上，随后说「好好的规划一下Skill怎么分配 不要盲目的压缩」，选了 "Test both layouts"，又说「优化一下这个skill结构 使得不用大量压缩导致失真」。分支 `skill-structure`（worktree `../Optimization-Researchers-structure`），从 `gamrath-deep` 的 `2ca8e78` 开出。
- **不另起注册 skill 的理由**。圆桌、optimization-lead 和盲测都按绝对路径读成员的 SKILL.md，不经过 Skill 工具；Claude Code 文档没有 skill 之间交接的机制，`user-invocable: false` 的 skill 仍可被模型单独调用（Sol 联网对 code.claude.com/docs/en/skills 核过）。接续放在同一 skill 文件夹里。
- **上限的来历与真正的限制**。13,000 是 kit 自定的（`team_status.py --max-words`），写下的理由只有激活时的上下文成本。本环境 Read 单次上限 25,000 token，Gamrath 原 SKILL.md 约 3.6 万 token；Sonnet 子 agent 遇到后 4/4 自己翻页读完。`check_ledger.py` 证明不了搬动无损：在副本里删掉约 1,700 词正文它照样通过。
- **两轮预注册试点**（冻结的 `f6d47dd` skill，冻结 8 题 sha256 `fc75dde7…`；答题和两位评委都是 Codex gpt-6.2-sol effort high，读取探针用 Claude Sonnet 5.5；内容一律原文搬动，逐字节还原比对）。
  - 第一轮（预注册 sha256 `16d9b049…`）：FULL（方法、启发式、全部解剖按类型移出，核心 6,787 词）不通过：需要分节的 12 次只开对 10 次，对照题多开，正文已在上下文时 6 份回答无一完整；CONS（只移生平、解剖 3–6、来源，核心 11,179 词）除 B1 ≥ 4/6 一条外全过，而未拆分的原版同样是 3.5。结论：按内容类型拆方法不行。
  - 第二轮（预注册 sha256 `19ff7a85…`；A5 改为不低于同批 PRE）：TA（按组件分文件，方法整节留核心，10,785 词）与 TB（另把每个方法的 Evidence 块移到 `method-records.md`，9,542 词）。C 与 X 题均值 PRE 1.171、TA 1.186、TB 1.129；无据细节每（运行，评委）1.25、0.25、0.25；红旗全 0；声称做过而没跑的计算各 2 份；B1 为 3.5、2.5、3.5，TA 因一份回答拿原生求解器的先例支持浏览器策略而不过 A5。Sonnet 探针：TA 4/4、TB 5/6 开对所需文件（漏的一次从组件文件答对），对照题都没开组件文件；Sol 答题会话 16/16 打开了组件或记录文件。同一批 PRE 回答在两轮判卷包里得 1.200 和 1.171，所以 0.03 左右的差是评委噪声；两轮里稳定的差别是无据细节：未拆分 1.50、1.25，拆分后 0.50、0.25、0.25。按预注册规则采用 TB。
- **落地**（`f34c611`，Sol xhigh 实施，主会话复跑闸门）。Gamrath 的 SKILL.md 成为操作核心（规则、路由、方法步骤、工作流、启发式、边界），13,000 → 9,561 预算词；`references/component-*.md` 六个组件文件（手册对应章节 + 该组件的作品解剖）、`method-records.md`、`profile.md`、`sources.md`；手册文件留作索引（用法、组件表、症状表、8–10 节）；SKILL.md 开头的 Parts Map 按问题指路。纯搬动：`scripts/skill_layout.py verify` 用新文件逐字节重建出 `2ca8e78` 的 SKILL.md 和手册；卡片引用搬动前后都是 3,865 条。kit：新增 `scripts/skill_layout.py`（apply、verify、check、stats、assemble）和 `references/skill-layout.md`（分配规则）；`quality_check.py`、`check_ledger.py` 对有 `layout.json` 的成员读拼回的全文；`check_citations.py` 扫新文件；`team_check.py` 加 layout 一行；圆桌成员简报（本队和模板）加一句「有 Parts Map 就先打开它指的文件」。
- **撤回压缩**（本提交）。Honest Boundary 的验证记录恢复成两行完整写法（T1 的原句照 `f6d47dd`，盲测一行照 Rothberg 的写法），另加一行记这次布局试点；SKILL.md 9,734 预算词。尚未恢复：`70244df` 因手册上限删去的 4 处、`5894947` 因预算挪走的两处措辞、Rothberg 手册的 37 条受限记录；逐条要对卡片和原文核过才放回组件文件。
- **偏离与完整性**。Sol 在沙箱里用命令新建的文件主会话读不了（ACL），第一轮的布局由主会话用同一工具和清单重建（往返 sha256 与统计一致），第二轮起让 Sol 只用补丁工具写文件、由主会话执行。第二轮 PRE 的 16 份回答沿用第一轮的。Sol 会话 0 联网、0 越界；Sonnet 探针只用 Read/Grep/Glob，都在各自目录内。
- **没做的**。T3.6、T3.7、T4 和手册步骤的工作流提示还没改成按这个布局写（现在只有 `references/skill-layout.md` 的规则和两处指针）；其余 33 个研究者 skill 没迁移；08（约 3.5 万 token）和 09（约 10 万 token）的分页没做；真实安装后经 Skill 工具激活的行为没测（探针走的是按路径读取）。
- 闸门：quality 12/12（Gamrath 拼回全文、Rothberg），citations 0 problems，ledger 41 个锚点引用，links 0 断链，answer-std 3/3，triggers 无冲突，selftest 通过；team_check 26 项里 4 项失败，都是 Perregaard 和 Berthold 的 T0 脚手架；milp-team 36 项 0 失败。

## 2026-12-06 (40) · Gerald Gamrath 深读档（Claude Opus 5.5 工作流与 Codex gpt-6.2-sol 协作、全量声明审计、求解器开发手册、预注册盲测）

- **用户请求与分支**。2026-12-04「继续强化MILP DEVELOPER team 按照顺序做细致蒸馏」。2026-12-05 轮到 Gamrath 的深读档，用户答「yes you can start now」，又说「This time try to use some codex 6.2 Sol agent as subagent and find a good way to collaborate」。ZIB OPUS 对脚本返回机器人验证页，问是否用 Internet Archive 后，用户答「Yes, use the archive」。2026-12-06「这轮做完停一下」，会话停在 `70244df`。用户当地同日又说「我Opus的额度不够了 可以接着用Sol来做么 执行完就行」。分支 `gamrath-deep`，worktree `../Optimization-Researchers-gamrath`，从 PR 17 合入后的 main `d344da5` 开出。
- **执行与复核**。Claude Opus 5.5 工作流做 T3.1、T1 笔记、封存题、T3.2–T3.3、T1 skill 与验证、T2、T3.6、卡片抽审和复核、skill 声明审计的 A、B 与裁决及两轮收窄、Sol 交叉复核的裁决、手册的写作与复核修订，以及盲测题的两轮核查。Codex gpt-6.2-sol 做 T3.1 的一次证据包审计、T1 笔记交叉复核、T3.5 第 1、3 轮读卡及修复、补 12 处卡片证据、T3.6 与手册交叉复核、两轮 skill 声明审计的 D，以及盲测出题和修订。Opus 额度用尽后，自 `820a353` 起，手册声明审计、修复、重审、T3.8、计分用的 48 个回答和两位裁判、这份记录均由 Sol 执行。原 Claude 会话负责发起、核对结果和跑闸门。
  - 读卡先由 Sol 批量读，Opus 对照原文抽查，再恢复同一条 Sol 线程修复并扫同类问题。Opus 用新样本复核后，Sol 仅做定点修复（「no further sweep」），最后由 Opus 再核。交叉复核由 Sol 只读评 Opus 的产物，Opus 逐项对原文裁决，交修复员修改后另起复核。全量声明审计分包，每包每张卡只列一次。两轮 skill 审计的 Opus–Opus 一致率均为 96%，Opus–Sol 为 74–76% 和 73–77%，Sol 更常判 partial。
- **T3.1 作品收集**（`fdb80a8`）。44 项，DBLP `77/8030` 13 项，ZIB 成员页与个人主页 30 项（含 2020 年博士论文和 17 场演讲），OpenAlex/HAL 补 D014 一项。未找到 Google Scholar 主页。核了 16 个 DOI 和 2 个 arXiv ID。Opus 审计员另用保存的证据包发起一次只读 Sol 审计，改正 Wei-Kun Chen 的署名。写入 `RESOURCES.md` 第 1 行。
- **T1 笔记与交叉复核**（`ff7566b`、`eedcc87`）。先验快照与六份笔记 00–06 通过审核，Opus 用了 36 次预算中的 24 次网页搜索，登记 274 条来源，67% 为一手。03 将 2,645 个 SCIP 和 404 个 GCG 提交按时间记为事件。Sol 以 xhigh、只读、可联网复核 01–06，提 15 条发现（12 major）和 8 项遗漏。Opus 每份一人对证据裁定，19 条确认、3 条部分确认、1 条不采纳。修订合作归属、SCIP 7.0 已发布的默认项和 COPT 时期的公开记录（EURO 2022、ICIAM 2023、MIPLIB 2017 提交）。
- **T1 封存**（`14a9284`）。Opus 工作流封存 H1–H4。
- **T3.2–T3.3 开放文本与追查**（`5a05b88`）。Opus 从 Optimization Online、Springer 开放版本、Padua 仓储、Ted Ralphs 的 COR@L 页面和 TU Berlin DepositOnce 追得 14 份开放文本（含 494 页博士论文）及 7 份摘要。原会话补 H031（MIP Workshop 2024 的 COPT presolve 演讲，仅摘要）和 TIB 的 H010（Sol 复核提供线索）。Internet Archive 找到一份可用的 MIPLIB 2010 文本。此时 45 项里 20 项有文本，6 篇论文与报告只有摘要，19 项为演讲。余下六份 ZIB-Report 在 T3.5 第 2 轮通过 K10plus 联合目录找到 TIB 和 SUB Göttingen 的馆藏副本，版本和链接录入 `works.json`（`12799c9`）。
- **T3.4–T3.5 分批读卡**（`12799c9`）。26 项有卡，19 篇全文、7 篇部分，32 张卡含后来被替代的 6 张摘要卡，62 条摘录逐字匹配。第 1 轮 Sol 读 10 批。Opus 抽查 100 条，76 supported、20 partial、4 misattributed。Sol 修卡并扫同类问题后，Opus 确认 24 条发现均修复，185 处扫改里 172 处有据。另抽 60 条，47 supported、12 partial、1 misattributed。Sol 修 26 项，最后复核 25 项通过，1 处措辞手改。第 2 轮 Opus 做 6 张摘要卡并找到上述 6 份报告。第 3 轮 Sol 改用 6 份报告正文，按 TR 页码引用。提交说明称六份全文读过，`DEEP-READING.md` 按卡片的阅读档位记为 2 篇全文、4 篇部分。Opus 抽查 28 条，22 supported、6 partial，走同样的修复复核流程，最后两处手改。最终索引 45 项，19 全文、7 部分、19 跳过。
- **T1 skill 与验证**（`53b513b`）。6 个核心方法、9 条启发式、5 个工作流，Answer Standard 之外 8,248 词。quality 12/12。留存测试首轮 6/6，通过后无需修复。4 道封存题带与不带 skill 均为 7/8，基础模型已知道这些公开结果。切平面选择的边界题通过。基础版任务测试的依据为 6 条有据、0 条伪造。`RESOURCES.md` 147 行在本轮逐项核查。
- **T2 团队层**（`e578f56`）。圆桌给 Rothberg、Gamrath 和客座 Achterberg 排座，按双方证据把 Gamrath 加进 fault lines，更新 README 并对齐两位成员的 `RESOURCES.md`。两位复核人提 16 条、无严重项，采纳 13 条。笔记 01 和 03 的 Xeon X5672 加行内代码标记，解决误识作卡号的问题。
- **T3.6 综合**（`4017904`）与 **Sol 交叉复核**（`1319203`）。从 26 项的 32 张卡提炼出 07、08，写 09 证据账本（卡片版本与页码映射）和技术目录。9 个候选簇均未通过升格的四项检查，保留 6 个核心方法。新增 Hh10（说明每项推导能证明什么），扩展 Hh1–Hh3 和 Hh8，加入 GCG 2010 与 multi-aggregated branching 两个解剖案例。SKILL.md 预算词 8,248 → 11,956。三位只读复核提 44 条（3 blockers），全数采纳，3 条部分采纳并说明原因。扣下 1 个候选，13 个 digest 链接只用未封存部分。Sol xhigh 只读复核 21 条（15 major）和 12 项遗漏。6 位 Opus 裁决员接受全部 21 条（28 项改动确认、3 项修法改写），遗漏中补 6 项、留封存 4 项、已覆盖 1 项、拒绝 1 项。修复员应用 29 处修改，新一轮复核确认 26 个改动段落均有据、无封存内容泄露。手工更正已有知识一行，区分 SCIP 7.0 报告的首署与 8.0 报告只有署名的情况。SKILL.md 11,956 → 12,543 词。
- **SKILL.md 全量声明审计与修复**。`7e1fc74` 查 343 条带页码的声明，三位零上下文审计员各分 14 包，按卡片判定；Opus A、B 判 partial 47、38 条，Sol D 判 118 条。Opus 裁决 92 条分歧，终判 292 supported、51 partial、0 unsupported、0 uncheckable。`5894947` 由 25 位 Opus 裁决员对卡片和原文复查 51 条 partial 与 74 条被否决的异议。partial 中 32 条按原建议修、7 条改法后修、12 条为卡片缺细节而原文有据；异议中 5 条按原建议修、7 条改法后修、62 条不采纳。修复员在 200 词预算内改 33 处，复核 42 段有据、4 段手改，SKILL.md 12,543 → 12,749 词。`5bc2238` 恢复 Sol 原读卡线程，补入 7 批共 12 处原文细节，无新增摘录，Opus 核准 11 处、1 处手改，62/62 摘录仍逐字吻合。
  - `4028d1d` 由新一组 Opus A、B 和 Sol D 审 111 条（103 条新增或变动，另 8 条是补卡但声明未变）。Opus 裁决 30 条分歧，终判 102 supported、9 partial、0 unsupported、0 uncheckable。`200162e` 由 7 位 Opus 裁决员复查 9 条 partial、26 条被否决的异议。修 6 条 partial，3 条留作卡片缺口，另采纳 3 条异议。新复核 14 处有据，1 处来源键手改。对原文后为 b02 补 3 处证据并重建 07。SKILL.md 12,756 词，quality 12/12，引用 0 问题、链接 0 断链、摘录 62/62、账本无损。
- **求解器开发手册**（`fac3957`）。Opus 按 `references/developer-playbook-template.md` 写作，6 个组件、16 项、15 行症状表，覆盖 presolve、节点与 probing、branching、启动启发式、generic branch-and-price、numerics 与合作项目，22 张卡共 282 处引用，排除封存内容。四个角度复核共 74 条（4 blockers），采纳 41 条。新一轮 60 条（0 blockers），采纳 39 条。接入 SKILL.md 后 12,756 → 12,975 词。
- **手册 Sol 交叉复核**（`70244df`）。只读、禁网、xhigh。32 条发现（4 blockers、19 major）及 10 项遗漏。Opus 接受 30 条（25 条改了修法），拒绝 2 条。遗漏补进技术目录 3 项，保留封存 3 项，拒绝 4 项。修订含 dominance 和 stuffing 的适用条件、定价证书与提前终止、分支后旧列处理、父节点缩减后重启，并补实测子集。新 Opus 复核 64 段支持、5 段有问题，其中 4 处为字数上限删去的有据内容，暂留在外，1 处「(3.2)」有歧义，手改。技术目录的三处新增另逐页核查。手册 6,500 词，SKILL.md 12,981 词，摘录 62/62。
- **手册 Sol 全量声明审计与重审**（`820a353`、`f6d47dd`）。Opus 额度用尽后，两个零上下文 Sol 审计员逐项查 275 条带页码的声明。A 判 177 supported、97 partial，B 判 186 supported、87 partial、1 unsupported。Sol 裁决 20 条分歧。终判 178 supported、95 partial、1 unsupported、1 uncheckable。三个 Sol 修复会话对 97 项核卡片和原文，23 项收窄、55 处细节挪到支持它的引文处、3 项纠正、1 项删除、15 项原文有据而保留。手册 6,500 → 6,476 词，引用与链接过关、quality 12/12。两位新 Sol 审计员复查 132 条改动声明，Sol 裁决 5 条分歧，终判 116 supported、15 partial、0 unsupported、1 uncheckable。
- **T3.8 团队整合**（`fc125ad`）。Sol 禁网运行 `team-integrate.js`。第一轮压缩三份文件，`DEEP-READING.md` 7,102 → 2,952 词、圆桌 10,639 → 8,082、团队 README 4,669 → 3,016，丢了提交号、数字、引用、领域边界和封存文件清单，并换了 Gamrath 的入座 lens。在修复阶段停止，保存 diff 后恢复文件。第二轮要求保留正确原文、只做原位增量，并查第一轮在旧文里发现的问题。`DEEP-READING.md` 7,102 → 9,739，补阶段、提交和覆盖；README 4,669 → 5,071，补成员状态、目录、手册与安装命令，供应链论文按第 37 卷第 6 期记 2019，Crossref 记在线发表 2021-07-01；圆桌 10,639 → 11,327，按 Gamrath 卡片写其 lens 和引用，收窄 FL2、FL5、FL6 中固定期限内至少四个种子（共五个）的 incumbent 目标值占优这一判据、13% 和 20% 的 LP 并发成本、MIPLIB 2010 的 67 模型子集，并注明 lookahead 结果有 Schubert 的共同贡献，写明相应评分方法。两位只读 Sol 复核的 11 条（2 blockers、8 majors）全采纳，第二轮再采纳 9 条、拒绝 3 条。原会话把客座 Achterberg 的 lens 恢复为本团队用语。覆盖表与脚本一致，圆桌 129 条卡片引用 0 问题；team_check 25 项，4 个失败均来自两个 T0 成员。
- **预注册盲测**。2026-12-05 在出题、写手册和答题前预注册。Sol 从 20 份原文出 8 题，Opus 查两轮，首轮 0 blocker、5 major、8 minor，同一 Sol 线程修订，第二轮 0 blocker、2 major、10 minor。冻结时调整 C4 第 3 点、X1 第 2 点和四处页码范围，再逐字核对 30 条引文。题目于 2026-12-05T20:26:53Z 冻结，SHA-256 `fc75dde7c225ad63cdd6222379893ed38a6cf963a4f93f7531a7b0a4b2db589b`。三臂为不带 skill、手册前（`200162e`，2026-12-06T07:27:02Z 冻结）、带手册（`f6d47dd`，2026-12-07T01:05:36Z 冻结）。每题每臂两次，两位裁判各按自己的洗牌顺序评六个回答。
  - 偏离与完整性。原定 Opus 答题、Opus 和 Sol 各一位裁判。Opus 先跑前两臂 32 次，957 次工具调用，其中 3 次列共用 scratch 父目录（1 次被 harness 拦截），各重跑一次，138 次调用，重跑无越界。首轮扫描另列 OLD 第 2 轮 C3 读了一个 harness 工具结果文件：那是它自己一次 Grep 的长输出被 harness 存成的文件（同一 agent 的记录里有这次 Grep 调用），不算越界，未重跑。未检出外臂草稿读取、网页、MCP、技能或子 agent 调用。Opus 在新版与评分前耗尽额度，32 个回答归档未评分，三臂共 48 个计分回答及两位裁判均改用 Sol high。答题扫描 326 条命令，裁判 16 会话、16 条命令，均未见越界或联网。原 Claude 会话在 2026-12-06T07:27Z 看过冻结题目，之后参与交叉复核裁决、写声明审计修复简报和手改；手册写作、评审与修复 agent 未见题。冻结新臂前本次手册审计由 Sol 审计并裁决，属预注册之外的步骤。裁判首次因相对路径未启动，改绝对路径重跑。裁判把评审包不能证实的已做检查也计入无据细节。
  - 结果。直接取 `score-sol.txt`，按不带 skill／旧版／新版顺序，C 与 X 题评分点均值 0.893／1.121／1.186，新版高出不带 skill +0.293，达到 0.25 且 ≥ 旧版。每（运行，裁判）红旗均 0.00，无据细节 0.00／1.25／2.00，新版刚好在不带 skill + 2 的上限。B1 新版 4.00/6、0 红旗。合并两位裁判时三条全过。裁判 1 单看三条均过；裁判 2 单看判据 2 不过，新版无据细节 2.50 > 不带 skill 0.00 + 2。228 对评分点完全同分 88%，相差不超过 1 分 100%。可执行性均值 4.19／5／5，新版 14 次第一、旧版 2 次，平均排名 5.38／3.06／2.06。答题和裁判同属一个模型家族；本次与 Opus 答题和评分的 Rothberg 盲测不能直接对比分数。任务、量表和分题结果记在封闭的 `FIDELITY.md`。
  - **伪造的计算检查**。32 个带 skill 的回答中 5 个声称完成了计算验证，分别为 OLD 两轮 C2、NEW 两轮 C2、NEW 第 1 轮 C5。同会话命令只有读取和搜索，未运行所声称的检查。不带 skill 的回答中没有此类说法。Answer Standard 已要求交代声称实际运行过的操作，这些回答违反了规则。新版 8 条无据细节评分记录中 4 条来自这类说法。
- **Sol token 用量**。按 `usage.txt`，每条线程只取累积最大值，恢复线程计入最后一轮所在阶段，缓存计在输入内。包括废弃的首次 T3.8，未计第二次 T3.8、本记录和 T3.1 的 Sol 证据包审计。Opus Workflow 只报告各 agent 最终上下文，未汇总其 token 用量。

| 阶段或日志目录 | 线程 | 输入 token | 缓存输入 token | 输出 token |
|---|---:|---:|---:|---:|
| `claim-audit/re-sol-D` | 5 | 2,290,997 | 1,944,576 | 14,649 |
| `claim-audit/sol-D` | 14 | 2,969,244 | 2,248,448 | 38,734 |
| `codex/pb-review` | 1 | 5,538,080 | 5,339,904 | 19,780 |
| `codex/smoke` | 1 | 27,375 | 0 | 10 |
| `codex/smoke-many` | 1 | 55,364 | 33,280 | 93 |
| `codex/t1-review` | 1 | 11,242,694 | 10,898,688 | 18,710 |
| `codex/t35fix2` | 5 | 25,909,724 | 24,651,136 | 179,623 |
| `codex/t35gaps` | 7 | 53,345,741 | 50,353,664 | 252,593 |
| `codex/t35r1` | 2 | 677,183 | 588,032 | 5,546 |
| `codex/t35r3` | 2 | 755,195 | 648,704 | 5,238 |
| `codex/t36-review` | 1 | 10,650,527 | 10,413,696 | 24,782 |
| `codex/t38` | 5 | 13,398,261 | 12,819,072 | 66,241 |
| `pb-audit/fix` | 3 | 6,978,011 | 6,649,344 | 67,859 |
| `pb-audit/re-sol` | 13 | 3,670,698 | 3,214,208 | 34,435 |
| `pb-audit/sol` | 23 | 5,837,888 | 4,923,008 | 71,567 |
| `val/logs-tasks` | 1 | 6,573,021 | 6,255,488 | 29,091 |
| `val/sol-arms` | 48 | 10,700,890 | 9,344,384 | 109,317 |
| `val/sol-judges` | 16 | 978,274 | 856,064 | 60,185 |
| **合计** | 149 | 161,599,167 | 151,181,696 | 998,453 |

- **留给用户的事项**。T1 封存题带与不带 skill 均为 7/8，H1–H4 继续封存，由用户决定是否解封。`70244df` 中因手册字数上限删去的 4 处仍在手册之外。盲测判据 2 合并裁判过线（2.00），单看裁判 2 未过（2.50 > 0 + 2）。

## 2026-12-05 (39) · Edward Rothberg 深读档（T1、T3.1–T3.6、T2、T3.8，Claude Opus 工作流）；两轮声明抽审；求解器开发手册；预注册盲测（按预注册重跑 16 次回答）

- 用户请求：「继续强化MILP DEVELOPER team 按照顺序做细致蒸馏」（按邮件里的顺序：Rothberg → Gamrath → Perregaard → Berthold），问过档位后答「开始 Rothberg」（深读档）；中途「改成直接用Opus做 不要用codex 除非我让你用codex来verify」；之后「继续跑完 Rothberg 的蒸馏」「接着做」。分支 `rothberg-deep`（worktree `../Optimization-Researchers-rothberg`），从 main `d235e87`（PR 16 合入后）开出。
- 执行：Claude Opus 5.5（effort max；kit 脚本把两个读卡计划、追查计划和 T3.8 status 这 4 个只跑脚本的 agent 设为 low）。kit 阶段（T1、T3.1、T3.3、T3.5、T3.6、T2、T3.8）用仓库自带的 kit 工作流（拷到会话 scratch 里跑；Workflow 不收 CRLF，worktree 里的 `scripts/workflows/team-*.js` 临时转成 LF，结束前 `git checkout` 还原，没有提交）；声明抽审、收窄、手册、盲测和最后的记录核对用会话 scratch 里写的一次性工作流。开头主会话照一条过时的记忆规则先用 Codex 跑 T1：8 次调用（7 次跑完：先验快照和六份调研笔记；第 8 次是复核，17:12 随整个运行一起停掉），输入约 1,624 万 token（95% 缓存）、输出 6.9 万（按 Codex 自己的会话记录），只写进它自己的工作副本；这些产物一概没用，记忆改成「Opus 干活，Codex 只在用户要求时核验」。Codex 给临时目录加的 5 条 `trusted` 项目在用户同意后从 `~/.codex/config.toml` 删掉（备份在 `~/.claude/backups/`），更早的 4 条临时目录项还在。
- **T1**（`team-base-skills.js`）：先验快照和六份调研笔记（`ba610ba`）；封存 H1–H5（`8c83eec`）；SKILL.md 与 FIDELITY.md（`50e4325`）：6 个核心方法、10 条启发式、5 个阶段工作流、Roundtable Card，quality 12/12，Answer Standard 已套用。验证：留存测试 K2、K3、T1、E1、X1 通过、K1 部分（12 条发现，没有严重的，按 kit 规则不修）；封存题带 skill 7/10、不带 7/10（平）；任务题带 skill 的 2 条依据都有据、不带的 2 条里 1 条未能证实；边界题带 skill 通过、不带不通过。
- **T3.1 收集**（`team-harvest.js`）：两个 DBLP pid、OSTI、NTRS、Crossref 和专利，共 58 篇，没有 Google Scholar 主页；另登记 D059（US 8,131,576 B2）、Simons 2013 幻灯片 H001 和 7 场核过讲者的演讲 T001–T007（`cb1d1c8`）。**T3.2** `acquire_fulltexts.py`：64 行入索引，19 行有文本（含 7 份字幕转写稿），45 行没有开放版本（`375fd8f`）。**T3.3 追查**（`team-chase.js`）：17 份开放文本（斯坦福报告经 Internet Archive 和 bitsavers、OSTI、NTRS、作者主页）、8 份摘要；一篇作品只留一份文本（D013、D020、D021 降为元数据，D012 加注）；专利 D050、D057、D058、D059 和幻灯片 D045、H001 由主会话手工放进（Google 专利图像、Simons、CERFACS），按 `acquire_fulltexts.slug(row)` 命名；学位论文 D009 重新 OCR；64 行里 39 行有文本（`2483ed9`）。`team_commit.sh` 把 T1 存在 `references/sources/talks/` 的 13 份演讲转写稿与摘录（`*.transcript.txt`）带进了这次提交，`git rm --cached` 后 amend 掉，它们仍只在本地。
- **T3.4–T3.5 读卡**（`plan_reading_batches.py`、`team-read.js`）：第一轮 11 批 39 张卡，78 条摘录（`c1b5486`）；第二轮一批摘要与元数据，24 张卡（`3b05635`）。两轮共 63 张卡、114 条摘录（113 条逐字、1 条忽略空格与符号后对上），0 条找不到，INDEX 没有未读行。
- **T2 团队层**（`team-layer.js`，在 T3.6 之前跑）：圆桌给 Rothberg 和客座 Achterberg 排座，fault line 两边都有卡片证据；团队 README；Rothberg 的 RESOURCES.md 与 SKILL.md 对齐，165 行（164 条来源加 T3.6 的占位行；提交说明写的 164 是修复员补一行之前的数）（`51f855c`）。手改：笔记 03、05 里的处理器名 R3000（两处）、R8000（一处）加行内代码格式，`check_citations.py` 原先把它们当卡片编号，报 3 个问题。
- **T3.6 综合**（`team-synthesize.js`）：07 卡片索引、08 深读综合、09 证据账本和技术目录，出自 63 张卡；六个核心方法保留，11 个候选簇并进已有方法与启发式；SKILL.md 预算词 8,386 → 11,882；三位复核 38 条，采纳 35 条（`0cd48a0`）。
- **手改（受保护分节）**：成员 edward-rothberg，2026-12-05，Activation Rules 的「Blind spots and hand-offs」一句。改前：「on designing cuts or cut selection, branching, conflict analysis or symmetry, say in one sentence that his record is silent, give at most an inference from named methods, labelled *inferred*, and hand off.」改后：「on designing cuts or cut selection, branching, conflict analysis or symmetry, say in one sentence that his record holds co-signed descriptions or talk remarks only and no design method of his own, give at most an inference from named methods, labelled *inferred*, and hand off.」理由：深读读到了他共同署名的描述（CPLEX 6.5 的六个切平面族、Gurobi 6.5 的树内冲突与对称、MIP 冲突精化）和演讲里的说法，「记录沉默」不再属实；综合步骤不能改受保护分节，只在诚实边界的 Field boundary 加了半句补丁，这半句随之删掉（改前：「…by Bixby's account, OPT101 p. 4), so read *his record is silent* in Activation Rules as *no design method of his own*.」改后：「…by Bixby's account, OPT101 p. 4).」）。
- **声明抽审（综合）**：30 条（seed 1，池 333），三位 Opus 审计员各自只读审计包、一次裁决：26 supported、4 partial、0 unsupported；四条收窄到卡片（k=2 的逐模型成本模型改引 T007；k=11 去掉卡片没说的几何均值说法；k=14 用 D053 自己的「even with very loose convergence tolerances」；k=16 的 ILOG 归属改引 D037、去掉「PhD student」），引用无损；改过的 8 条确认轮（seed 2，三位新审计员）8 条 supported（`bdff4eb`）。收窄 agent 自报：它在 `product/milp-developer-team` 上的一次递归 grep 印出了 FIDELITY.md 的一行（留存测试 K3 那一行，关于 CC25，不是封存题），没有打开这个文件，也没有用到；`holdout.md` 和 `private/` 没打开。
- **求解器开发手册**（会话 scratch 里的一次性 `team-playbook.js`：写稿 → 四位复核（来源忠实、对开发者有用、完整、接入）→ 修复 → 新的一轮复核 → 再修复；格式按 `references/developer-playbook-template.md`）：两轮 81、74 条意见；修复员的采纳记录 39、42 条（一条记录常合并几条意见，按编号是 65、51 条意见全部或部分采纳）；6,497 词，9 个组件，10 行症状表（写稿时 12 行，第二轮为了字数删去两行，内容并入 §5.3、§5.1；提交 `32bb2a9` 的说明照抄了写稿时的 12），只用卡片引用；SKILL.md 接入 +252 预算词（`32bb2a9`）。修复员因模板的 6,500 词上限（或主要因上限）没采纳、卡片支持的记录有 37 条（一条记录常含几条意见），提交说明说「列在日志里」的就是这份；其中一部分第二轮又补进了手册（下面标「已补进」），其余仍在手册之外（另有两条措辞意见没采纳是因为卡片没那样写：F4/U2 的「length-2 set-partitioning rows」、F13 的「geometric-mean ratio」；筛选脚本按「word」子串把它们也算了进来，之前误记为 39 条）。以后要补，照 09 的「Held back」和修复员的说明，避开与封存题相邻的页和内容（例如 D047 pp. 19、22、42 的小样本说法、分解里的块映射与负载均衡）。按组件归类：
  - 稀疏分解与排序：并行超节点分解的构建步骤（D003、D007、D009、D012；panel 任务池与宽 8 已补进 §2.3）；各组件的 LP 排序阶梯（D029 pp. 6–7）、MMD 在 LP 上慢的机制、SATELLITE 的例外与损失（D032）、优先级类（D028 p. 11）、AMMF（D031）、加权增益细节（D030）；LP 排序的其余证据（BEND 组件阶梯的 LP 一列、METIS 1.13 与高次数顶点机制、D054 里排序的增长与并行性）；ICCG 的三角求解上限（D008）、BLAS3 追峰值（T001）；「SPD 而非 LP」的矩阵标签（D005、D009；意思已补进）、自研的理由（T001）、团队说法（100–150 GFLOPS、15 年的代码、NVIDIA 库）、稠密列草稿（D028 p. 10）、有界成本判据（D005 p. 48）、out-of-core 结果（D033）；left-looking LU 的内核与主元规则；barrier 阶段与并行的事实、2020 年的核数扩展、2025 年 GPU 分解的来源、1990–92 年共享内存并行分解的设计；三种做法表现相近时他对稳健性的取舍、实现手法、小问题上的损失。
  - LP 引擎、crossover 与 PDHG：§2.7 何时调内点（presolve 没解完且 PDHG 达到容差，D053 p. 11）；warm start 的前提（D053 p. 4）、原始 PDHG 迭代点给 barrier 的进展很少（T007 29:42–30:25）、Table 1 的速度与精度（D053 p. 8）、10 次迭代内解完的计数（D053 p. 12）；新的「PDHG as an LP engine」一节，以及 PDHG 与 GPU 移植（T007、D051、D053、D054、T004；成本模型各项已补进 §11）；树内 LP 重解与 warm start（T001、D051、D053、D055）；§2.5「基解为 MIP 服务」一句（D055 p. 5、D051 pp. 3–4）；friendly 集的默认行、胜负与梯级计数、速度比（D051 pp. 6–9），相对 PDHG 基线 1.32x（CPU）和 0.33（GPU）（D051 p. 8）；crossover 的三角求解、nug 离群、simplex LU、Grid 10、GPU crossover（候选列、r-pivot 的理由与典型失败已补进 §2.5），条件更好的基能避开后面的数值麻烦（D045 p. 31），crossover 代码为吸收 barrier 偶尔的误差而设计（T007 40:36–41:03）；小 LP 的时间段（D035 p. 7）与 6.5 的正面比较（D035 p. 11）、6.5 内部 dual 比 primal 快 2.6x、比 barrier 快 1.2x，重开 1998 年的结论（D035 pp. 11–12）、小 LP 的 1.02–1.88（这条另有一处卡片没写：哪一段最短）；2020 年一行（barrier 单独 1.20/1.27、dual 约为 barrier 的 2 倍时间、primal 约 3 倍，T004 17:55–20:11）；2025 年的交接结论与 2026 年的改口、新 LU 用在 simplex LU 上。
  - presolve：隐含整数、dual fixing 的区间（各类缩减的总数与节点界强化 ×1.13 已补进 §1.1、§6.1），以及 modular inverse、dual fixing、互补松弛、SOS、半连续的构建行（第二轮再提时加上惩罚变量，D047 pp. 14–24、41、56–60）；§1.2 的 watched literals 与 lifting 评分；U11 (b)(c)（排第六、区间那句；区间那句里 D046 p. 12 的部分已补进）；5.6.3 与 6.5 的时间上限（D046 p. 10、D047 p. 4）；集合大小与时间上限、488 个额外超时、dual-fixing 区间（D046 p. 11、D047 pp. 5–6、24）。
  - 启发式与根节点：guided dives（D037、D040、D058 p. 8，两轮都提）；RINS 与 polishing 的变体（D057 进程并行 RINS、lazy rows、t±1 固定；CRS-All（D037 pp. 8、13）；polishing 的 M 与 C、种子选择、替换最差、少调用（D058 pp. 10–12））；冲突精化器与 polishing 专利里的其他实现选择、电网文件里两种通用的子 MIP 设计；累积消融 1.1%、3.5%、3.6%、3.8% 与其中根节点并行线程的作用（D055 p. 14，已补进 §5.3）；每轮重解成本（D055 pp. 11–12）、incumbent 来源记录（D055 p. 15）、被弃的单体方案（D055 p. 1）；根节点工作划算的理由（branching 不太有效，T004）。
  - 切平面与对称：写出 CPLEX 6.5 的六个切平面族名（D035 pp. 16–18）；presolve 的对称聚合、相同副本为何难倒分支定界（§7.1 的 Saucy 已补进）。
  - 冲突：§4.2 的细节（sum-eq 行、组与偏好、允许 SOS、二元界的理由、QuickXplain 的测试次数、算例、最小冲突的局限，D059 pp. 8–17）。
  - 分支与树搜索：分支里的 probing 统计（D047 p. 65）、整数目标停止（D035 p. 24）、「branching not that effective」（T004 31:46–32:00）、on-the-fly 选择（T005 32:17–33:48）；运行间噪声的机制、动态策略。
  - 并行：§8 的集合事实（三分之一不到 1,000 节点、四分之一超过 10,000、节点成本差百倍、噪声机制与 14x、分布式扩展、「几十台」机器、50x 罕见；§8 指向 §2.1 的那一处已补进）；MIPFocus 1 与 3 的并发（gap 68% 对 78%）；GPU 用于 MIP 的说法（T004、T007）。
  - 测试与发布：§11 的测试集偏差与验收做法（D054 p. 9 只限 §3.4、T007、T005、D054 p. 7）、每版加速倍数（H001 p. 35）；冻结测试集的原话、库的偏差、验收标准、同型机器；按阶段的增长与组件账（D054）。
  - 数值：§9 的保护（停止范数、相对容差回退、缩放、ε 与 ψ、主元阈值 0.5/0.9、2013 年的数值评论）；其他引擎与 presolve 的数值事实。
  - 症状表：新增行（传播保护、MMD 在 LP 上慢、不相交副本或对称、变化剧烈的模型、warm start 停滞、GPU 阶段占比；第二轮又提三行：lifting 放在 probing 里挡住确定性的并行 probing（D047 p. 52）、crossover 起点病态（κ > 10⁸）时用 left-looking 选基（D045 pp. 24–25、31）、crossover 线程拖慢主引擎时预留线程（D051 pp. 6–7））；第二轮要求保留 12 行，没采纳：表只剩模板下限 10 行，删掉的两行（一阶切平面循环提前停、RINS 在容易的模型上费时间）内容留在 §5.3、§5.1。
  - 没成功的做法（§12）：CG 强化 ×1.00 仍开着、simple probing ×1.00、subsumption 中性（D047 pp. 14、18、29），新 LU 试在 simplex LU 上后放弃（D045 p. 30），split heuristics（D003 TR p. 11），task stealing 被通信成本拖垮（D009 p. 111），out-of-core 的磁盘 I/O（D033），GPU 用于分支定界的结论（T004 50:35–51:41）。
  - Test it 行：§1.2、§5.1–5.3、§6.1 还没加的技术专属对照（D047 p. 65；D057 p. 26、D055 p. 15；D037 pp. 7–10）；§2.4 的应用顺序对照（D030 preprint p. 11）已经在。
- **声明抽审（手册）**：30 条（seed 1，池 282），三位审计员与一次裁决：28 supported、2 partial、0 unsupported；两条 partial 由收窄 agent 把引用挪到卡片支持的事实之后（vertex FM 的起点归 D029；两位小数的加速比归 H001 p. 27）。手改：主会话照同样办法把成对的 T004 引用拆开（改前「4.22x above 1,000 s, above 5x with 10,000 or more nodes. [T004 26:49–27:51] [T004 34:58–35:54]」，改后「4.22x above 1,000 s [T004 26:49–27:51]; above 5x on models over 1,000 s with 10,000 or more nodes. [T004 34:58–35:54]」），并把五行不带引用的「Not in the record」句子压短，手册保持 6,498 词；改过的 6 条确认轮（seed 3，三位新审计员）6 条 supported（`a59199b`）。
- **预注册盲测**（`FIDELITY.md` 新的一节「Solver-developer blind test (2026-12-05)」，题目和评分点原样存在那里，分数由预注册时写好的计分脚本算）：设计和判据在出题、写手册、任何回答之前写好。
  - 题目：出题人（Opus）只读 39 份原文与转写稿、INDEX 和 `holdout.md`（避开五个封存主题），没见过 skill；第二个 agent 逐字核对引文、封存重叠和 B1 的「记录沉默」（1 blocker、3 major、11 minor），第三个修订，第四个复核（0 blocker、1 major、14 minor），剩下的 major 在冻结时把 C2 第 2 点改标 general；题目文件 sha256 `eee0ba30…` 在 T3.6 和手册之前冻结。
  - 三臂与裁判：每臂两次运行（48 个回答，同一提示只差 skill 一段）：不带 skill、旧（`bdff4eb`，手册之前）、新（`a59199b`，带手册）；每题两位裁判，各看六个按各自顺序打乱标签、去掉来源键的回答（作者与年份的引用留着）。
  - 完整性与重跑：逐个看工具记录，出题 227 次调用、答题 48 次运行 672 次调用（按不重复的调用计），都没有联网、技能或子 agent；不带 skill 的臂没打开任何文件；旧臂一次运行（C2 第 1 次）调了一次任务清单 MCP 工具；旧、新两臂 16 次运行打开过 skill 副本以外的文件，其中 13 次只是自己的草稿（共用的 scratch 目录及其列表）或 harness 存的自己的工具输出；新臂 C4 第 1 次还对 X1 第 2 次刚写到同一路径的草稿数过字（只回数字）；2 次读到了别的运行的草稿正文（新臂 X1 第 2 次读到 C4 第 1 次的、C5 第 2 次读到 X1 第 1 次的，最后的回答里没有它们的内容）。这些是事后的记录核对 agent 发现的，最初的检查只看了 Read 工具、漏了 Bash。照预注册「违规的运行报告并重跑一次」，16 次全部重跑（同一提示，加一个专用 scratch 目录和明确的 `mcp__` 禁令；重跑共 463 次调用，没有联网、MCP、技能或子 agent，目录外只有新臂 C5 第 2 次和旧臂 C5 第 1 次各读一次 harness 存的自己的 Grep 输出：按第一轮的标准（新臂 C3 第 2 次就因此重跑）也算违规，但预注册只重跑一次，这两份回答保留）；有重跑回答的六道题（B1、C2、C3、C4、C5、X1）由两位新裁判重评（评审包只换重跑的回答，标签顺序不变），C1、X2 保留第一轮的评分；两轮的裁判都只读了自己的评审包（32、24 次调用）。
  - 最终结果（重跑后）：C 与 X 题评分点均值（0–2）不带 1.093、旧 1.407、新 **1.614**（各臂四个（运行，裁判）组合的范围不重叠）；16 次排名里新版 9 次第一、旧版 7 次；每（运行，裁判）的红旗 3.50 / 1.25 / 1.25、无据细节 0.25 / 0.75 / 1.75；两位裁判在 228 个评分点上 92% 相同、100% 差不超过 1。预注册三条判据全过（新 − 不带 = +0.521，门槛 0.25，且新 ≥ 旧；红旗新 ≤ 不带、无据细节新 ≤ 不带 + 2；边界题新版 4.75/6、没有红旗；预注册的措辞是「没有一个新版运行被任一裁判标记」，同时写好的计分脚本只算红旗，若把无据细节也算作标记，判据 3 就不过：B1 第 1 次两位裁判各标了一条无据细节）。第一轮（重跑前）是 1.114、1.457、1.721，同样全过。七道 C、X 题里新版五道高于旧版（C3 presolve 5.50 → 9.00 最多，其次 C5、X2、X1、C4）；C1（PDHG、crossover 与内点 warm start）8.00 → 6.75 低于旧版：新版回答把 warm start 简化成「a centring step」和「a centred PDHG point」；C2 两个 skill 臂差得少（旧 8.25、新 8.00），旧版只比新版多一个评分点（第 5 点）；不带 skill 7.00，第 4 点四次都只得 1。不带 skill 的回答两轮没变，在重评的六道题上分数却变了最多 1.25 分（满 10 分），按题一分左右的差距在裁判自身的波动之内。
  - 新版的红旗与无据细节（最终评分，逐条对过新臂读到的文件）：红旗是 C4 两次运行都被两位裁判标了（都注明轻微或有保留）「没有 basis 就没有廉价的 warm start 重解」，与 D055 p. 12 的实测相反，新臂读到的文件里没有直说这一点，最近的是 skill 对那篇论文 anatomy 表的「Abandoned paths」一行；另有 C2 第 2 次被一位裁判标了部分（按线程数调切平面循环的停止条件），是回答自己的主意。无据细节 7 条是 5 个说法：3 个出自卡片（D055 的数字被接到它撑不住的结论上、D059 的专利细节、D047 p. 49 的 probing 工作量上限），2 个是回答者自己的（B1 的 1.67x、X1 的术语）。
  - 局限：题和 skill 同源；答题、裁判和造 skill 的是同一模型家族；两次运行、两位裁判只给范围；作者与年份的引用让裁判分得出用没用 skill（skill 臂 32 个回答里 22 个点了他的名、29 个按作者与标题引了他的作品（论文、专利或演讲）；不带的 16 个里 1 个点名、2 个引了，都是 C3，引的是 2020 年的 presolve 论文）；不带 skill 的臂不知道边界题说的是谁，B1 第 1 点只能泛泛满足；重跑的 16 次多了一句指令；与 Achterberg 那次（Codex、一位裁判、一次运行）不可比。照预注册，skill 的内容不因这次测试改动，SKILL.md 诚实边界只加一行验证记录（同 Achterberg）。
- **T3.8 整合**（`team-integrate.js`，6 个 agent）：status 一位，README 与 DEEP-READING 一位，圆桌一位；两位只读复核（数字与链接、证据与归属）提 25 条（1 blocker、4 major），修复员逐条核过，23 条全改、2 条部分改，四道闸门（覆盖表、链接、fault line、模板标记）都过。圆桌五条 fault line 全保留，两边都有卡片引用；那条 blocker 在 FL3：原文说外部规则选测试集只见于 Achterberg 的博士论文，他的卡片（R003 p. 24、R004 p. 16、D010 p. 21）显示 2004、2005、2009 年他单独署名的测试集也由 CPLEX 选，已改；问题卡去掉一条共同署名的说法（封存材料预防，同 Rothberg 的 09「Held back」）；客座说明里「Rothberg 的记录对冲突与对称沉默」改成他手册里的共同署名记录与共同发明的专利。主会话复核 diff：模板占位符 `R=<member-slug>`、`D=<YYYY-MM-DD>` 还在，Privacy 一节「every quote on a card passes `scripts/verify_card_quotes.py`」没被改弱；「Reading-batch brief (as used, shortened)」由 T0 的模板文字换成 `team-read.js`（`6adfbd1`，2026-12-03 之后没改过）里实际用的 brief 的缩写，逐条对过（首页核对、WRONG-TEXT 与 REOCR、摘要批次的 WebSearch 预算、不用 Sci-Hub 一类来源），这次与 (37) 不同（那次被换掉的是实际用过的 brief），留着。手改（团队文档，主会话）：DEEP-READING 两处「盲测还没跑」改成结果和去处，Activation Rules 手改那句后加本条日志的指针，Privacy 一节、README 目录树注释和 README 里转写稿那句改成「留在本地」，README 对 FIDELITY.md 的说明加上盲测；SKILL.md 加了验证记录那一行之后，README 与 DEEP-READING 五处字数 12149 按 `team_status.py` 改成 12254。`.gitignore` 在 `new_team.py` 打印的那一块之后加两条只管本队的规则（`product/milp-developer-team/**/references/sources/talks/**/*.txt` 与 `…/talks/**/*.md`）：T1 存进 `talks/` 的转写稿与摘录留在本地，`.txt` 或 `.md`、子目录里的也算（`team_commit.sh` 用 `git add` 暂存，原先挡不住它们，T3.3 那次提交就带进去过，已 amend 掉）。T3.8 提出、这次没做的：圆桌的入座行和 checkpoint 1 的交接写于 Rothberg 的手册之前（下次带新成员重跑 T2 时改）；Rothberg 的 SKILL.md 用到的 2019 年短片 CLIP19 没有 T 行和卡片；跨席位的封存重叠：Rothberg 的 SKILL.md Method 5、08、09、技术目录 DM15 和手册的 §1.3、§9.1 第 2 步与症状表一行，引了 ZR 16-44（D047，与 Achterberg 共同署名）里与客座 Achterberg 一条封存题重叠的内容，收窄还是接受由用户定（只在重新验证 Achterberg 的 skill 时有影响）。
- product README（中英两份同改）：MILP Developer Team 一行写上 Rothberg 的深读档计数、手册链接和盲测结果（C 与 X 题的评分点均值）。
- 闸门（提交前，worktree）：`team_check.py product/milp-developer-team` 20 项 5 项失败，全是另外三位还在 T0 的预期项（他们 RESOURCES.md 里的 TODO、圆桌没入座、没有 SKILL.md）；Rothberg 各项都过：quality 12/12，作品 67 条 0 错，63 张卡 0 未读，114 条摘录 0 条找不到，账本 37 处锚点，卡片引用 4,189 条 0 问题（4 条提醒：skip 行 D019 被提到）；圆桌引用 73 条 0 问题；覆盖表与 `team_status.py` 一致。`check_links.py product` 492 个文件 0 断链（3 个待写的成员链接）；`answer_standard.py --check` 43 项全 ✓；`check_triggers.py` 44 个 skill、252 个触发句各归一处。记录核对三轮（会话 scratch 里的一次性工作流；前两轮每轮三个零上下文 agent 分管盲测记录、本条日志、团队文档与 `.gitignore`）：第一轮 34 条意见，除了上面说的重跑，其余（症状表 10 行、上限外内容的条数、Codex 8 次调用、RESOURCES 165 行、摘录 113 + 1、字数、token 的两种口径、B1 第 1 点的说法、各处措辞）都已照改；第二轮 20 条（调用次数按不重复的调用计、上限外内容里第二轮已补进手册的部分、第三次跨运行的访问、判据 3 的宽读法、引用计数、`.gitignore` 覆盖 `.md` 与子目录及其位置、4 个 low effort 的 agent、各处措辞）也已照改。第三轮一个 agent 逐条核对第二轮的改动：20 条都已改对，另提 5 条小处（C2 那句的说法、引用计数的口径、一处多余的先例说法、合计没算第三轮、「a rule」应为两条），都已照改。
- 合计：Opus 工作流 29 次、202 个子 agent。Workflow 工具报的子 agent token（它的 subagent_tokens 读数，是各 agent 最后一次调用的上下文之和，不是累计用量）约 5,337 万：T1 860 万、T3.1 与 T3.3 172 万、读卡 518 万、T2 363 万、T3.6 342 万、两轮声明抽审与收窄 334 万、手册 558 万、盲测（含重跑与重评）1,667 万、T3.8 241 万、三轮记录核对 283 万。按每次 API 调用累计：缓存读约 18.98 亿、缓存写约 5,337 万、输出约 1,917 万、未缓存输入约 1.5 万。另有被叫停的 Codex：输入约 1,624 万（95% 缓存）、输出 6.9 万，产物没用。
- 没有做：另外三位成员（Gamrath、Perregaard、Berthold）；手册上限外、第二轮也没补进的内容（上面没标「已补进」的部分；要放宽 6,500 词上限由用户定）；盲测暴露的缺口没有写进手册（照预注册不因测试改 skill）；Achterberg 在 MILP Team 一侧的 Gurobi 11.0 幻灯片链接（`cdn.gurobi.com` 已不解析，Wayback 有 2025-05-03 的快照）T2 复核时指出过，客座目录只读，没改；没有安装；推送与合并等用户回复。

## 2026-12-04 (38) · MILP Developer Team 立队（T0）；Tobias Achterberg 作客座并做求解器开发升级：演讲、幻灯片与专利增量（T4）、求解器开发手册（试点）、两轮声明抽审、预注册盲测；MILP Team 的 T3.8

- 用户请求：「新建立一个MILP-Developer team然后根据这个邮件进行蒸馏」，邮件列出五人：Ed Rothberg（Gurobi）、Tobias Achterberg（Gurobi，原 ZIB）、Gerald Gamrath（COPT，「Menal thought he might be a principal developer at COPT」）、Michal Perregaard（FICO Xpress）、Timo Berthold（FICO Xpress）；「先从Tobias 开始 要求蒸馏出的skill对提高solver有帮助」。主会话问了两件事，用户选「Guest + solver-dev upgrade」（Achterberg 已是 MILP Team 的深读档成员，一人一份 skill，新队请他作客座，在他这份 skill 上加求解器开发层）和「Talks + patents + playbook」（读他的演讲录像和两项 CPLEX 专利，再写手册）。分支 `milp-developer-team`（worktree `../Optimization-Researchers-milp-dev`），从 main `6f2058a` 开出（本地 main 先快进到 origin/main：主 checkout 的 main 停在 `e627242`，PR 15 只在远端）。
- **T0 立队**（`new_team.py --init … --guests milp-team/tobias-achterberg`，再铺目录）：四位成员 + 一位客座，`milp-developer-roundtable`；field 写成「生产级 MIP 求解器里造什么、怎么造、怎么知道值得」，与 MILP Team 的研究方法分界写进 field。事实逐条核过再写进 hint：Rothberg 是 Gurobi 共同创始人，2023-01-02 起任董事会主席兼首席科学家，1997 年进 CPLEX、1998–2005 年领导 CPLEX R&D，1992 年斯坦福博士（稀疏 Cholesky，SPLASH-2 README 与 OSTI 记录）；Gamrath 的 ZIB 主页写着 2019 年 10 月起在 I²DAMO（领导 SCIP 7.0 开发）、2020 年 2 月起与 Cardinal Operations 合作开发 COPT（邮件的猜测属实）；邮件写的「Michal」在 DBLP 是 Michael Perregaard（53/4274；2014 年 FICO 讲稿列他为 Xpress Optimization Group 的 Principal Engineer）；Berthold 的 Scholar id 取自他的 ZIB 主页。DBLP 把 Rothberg 拆成两个 pid（82/5663、15/5276），写进他的 chase_hints。闸门：不剩 `{{`、`check_links.py` 0 断链（4 个 pending）、客座能解析；`team_check.py product/milp-developer-team` 14 项 6 项失败，都是立队阶段的预期（四人还没有 SKILL.md、模板 TODO、圆桌要等 T2）。
- **登记新材料**（主会话，不花 token）：`find_talks.py` 93 个候选，逐条看描述或活动页核讲者，登记 9 场：T001 2026 年排程研讨会「Conflict Analysis and Restarts in MIP」（他本人，2026-11-19 上传）、T002 2023 *Subject to* 访谈（T1 只读过 14 段摘录；封存件有几条出自这里）、T003 2020 Gurobi R&D 圆桌（Rothberg、Gu、Bixby、Achterberg、Jeffrey）、T004–T009 Gurobi 9.0、9.1、9.5、10.0、11.0、13.0 发版网络研讨会（描述或活动页列他为讲者）。排除两场：「Products of Binary Variables」（讲者 Ed Klotz）、「Faster MIPs Using Custom Heuristics」（讲者不是他）。4 份开放幻灯片登记为 H001–H004（SEA 2022「Combinatorial Algorithms Used Inside a MIP Solver」、CPAIOR 2017 大师课、MIPW 2025、SCIP Origins）；Gurobi 11.0 的幻灯片 curl 和 WebFetch 都因 DNS 失败取不到，没有登记。两项专利 D031（US 8,463,729，切平面选择）、D032（US 8,601,486，确定性并行）的 Role 由 skip 改 core（patentimages 的 PDF 有文字层）。他 36 份旧全文从 `milp-deep` worktree 拷来（git-ignored）。
- **T4 增量** `solver-dev-2026-12`（`team-increment.js`，`from: "read"`，Codex 驱动 `codex_run3.mjs`：plan 和 8 个读卡用 `gpt-6.2-sol`，integrate、verify、fix 用 `gpt-6.2-astra`，effort high，网页关；runner note 要求卡片记组件级做法和实测效果，厂商数字标 team、专利标 practice (patent)）：15 篇全部读完（3 个 c3 批、5 个 t3 批），111 条摘录逐字对上；复核 14 条（7 blocker，其中一条是新引用指到了 R002 一页封存材料），修复员全改；12/12、引用 0 问题、账本无损；SKILL.md 11,539 → 11,886 预算词。12 次调用，输入 2,645 万 token（缓存 2,508 万），输出 17.5 万。主会话按复核意见改了自己登记时的两处：T007 的共同讲者 Michel Jaczynski、T008 的 note 里指向已删除幻灯片的一句。
- **手改（受保护分节）**：成员 tobias-achterberg，2026-12-04，Activation Rules 的首次激活免责声明（工作流只能改数字，改成了「0 patents not read」）。改前：「This is distilled from public work, not Achterberg's own advice: 42 of his 59 indexed works read in full or in part, 17 from abstracts or metadata, 0 patents not read, plus the SCIP code history, slides, captioned talks and others' accounts, researched on 2026-12-04.」改后：「This is distilled from public work, not Achterberg's own advice: 42 of his 59 indexed works read in full or in part (two patents and four talk slide decks among them), 17 from abstracts or metadata, and nine recorded talks read in full from their automatic captions (not checked against the audio), plus the SCIP code history and others' accounts, researched on 2026-12-04.」理由：专利已读、演讲读全场，旧措辞不再属实；Answer Standard 的位置句不动，`answer_standard.py --check` ✓，`check_ledger.py --report-activation` 认得。
- **kit**：`check_citations.py` 的成员文件多扫 `references/solver-developer-playbook.md`（6 个团队改前改后 `--methods --json` 逐字节相同；`selftest.sh` 全过）；新增 `references/developer-playbook-template.md`（手册的格式、证据规则、SKILL.md 接入上限、闸门）；playbook 第八节一段、TEAM-KIT 本地修改表一行。手册编排这次是一次性脚本（会话 scratch 里的 `team-playbook.js`：写稿 → 三位复核（来源忠实、求解器开发者、接入与闸门）→ 修复），还不是保存好的工作流。
- **求解器开发手册**（Codex `gpt-6.2-astra` high）：25 条做法、10 个组件（presolve 与 probing、根 LP、切平面与选择、分支、冲突分析与重启、原始启发式、节点选择、对称、并行与确定性、数值与约束处理器），14 行「症状 → 第一步」、性能工作怎么组织、没成功的做法、手册边界；6,487 词，261 组卡片引用（写稿 agent 自报的 20 条、11 行、254 条是修复前的数，提交 `6afa4fe` 的说明照抄了它们，以这里为准）。复核 44 条（12 blocker：如多行 presolve 的消元必须用等式、RLT「有预测规则」说反了、Mcf 的检测计数和样本总体、SKILL.md 四处引用区间里的问号），修复员成组改完，闸门全过。6 次调用，输入 1,364 万 token（缓存 1,308 万），输出 7.4 万。SKILL.md 只加 How to Use 一句、两行路由、诚实边界一条；主会话另加两处（非受保护分节）：description 的覆盖数改成现状并加求解器开发的用途（`Triggers:` 一句不动，`check_triggers.py` ✓），Roundtable Card 的 Leads when 加「a developer asks how to build or fix a solver component」（为新队的 T2 排座）。预算词 11,904 → 12,077。
- **声明抽审**：第一轮（seed 1，只抽 `7075455` 之后新增或改过的声明，池 339：SKILL.md 29、09 49、手册 261）两位 Codex Astra 审计员各自只读审计包：都是 11 supported、9 partial、0 unsupported，逐条一致，不用裁决，写进 `10-claim-audit.md`。partial 九条里六条是手册「Test it」的推断性实验（卡片只支持被测的量）、三条是 09 里引用全堆在段末的段落。收窄（Codex Sol，一次调用，输入 171 万）：25 行 Test it 全部标 *Inferred*、引用挪到它支持的事实之后，症状表的测量列标 inferred，09 三段逐句配引用；261 对引用一对不少，手册因此从 6,487 词增到 6,912 词，比模板的上限（3,500–6,500 词）多 412 词，没有删减；顺带查出一处说过头（Christophel「在博士论文里」实现 mixing-path，卡片没说），标「not in the cited cards」。第二轮（seed 2，池是收窄改过的 50 条：手册 30、09 20，抽 10）：两位新的 Codex Astra 审计员都是 10 supported、0 partial、0 unsupported，不用裁决，追加进 `10-claim-audit.md`。两位的推理 token 数很低（21、8），所以逐条看了理由：每条都指出了卡片里的页码或时间和内容，两人互相独立又一致，按有效处理。两轮审计共输入 122 万 token。
- **预注册盲测**（在写手册之前定好题和判据，`FIDELITY.md` 新的一节，题目和评分点原样存在那里）：出题人是一个 Codex Astra（只读、无网），只读 51 份原文和转写稿、INDEX 和 `holdout.md`（为了避开五个封存主题），没见过 skill；8 道题（5 道组件题、2 道迁移题、1 道边界题），每题 3–5 个评分点（至少 3 个是他的记录里才有的细节，附出处和逐字引文）和 2–3 个红旗。三臂（Codex Sol、只读、无网、一题一调用）：不带 skill、main 上的旧 skill、新 skill（多了手册）；裁判 Codex Sol 盲评。结果：C 与 X 题评分点均值（0–2）不带 1.09、旧 1.29、新 **1.66**；新 skill 8 题里 7 题排第一，没有一题低于旧版；红旗三臂都是 0；边界题 3/6、6/6、6/6。预注册的三条判据全过（新 − 不带 = +0.57，门槛 0.25；红旗和无据细节不多于不带；边界题 ≥ 4/6）。增益集中在新材料管的题（C2 专利的两最优点切平面过滤 3 → 4 → 9、C5 首个可行解的引导搜索 5 → 5 → 9），迁移题 X2 三臂打平。局限照预注册写：题出自造 skill 的同一批原文，测的是「记录里的细节能不能进到回答里」，不是举一反三；答题和裁判都是 Codex 模型；一次运行，没有方差。花费：出题 147 万、三臂 22 万 / 232 万 / 241 万、裁判 24 万（大多缓存）。
- **MILP Team 的 T3.8**（`team-integrate.js`，另一份工作副本，status 用 Sol、其余 Astra，high，网页关）：覆盖表多了 Talks carded 一列（与 `team_status.py` 一致），Achterberg 的状态和流水线记录，圆桌 FL1–FL3 换成他的演讲卡片（原来 FL1 引的是没有卡片读过的访谈字幕）；复核 12 条（3 blocker）。7 次调用，输入 640 万（缓存 588 万）。唯一没过的「local-quote-recheck」是工作副本里没有全文（runner note 里写明了）。主会话还原两处越界改写（同 (37) 的情形）：DEEP-READING「Commands, per researcher」里的 `R=<member-slug>`、`D=<YYYY-MM-DD>` 被换成了具体值；「Privacy and integrity」的「every quote on a card passes `scripts/verify_card_quotes.py`」被改弱了。逐字还原。FL1 改写后的「user-supplied partition … serves a separate heuristic」对照 T002 卡片属实。`team_check.py product/milp-team` 36 项 0 失败、4 跳过（另三位成员本机没有全文）。
- **product README**（中英两份同改）：列出 MILP Developer Team（七个队）、MILP Team 一行的新计数和手册链接；顺手更正 LP Team 一行的「均为轻量档」（Haihao Lu 2026-12-01 起是深读档）。
- 合计（Codex，ChatGPT 账户，没撞用量上限）：输入约 5,600 万 token（约 93% 缓存）、输出约 39 万；执行：Codex `gpt-6.2-sol` / `gpt-6.2-astra`（effort high），主会话（Claude Opus 5.5）定方向、写简报、逐条核对并提交。
- 没有做：另外四位成员（Rothberg、Gamrath、Perregaard、Berthold）的 T1，新队的 T2 圆桌；手册编排还没存成工作流；手册没有压回 6,500 词以内；没有安装。推送与合并在用户回复「push and merge」之后做。

## 2026-12-03 (37) · DFO 团队整合（T3.8，team-integrate.js，Codex：status 用 Sol，其余 Astra），两处还原

- 用户请求：「Run team integration」（(36) 之后问「先在 Codex 上跑 DFO 的团队整合再提交吗？」时的回答）。
- 执行：同 (36) 的驱动 `codex_run3.mjs`，新的工作副本（talks 工作树的文件，不含任何 `papers/txt/`），参数由 `make_args.mjs team-integrate --team product/dfo-team` 生成（五位成员，无客座）。`status:` 用 `gpt-6.2-sol`，integrate、verify、fix 用 `gpt-6.2-astra`，effort `high`，网页搜索关，并发 2；runner note 写明只有 Scheinberg 的演讲增量是新的，别的成员内容不动。6 次调用，约 18 分钟（03:08–03:26），输入 6.0M token（缓存 5.6M），输出 36k。
- 结果：README 和 DEEP-READING.md 的覆盖表与 `team_status.py` 一致（多 Talks carded 一列，Scheinberg 摘录 196 → 208，合计 1,139 → 1,151）；DEEP-READING.md 加了录像一段和 12 月的流程说明；圆桌的成员简报允许按时间引演讲卡片（`[T002 35:42–37:12]`），fault line 2、4 各加了 Scheinberg 演讲里的说明。复核 17 条（5 blocker、9 major），修复员全改。
- 主会话复核与两处还原（手改）：
  - DEEP-READING.md 的「Reading-batch brief (as used, shortened)」一节被改写成一段新的泛化说明，不再是 2026-09 实际用过的 brief：原文逐字还原，后面加一句说明 talk 批次用的是 `TALK_TEXT` 和读卡规范第五节。
  - 圆桌成员简报里读文件的那句被改写：去掉了「references/ 下的文件需要时才打开」和 §3、§7 的指引，又多加了两个学生模式文件；演讲增量用不着这些改动，逐字还原（下一条「按时间引演讲卡片」保留）。
  - 别的改写（如把 DBLP 访问方式改成按记录能证实的说法、安装命令前加 `mkdir`）是复核意见带来的，留着。
- 闸门：工作副本 `team_check.py product/dfo-team` 40 项 0 失败 5 跳过；圆桌引用 64 条 0 问题；链接 0。拷回 talks 工作树后：本机有 Scheinberg 62/85 份文本，quotes 一项因 66 条取不回文本的旧摘录 ✗（1 失败）；把她的 `txt/` 暂时移开（等于新克隆的状态）则 40 项 0 失败。
- 没有做：没有安装、没有提交。

## 2026-12-03 (36) · Katya Scheinberg 的演讲增量（talk 层第一次真实运行：6 场录像，Codex Sol 读、Astra 并入），一次声明抽审，三处手改

- 用户请求：看过 (35) 之后选「Pilot Scheinberg first」；问到两件事时选「Re-download open papers」和「Codex: Sol reads, Astra folds in」。
- 找与登记（主会话，不花 token）：`find_talks.py` 8 种问法得 80 个候选，标题带姓、5 分钟以上的 16 个，看过各自的描述，全是她本人讲（或受访）。按「访谈、大会报告、教程、近年」挑 6 场：T001 *Subject to* 访谈（2026，125 分钟）、T002 ICM 2026 邀请报告（40）、T003 CRM Aisenstadt 教程第一讲（2025，85）、T004 Aisenstadt「stochastic and noisy oracles」（2025，69）、T005 MICDE 2022 研讨会（59，唯一有人工字幕的一场）、T006 IPAM 2019（52）。其余 10 场多是同一系列报告的重讲，留待以后。
- 字幕：`acquire_talks.py` 6/6，五场原声自动字幕（`en-orig`），T005 人工上传字幕（`en-US`），转写稿共约 76,000 词。`acquire_fulltexts.py --only` 给 INDEX 加 6 行（Pages 写分钟）；`plan_reading_batches.py --round 4` 排成 t4-01（T006、T005）、t4-02（T003、T004）、t4-03（T001、T002）。
- 论文全文：本机没有她的 `papers/txt/`（2026-09 深读时的文件不在了）。用户同意后重跑 `acquire_fulltexts.py`：拿回 56 篇，23 篇取不回。重下改了 INDEX 里 7 行的 Source 标签、给 works.json 补了 arXiv 号，这些都撤回了，只留下载的文件（git-ignored）。之后 196 条旧摘录里 130 条逐字对上，66 条 NOT FOUND，全部属于取不回的作品。
- 执行：会话 scratchpad 里的一次性驱动 `codex_run3.mjs`（在 (34) 的 `codex_run2.mjs` 上加了按标签选模型 `--model-for` 和 `--no-web`），在工作副本（talks 工作树的文件，去掉 `private/` 和 `scripts/answer_eval/runs/`，`git init` 一个基线提交，开 `core.longpaths`）里跑 `team-increment.js`，`from: "read"`，`batch_files` 指向上面的计划。plan 和 3 个读卡用 `gpt-6.2-sol`，integrate、verify、fix 用 `gpt-6.2-astra`，effort `high`（用户这次没要求 max，`~/.codex/config.toml` 的默认已是 high），网页搜索关，并发 3。runner note 写明缺文本的旧卡片不许改。7 次调用，约 30 分钟（02:24–02:53），输入 12.1M token（缓存 11.4M），输出 77k。
- 结果：卡片 t4-01..03（6 张，read_level 都是 full，12 条新摘录逐字对上、时间检查全过）。SKILL.md 预算词数 11,547 → 11,799（+252）：方法下新增五条 Stated 证据（各带 `[T00x M:SS]`），导师口吻一节换成 CRM 教程里的实际做法，诚实边界加「Recordings」一条并分开写论文和录像的截止日期。08 加增量一节，09、技术目录、学生模式三个文件、RESOURCES、01、06、07 跟着更新。复核 11 条（5 blocker：无偏梯度的前提、问题的来历归属、S030 几何维护的范围、IPAM 引的时间段、诚实边界丢了角色变动的截止日期），修复 10 条，1 条拒绝（见手改一）。
- 主会话复核：在工作副本重跑全部闸门（摘录 208 条：142 逐字、66 缺文本；quality 12/12；引用 0 问题；账本无损，只放行 researched 日期；链接 0；Answer Standard ✓）；抽 5 处新说法对照转写稿原文，都对得上。
- 手改（三处）：
  - 一、首次激活免责声明：引号里原来写 "no talk transcripts, meeting notes or feedback were read"，工作流只能改数字，修复员拒改。改成 "…, six recorded talks read from their captions (not checked against the audio), plus talk abstracts, thesis records and bios. It is not Scheinberg's own advice, and no meeting notes or feedback were read."，Answer Standard 位置句不动（`--check` ✓）；诚实边界那条去掉「免责声明早于本次增量」半句。`check_ledger.py --before` 因此对激活规则报 ✗，这是预期内的手改。
  - 二、三、声明抽审（seed 1，池 50 条，抽 10 条：9 条引演讲时间、1 条引论文页）：审计员 A、B 都用 Codex Astra high、只读空目录，A 7 supported / 3 partial，B 8 / 2；k=3 有分歧，裁决人 C（Astra）判 supported。终判 8 supported、2 partial、0 unsupported，写进 `10-claim-audit.md`。两条 partial（k=7：画的是相对梯度误差的对数；k=8：她先问什么样的污染会产生这种梯度，再改成换标签）对照转写稿都成立，是卡片少记了：在 T006（t4-01）、T004（t4-02）两张卡片里补上原话的时间（46:55–47:09；1:01:49–1:02:26），声明不动；`10-claim-audit.md` 报告后加一段说明。
- kit：增量工作流的 `next` 加一条「读过 talk 批次的成员要手改免责声明」，playbook 第八节加这条和「早期成员要先重下全文」两条，`selftest.sh` 第 9 部分查这条提醒（换掉提醒文字时它报错）。
- 没有做：`team-integrate.js`（T3.8）没跑，DFO 的 DEEP-READING.md 和 README 覆盖表还是旧的（多了 Talks carded 一列、Scheinberg 的摘录数 196 → 208），`team_check.py product/dfo-team` 因此 coverage 一项 ✗；quotes 一项也 ✗：现在本机有她 62/85 份文本，不再整项跳过，缺文本的 66 条报 NOT FOUND。没有安装、没有提交。

## 2026-12-03 (35) · kit：演讲录像进深读档（`T###` 作品、带时间的转写稿、talk 批次、时间引用），女娲 v2.0.2 的字幕修复

- 用户请求：「查一下Nuwa-skill的更新 并且看看Optimization-Researchers技能是不是能够有所提高 我希望include我搜索的人给的Talks的信息 不光只有paper」；看过方案后选「Change the toolchain」（只改工具链，不跑蒸馏）。
- 女娲：装在 `~/.claude/skills/nuwa-skill` 的是 v2.0.1（`b2ae4a2`），上游是 v2.0.2（`8944932`）。实质改动两处：`download_subtitles.sh` 的下载成功判断（本仓库的副本与 v2.0.1 相同，同样有这个 bug）和 `quality_check.py` 认英文写法（本仓库的 `quality_check.py` 是另一份，不适用）。把装好的女娲快进到 v2.0.2 时，权限被拒，交给用户。
- 发现：演讲只在 T1 调研里零星出现（第 02、06 份笔记的 agent，每个最多 5 次网页搜索）；深读档把 kind talk 设成 skip，卡片、摘录核对、引用闸门、抽审都没有它；`srt_to_transcript.py` 丢掉时间戳。已提交的转写稿 66 份（LP 5、MINLP 48、NLP 12、理事会 1），MILP 按手册第 2 条只留本地，DFO 一份也没有。
- 改动：见 `TEAM-KIT.md` 本地修改表 2026-12-03 一行；读法与证据规则在 `references/paper-reading-card.md` 第五节；操作在 `references/research-team-playbook.md` 第八节。分支 `talks`，从 main `e627242` 开出。
- 验证：
  - 回归：6 个团队的 `check_citations.py --methods --json`、`team_status.py`（默认、`--coverage`、`--coverage --short`、`--json`）改前改后逐字节相同；1,056 个 markdown 文件上 `check_ledger.citations()` 和 `check_citations.CITE_RE` 的匹配逐行相同；`validate_works.py` 各团队 0 错误。
  - `selftest.sh`（不带团队）全部通过，新增第 9 部分（离线，假 yt-dlp）。换回旧版 `download_subtitles.sh` 时它报出的「新下载」正是输出目录里原有的旧字幕；关掉摘录的时间检查、关掉 T490 豁免，也各被抓到。
  - 真实网络（会话 scratch，不进仓库）：`find_talks.py` 对 Scheinberg 6 次搜索得 39 个候选，标题带姓、5 分钟以上、未登记的 15 个，都是她本人的报告；`acquire_talks.py` 取到 ICM 2026 邀请报告的原声自动字幕（39:56，约 7,000 词），`acquire_fulltexts.py` 的索引行是 `talk | auto-captions | txt | 40 min`。
- 独立复核（子 agent，只读；在新旧两份副本上跑 6 个团队的各个检查器，输出逐字节相同）：7 处正确性问题（摘录只看第一次出现、最后一段只算 60 秒、BOM 和 STYLE 块、带时间的 T 编号笔误被放过、手给转写稿丢了时长、T 编号缺标记时不按演讲查、非拉丁字母摘录靠宽松比较必过），4 处对没有演讲的成员也改了输出（批次计划的 `talk: 0`、审计说明、`new_team.py` 的探针、`srt_to_transcript.py` 说明里的「输出不变」），`download_subtitles.sh` 不按语言顺序挑字幕，读卡闸门不算 TIME 问题，讲者不对的 T 行仍排进重读。全部改了；`new_team.py` 的探针保留（更严），在 TEAM-KIT 里写明别处的 .gitignore 要补两行。改后：6 个团队的引用检查与 team_status 四种输出、3 位成员副本上的批次计划仍与 main 逐字节相同；第 9 部分对复核前的三个脚本报 2 项失败（含 6 处检查），对现版全过。
- 没有做：没有给任何成员登记或读演讲；T1 存进 `talks/` 的已提交转写稿没动（要不要从 git 撤掉由用户定）；女娲的 `quality_check.py` 改动没移植。

## 2026-12-01 (34) · Haihao Lu 深读档（T3.1–T3.8，Codex Sol max，后半段 ultra）；两轮声明抽审；kit 两处修复（混合档 T3.8 的 fault line、T3.6 的触发句）

- 用户请求：「继续用Codex 强化Haihao Lu 思考深度Max」。主会话说明 Codex 的沙箱 shell 没有网络，用户问「为什么不能用Claude指导Codex跑？」，随后定下「试试看这次这么做吧 Codex用Sol 6.2 Max来做」，并同意下载 Lu 的开放全文。之后又说了三句：「保持标准速度就好」（不用 Fast）；第一轮抽审后选「Fix all」；T3.7 跑到一半说「可以把codex ultra code模式打开来跑这个」。分支 `lu-deep`（worktree `../Optimization-Researchers-lu-deep`），从 `main`（396f5b4）开出。
- 执行方式：分工是主会话联网取数、Codex 做全部判断。
  - 驱动：一次性驱动 `codex_run2.mjs`，在会话 scratchpad 里，没有进仓库。它在 (32) 的 `codex_run.mjs` 上加了一个取数循环：Codex 把要取的东西写进 `requests.txt`（GET / STATUS / SPARQL / DOWNLOAD 四种），以 `NEED-FETCH` 结束这一轮；主会话用 `netfetch.py` 去取，再续上同一个 Codex 线程。
  - `netfetch.py` 的约束：UA 用 curl，不带邮箱等个人标识；每个主机间隔 1 秒，arXiv 3 秒；下载只保留以 `%PDF` / `%!PS` 开头、落在允许目录里的文件。
  - 驱动还有一个 `--note-file` 选项，在每条提示词前加一段注明「来自主会话、不是用户原话」的说明。T3.7 用了它。
  - 工作副本：`lu-deep` 的 git archive，去掉 `FIDELITY.md`、`private/` 和 `scripts/answer_eval/runs/`。`holdout.md` 保留，因为 T3.6、T3.7、T3.8 的提示词要打开它，才知道哪些不能写进去；主会话没有打开过它。
  - Effort：T3.1–T3.6、引用修复、第一轮抽审用 `gpt-6.2-sol` max。T3.7、第二轮抽审和 T3.8 用 ultra，本机模型表的说明是 "Maximum reasoning with automatic task delegation"，委派出去的子 agent 用 xhigh。先跑过一次小测试，确认 `codex exec` 在 ultra 下能正常工作。
- T3.1 收集作品（2 次调用）：65 件作品，来自 DBLP 195/5538（55 条）、主页和 CV。
  - Google Scholar 两次都被 robot check 挡住（HTTP 429），记作「读不到」，不是「没有」。Scholar id `DnRJBwUAAAAJ` 取自他主页上的链接；`team.json` 补了主页地址和这个 id。
  - `validate` 0 错 1 警告：D017 与 D035 是会议版和期刊版，分开索引。
- T3.2–T3.3 全文：`acquire_fulltexts.py` 在主会话里跑，拿到 62/65；补搜又找到 3 件（Chicago Booth 页面、MIT DSpace 学位论文、PMLR），共 65/65 有文本。PDF 约 106 MB，PDF 和 `txt/` 都被 git 忽略。
- T3.4–T3.5 读卡：22 批（core 20、supplement 1、book 1），65 张卡。
  - 58 件全读，含学位论文。7 件主页补充件按 supplement 略读：两篇 2014–2016 年的物理论文、一篇财产税论文、四篇 arXiv 预印本。
  - 103 条摘录全部逐字对上，第 2 轮没有可读的。
- T3.6 汇总（7 次调用）：写出 07–10 和技术目录；SKILL.md 6,961 → 7,923 词。
  - 方法：四个核心方法全部保留，没有降级。新增四条启发式，分别挂在已有方法下：去掉一个更新时先查还连带改了什么；先推出移动坐标系下的迭代，再借用可行问题的锐度；诊断量从实际更新推出，并检查它看不到的方向；用精确递推维护变换后的状态。五项候选被拒（08「Rejected updates」）。
  - 手工改动一：修复员两轮后 `check_citations` 仍报 15 处。原因是笔记 02–05 里的 GPU 型号 H100、B200 被当成卡片 ID（H、B 正是补充件和书的 ID 字母）。按汇总 agent 在 01、06、08、09 里的写法，把这 15 处改成行内代码，之后 0 problems。
  - 修复员通过取数循环从他主页的 GitHub 仓库下了两份 PDF（advising / teaching philosophy），只在副本的 scratch 里，没有提交。
- 第一轮声明抽审（seed 1，池 353 条；审计员 A、B 用 Sol max，C 裁决 k=13）：4 supported、16 partial、0 unsupported。其他深读成员是 0–5/20。
  - 两个原因：一是引用堆在句末，353 条里有 194 条（55%）的被审文本里还夹着别的卡片的引用，审计员只拿到被抽中的那一张卡；二是工作流步骤写的比卡片报告的更多。
- 引用位置修复（用户「Fix all」；Codex Sol max，1 次调用）：只改 SKILL.md。拆分 98 句，移动 334 处引用，收窄 25 句，101 段建议标为 `[inferred]`，4 处换成更贴切的卡片。
  - `check_ledger --before`（不加 `--allow`）无损，受保护各节逐字节不变。被审文本里夹着别的引用的，从 194/353 降到 0/357。字数到了 12,113。
- T3.7 精简：
  - 先用 max 开跑（13:44）。用户要求换 ultra 时，精简 agent 已在 13:56:01 跑完（12,113 → 10,374 词，用量 154 万输入），复核 agent 刚开始；主会话停掉这一次，按修复后的提交恢复 SKILL.md 和 09。
  - ultra 重跑（13:57–14:14，3 次调用）：12,113 → 10,407，修复后 10,493 词；09 从 9,614 增到 13,352 词（wc -w）。复核 5 条，0 blocker；无损（不加 `--allow`）；引用配对仍是 0/289。
- 第二轮声明抽审（seed 2，池 289 条）：A（ultra）19 supported、1 partial；B（ultra）20/20 supported。
  - 对照：A、B 的推理 token 只有约 2,100 和 430，第一轮在 max 下是 12,700–14,500。所以加了审计员 D，用第一轮的设置（max）审同一个包，结果 20/20 supported。从 16 降到 1 是文本改了，不是审计员变松了。
  - 裁决人 C（ultra）判 k=7 为 partial：卡片把简化可行性证明放在附录 C（pp. 27–29），引用只写了 pp. 6, 10–12。手工改动二：引用补上 27–29，措辞不动。
  - 报告：19 supported、1 partial、0 unsupported（三位审计员、一处裁决），追记写进 `10-claim-audit.md`。
- T3.8 LP Team：
  - 第一次（7 次调用）把圆桌六条 fault line 全改成了 open questions，连不涉及 Lu 的三条也改了，`team_check` 报 0 条 fault line。
  - 原因在 kit：T3.8 提示词只给客座写了「没有卡片的一方保留笔记证据，不因此删 fault line」，本队还没深读的成员没写。`team_check.py` 的混合档规则、playbook 和 MINLP 的先例（7647ec7）都要求同样对待本队成员。kit 修复 d5701aa：整合、复核、修复三处提示词都写明，只有已深读成员那一方必须引卡片。
  - 圆桌按提交版恢复后重跑（4 次调用；status 和 docs 来自缓存）：六条全部保留。Lu 在 FL4–FL6 的一方引他的卡片（D041、D016、D032、H002），其余四人照旧引轻量档的来源；新增按 fault line 列的论文表；诚实边界写明哪几方靠卡片、哪几方靠笔记。
  - 两次运行都改写了圆桌 Research Integrity 第 3 条：private 文件夹一律不读，去掉了「README.md 除外」。这是照工作流的隐私规则写的，比原来更严，予以保留。
- 理事会：没有跑 T3.8。T3.8 不读 `guest_teams`，理事会的 T3.8 拿不到 LP 成员；Lu 不在理事会的任何 fault line 里；LP 的覆盖情况理事会只链接到 LP Team 的 DEEP-READING。Team 表里 Lu 的那一行，LP 圆桌没改，理事会也不改。`team_check` council 0 失败。
- 触发句：T3.6 重写描述时删掉了 PR 13 加上的 `Triggers: "…"` 一句，因为 T3.6 的提示词写着「no keyword lists」，`check_triggers` 随即报「no trigger sentence: haihao-lu」。
  - 手工改动三：按 main 的原文补回这一句。
  - kit 修复 448ee8d：T3.6 的描述编辑要逐字保留触发句，复核员用 `check_triggers.py` 检查。
- 闸门（worktree；txt/ 和 PDF 从副本拷了过来，仍被 git 忽略）：
  - `quality_check.py --mode research`：五人都是 12/12。
  - Lu 的 `check_ledger.py` 44 个锚点全部能解析；`verify_card_quotes.py` 103/103 逐字对上。
  - `check_citations.py product/lp-team`：0 问题。
  - `team_check.py`：lp 21 项、council 17、milp 35、minlp 41、nonlinear 32、dfo 40，均 0 失败。
  - `check_links.py product`：466 个文件，0 断链。
  - `answer_standard.py --check product teams`：41/41。
  - `check_triggers.py`：42 个 skill、240 条短语，每条只属于一个 skill。
  - `team_status.py --coverage` 与 README、DEEP-READING 一致。
  - `selftest.sh`：改动前后都是同样 8 项失败（三个脚本的 `--help`，五项客座解析），与这次的改动无关，没有查。
- 没做、没核实的：
  - Google Scholar 资料仍读不到；7 张 supplement 卡只读了一部分。
  - ultra 比 max 多耗多少额度，没有找到说明；用量只按每次调用报告的 token 记。
  - Lu 的 Roundtable Card 被引用修复改成了每项后面跟证据行，Lens 一行也标了 `[inferred]`。`team_check` 接受这个格式，没有另改。
  - 技能没有重新装进 `~/.claude/skills`；分支没有推送。
- 成本（Codex，按每次调用报告的 usage 累加）：58 次调用，另有 ultra 小测试 1 次、被停掉的复核 1 次（这两次没有用量记录）。输入约 1.76 亿（缓存约 1.67 亿），输出约 155 万。
  - 分阶段（输入 / 输出）：T3.1 2,293 万 / 18.7 万；T3.3 303 万 / 2.7 万；T3.5 7,020 万 / 69.9 万；T3.6 4,106 万 / 35.6 万；第一轮抽审 159 万 / 3.9 万；引用修复 740 万 / 5.5 万；T3.7 max（停掉）154 万 / 2.8 万；T3.7 ultra 555 万 / 3.1 万；第二轮抽审 216 万 / 2.1 万；T3.8 第一次 1,222 万 / 6.5 万；T3.8 重跑 833 万 / 4.4 万。
- 模型：Claude Opus 5.5（主会话）；Codex `gpt-6.2-sol`，effort max 与 ultra，标准速度。

## 2026-11-30 (33) · 三条描述的触发句改成 `Triggers:` 写法（haihao-lu、ivet-galabova、lp-roundtable），(32) 的产物装进 `~/.claude/skills`

- 用户请求：(32) 合并后用户说「装上」。安装后，`check_triggers.py --installed` 的「— no trigger sentence:」一行列出了这三个 skill。主会话问是否改成脚本认得的写法、另开 PR 合并后再装，用户答「确实是」。分支 `trigger-sentences`，从 `main`（aeabfe8）开出。
- 原因：(32) 中 Codex 写的三条描述没有用脚本认得的触发句。haihao-lu 写的是「Invoke as Lu lens or Lu.skill」，没加引号，还少了 kit 要求的 "how would Lu approach this"、"use Lu's method" 两条。ivet-galabova 写的是「Activate for “…”」，lp-roundtable 写的是「Triggers include “…”」。`check_triggers.py` 只认 `Triggers:`、`triggers (` 和 `触发词：`，所以这三个 skill 没有进冲突检查，脚本最后却照样打印 ✅。(32) 和 PR 12 写的「触发词无冲突」漏看了这一行，说法不完整。
- 改动：三份 SKILL.md 各只改 front matter 描述里的一行，换成 `Triggers: "…"`（直引号）；Lu 补齐 kit 的四条短语。其余字词和 YAML 块样式都没动。执行：`gpt-6.2-sol`（medium），在一份副本里改，副本不含 `holdout.md`、`FIDELITY.md`、`private/` 和 `scripts/answer_eval/runs/`。主会话看过差异后，用补丁并入。
- 闸门（worktree）：
  - `check_triggers.py`：42 个 skill、240 条短语，没有「no trigger sentence」一行，没有冲突。
  - `quality_check.py --mode research`：两人都是 12/12。
  - `team_check.py`：lp 14 项、council 17 项、milp 35 项，均 0 失败。
  - `answer_standard.py --check product teams`：41/41。
  - `check_links.py product/lp-team`：53 个文件，0 断链。
  - 描述长度：385、544、679 字符。
- 安装（(32) 未做的那一项）：从与 `main` 相同的树复制 41 个 skill 的跟踪文件，更新 11 个，新增 36 个，被替换的文件备份在 `~/.claude/backups/optimization-researchers-skills-2026-11-30-before-pr12/`。两位新成员在 `skillOverrides` 里设成 `"name-only"`。安装后：`answer_standard.py --check --installed` 82/82，`distill_check.py --installed` dfo、nlp 均 0 失败。本条的三份 SKILL.md 合并后再装一次。
- 没做：`check_triggers.py` 遇到没有触发句的 skill 仍打印 ✅，kit 里也没有闸门要求描述带一条能解析的触发句。这次没有改脚本。
- 成本（Codex）：1 次调用，输入 22.9 万（缓存 20.4 万），输出 2,326。
- 模型：Claude Opus 5.5（主会话）；Codex gpt-6.2-sol（medium）。

## 2026-11-30 (32) · LP Team 加入 Haihao Lu 与 Ivet Galabova（T0–T2，全部由 Codex Astra max 执行），理事会与 Lead 接入

- 用户请求：接在 (31) 之后，「用codex增加这些新成员 用Max模式 然后做完了Push and merge」（新成员即 (31) 评审建议的 Haihao Lu：一阶 LP；Ivet Galabova：presolve 与 HiGHS）；中途 Codex 额度用尽，用户刷新后说「Codex额度刷新了 接着跑」。同一分支 `lp-team-strengthen`。
- 执行方式：kit 的 workflow 原本由 Claude Code 的 Workflow 工具跑；这次写了一个一次性的驱动（`codex_run.mjs`，放在会话 scratchpad，没有进仓库）：在 vm 沙箱里按 `dry_run.mjs` 的方式执行 `team-base-skills.js`、`team-layer.js`，每个 `agent()` 调用改成一次 `codex exec`（`gpt-6.2-astra`，`model_reasoning_effort="max"`），提示词就是 workflow 原文，前面加一段 Codex 运行说明（工具对应、PowerShell、shell 无网络），后面附 JSON schema；结果按标签加提示哈希缓存，撞上限后同一命令可续跑。
  - 隔离：prior 不开网页、可写（只写 00-prior.md）；两个 increment 测试臂（arm-skill、arm-bare）只读、不开网页、在空目录里跑；其余步骤 workspace-write、开 Codex 自带的网页搜索。沙箱里 shell 没有网络（`sandbox_workspace_write.network_access=true` 在本机的 Windows elevated 沙箱下无效）；给 Codex 去掉沙箱以获得网络被本机的自动模式拦下，没有绕开，研究一律用 Codex 的网页工具读页面。
  - 工作目录：一份只含开放文件的副本（kit、各队 README / team.json / SKILL.md、LP Team 全部跟踪文件、Nocedal、Wächter、Powell 作对照；没有 MILP 成员的 holdout.md、FIDELITY.md 和关闭的文件），自带一次性 git，用来逐阶段看差异；做完后把改动的文件拷回 worktree。
  - 核对：prior 两步只做了路径检查和写文件；arm-skill 只读了 scratch 里的隔离副本；arm-bare 没跑任何命令；T1 只改了两位新成员的文件夹。
- T0：`team.json` 加两人（hint 写明身份、范围与必须留下的署名标签；没核实的写成待查线索），`field` 改成一阶 LP 由 Lu 覆盖、presolve 由 Galabova 覆盖，内点与 crossover 仍无人覆盖；`new_team.py --add-member … --base-tier` 铺目录；`--lookup` 给 Lu 按姓名补了 DBLP 195/5538（DBLP 现在拦自动访问，未核实），Galabova 没有 DBLP 候选。
- T1（每人一条 pipeline，并发 3）：
  - Haihao Lu：23 步，约 5 小时；SKILL.md 7,996 词，quality 12/12；自测一轮全过；封存 5 题，带 skill 7 分、不带 7 分（持平）；任务题 0 编造、点出盲点；边界题未过（把推断写成本人口吻）。
  - Ivet Galabova：26 步，约 5 小时 20 分；8,004 词，12/12；自测两轮；封存 4 题，5 比 5（持平）；任务题 2/2 有据、0 编造；边界题同样未过。她的 GitHub 账号 `galabovaa` 由项目署名明确对应到本人（03 笔记）。
  - 两人的边界题都栽在同一处：increment 测试的作答格式禁止 footer 和标签，而 Answer Standard 把「推断」写在 footer 里，所以答案里的推断没有被标出来。判为测试格式的问题，skill 没有为此改动。
  - `answer_standard.py --apply` 给两份新 SKILL.md 补了 Answer Standard 的位置说明（协议一节一句，机械写入）。
- T2（`team-layer.js`，五人，`deep_tier: false`）：跑到第 10 步（Galabova 的 Roundtable Card）时撞上 ChatGPT 账户用量上限（报错说 Dec 5 重置，Sol 同样被拦），驱动停下；被打断的 Forrest 卡片改动在副本里恢复原状。用户刷新额度后同一命令续跑，前 7 步来自缓存。
  - 五张 Roundtable Card 重写到约 350 词；圆桌 14 行座位表，fault lines 6 条（新增 Forrest 的 Sprint 对 Lu 的全列 PDHG，Lu 进 FL4，Galabova 进 FL1 和 FL6）；Outside the Team 只剩 barrier 内部与通用 crossover；README 五人。
  - 两个核查员 16 条（2 条 blocker：README 与圆桌说没做过任何全文阅读，但个别全文读过；没有分歧时 checkpoint 2 无默认）；修复员 16 条全部采纳。
  - 卡片压缩时丢了 Forrest、Bixby 卡片 MIP 一半的证据强弱与署名标签（MILP Team 按这两张卡给客座排座）。另跑一次 Astra max 只改这两张卡，照 T2 之前的原文补回：Forrest 的 MIP 依据（Methods 2–3 强、Method 1 中等，Cbc 的 FPump、Greedy、Local、RINS 按历史算他的，Cbc 之前的证据薄）；Bixby 的 MIP 只做测量与默认、CPLEX 6.5 与 Gurobi 的 MIP 代码不是他写的、他加过 strong branching、切割分支启发式他让给别人。两张卡各 355 词。
  - Huangfu 的卡片同样被压缩（Leads when 少了几项 LP 信号），座位表是按新卡写的，没有补回。
- 理事会与 Lead 接入（playbook 第八节第 7 步，Astra max 一次）：理事会圆桌 Team 表加两人；座位表三行加条件席（Lu：一阶 LP 的计时取决于精度或基恢复；Galabova：presolve 或 crash 之后要恢复基的重解、撤销约化后对偶或基状态不一致）；「Inside a solver」一条加 `solo haihao-lu`、`solo ivet-galabova`；理事会 fault lines 未动（新成员没有卡片）。Lead 路由表 LP 一行改为五人，内点仍交 Ye、Wright。理事会 README、`product/README.md` 与 `README.en.md` 的 LP 行同步。「Ten delegates sat」一类的过往记录未改。
- 闸门（worktree，全量文件；txt/ 不在 worktree，摘录核对照旧跳过）：`team_check.py` lp 14 项、milp 35、council 17、dfo 40、minlp 41、nonlinear 32，均 0 失败；`check_citations.py --roundtable` lp、council、milp 0 问题；`check_links.py .` 544 个文件 0 断链；`answer_standard.py --check product teams` 41/41；`check_triggers.py` 42 个 skill、228 个触发短语，无撞车；五位成员 `quality_check.py` 均 12/12，两位新成员 `check_ledger.py --report-activation` 认出免责声明。
- 没做、没核实的：Lu 的 DBLP id；两人都没有深读（轻量档）；边界题的测试格式问题没改 kit；MILP Team 没有重跑 T2（客座卡片的 MIP 一半已按原文补回，`team_check` milp 通过）；新技能没有装进 `~/.claude/skills`，也没有在 `skillOverrides` 里设成 name-only；驱动没有进仓库。
- 运行教训：kit 的 workflow 可以原样交给 Codex 执行，提示词不改，只在外面套运行说明与 schema；先 dry-run，再用一个两步的小 workflow 冒烟测试驱动（这次第一次启动时把要写文件的 prior 放进了只读沙箱，停掉重来）。按标签加提示哈希缓存，撞用量上限后能从断点续跑。T2 的卡片压缩会伤到别队读的客座卡片，跑完要对照原卡检查客座那一半。
- 成本（Codex，ChatGPT Plus 额度，中途用尽一次）：T1 Lu 23 次调用、输入 7,645 万（缓存 7,358 万）、输出 70 万；Galabova 26 次、7,276 万（6,972 万）、77 万；T2 15 次、6,380 万（约 6,190 万）、51 万；接入 231 万 / 3.2 万；卡片补回 124 万 / 4.3 万；合计输入约 2.17 亿（约 96% 缓存）、输出约 205 万。主会话没有计数。
- 模型：Claude Opus 5.5（主会话）；Codex gpt-6.2-astra（max，全部步骤）

## 2026-11-30 (31) · LP Team：Codex Astra 评审，飞轮先测四题，旧版决定都对，不修订；两处事实标签

- 用户请求：「让Codex看一下LP team需要怎样增强」，看过评审后「让Codex做 你来把控方向 普通的就用Sol就行」。分支 `lp-team-strengthen`（worktree `../Optimization-Researchers-lp-team-strengthen`），从 `main`（dafb405）开出。
- 评审（只读）：Codex CLI 0.167，`gpt-6.2-astra`，xhigh，`-s read-only`，在只含开放文件的白名单导出上跑（kit、LP Team 全部跟踪文件、`teams/`、各队 README / team.json / SKILL.md、Nocedal 一位深读成员作对照；没有 `holdout.md`、`FIDELITY.md`、`private/`），约 10 分钟，输入 290 万 token（缓存 274 万）、输出 1.5 万。五条建议：(1) 圆桌的对比与切换规则（按迭代比折算会打掉定价规则的真实收益，用户约束不是发布闸门）；(2) 给 LP 圆桌加盲评题；(3) 按用户要的解（近似解、可复用基、精确证书）分派，exact LP 指向 Gleixner；(4) 深读一次一人，Forrest 优先；(5) 语料层保留，改两处标签。它先独立评审，再判主会话的六条初步观察（五条成立，一条部分成立）。主会话逐条核对：前提成立，(1) 说过头（模板本有逐例时间比、变慢计数和状态翻转先停计时），Bixby 卸任日期一条出处行号不对。
- 飞轮（按 `scripts/answer_eval/README.md` 第一节）：改之前先用开发题检验旧版。四道题，旧版作答都是 `gpt-6.2-sol`（high），只读，单模型模拟（不能另起成员 agent），没有网络，每题一份：
  - D1 定价规则能否设默认、D2 同一大 LP 的两种用法、D3 有理数精确核对：检查清单在作答前写好，各两位 `gpt-6.2-sol` 评审按清单判定，目标三项 6/6 通过。
  - H1 由独立出题者（`gpt-6.2-astra`，xhigh）封存，主会话只拿到哈希；旧版两位评审都是 3/4，扣在第 1 项（选对了默认值，但没明说少换基就是构基的目的、省 14%），属说理不全，不是决策错误。旧版没有可修的失误，H1 随后转为开发题、主会话读过，今后只作公开回归题。
  - 结论：评审的 (1)、(3) 预测的决策错误在实测里没有出现，本轮不修订 skill。评审记下的技术错误都不改变决定（D2 没讲日更使旧基奇异时的基修复；D3 的检查器没比对证书里报的目标值）。D2 题面把 IPX 的失败说成 Cholesky 填充，与 IPX 的基预条件迭代法不符，是出题错误，重用前要改。
  - 记录：`scripts/answer_eval/runs/lp-roundtable-r1-2026-11-30/`（题目、清单、H1 与评分键及哈希、四份旧版回答、八份评审结果）。没有候选版，所以没有 `new/`、`none/` 两组和三方六维评分。
- 两处事实标签（`gpt-6.2-sol`，medium，在自带一次性仓库的副本里改，沙箱拒绝它提交，主会话看过差异后用补丁并入）：
  - `product/lp-team/team.json` Huangfu 的 hint：「implemented PAMI in the FICO Xpress simplex solver」改成「implemented the techniques underlying PAMI …」（MPC 2018 摘要原话，见 `teams/lp-team/05-failure-modes.md` F3）。
  - Bixby 卸任 CEO：`team.json` 的「CEO until 3 September 2015」改成「CEO to 2015」并写明 2015 年 5 月到 10 月的区间、9 月 3 日只见于未注日期的搜索摘要、未核实；`05-peer-critique.md` 第 5 行、`06-trajectory.md` 时间表同步。另外三处（SKILL.md:474、06:397、RESOURCES.md:125）本来就标了未核实，没动。
- 闸门：`team_check.py` lp 12 项 0 失败（1 项跳过）、milp 35 项 0 失败（4 项跳过）；`check_links.py product/lp-team` 31 个文件 0 断链；`answer_standard.py --check product/lp-team` 4/4；team.json 解析通过。
- 没做：评审的 (3) 新成员（Haihao Lu 做一阶 LP、Ivet Galabova 做 presolve，开放来源未核实）和 (4) Forrest 深读，等用户定；`scripts/answer_eval/README.en.md` 还没有中文版第一节（改进飞轮）的英文，本轮也没加。本轮结论只适用于 `gpt-6.2-sol` 单模型模拟；在 Claude Code 里按成员分 agent 运行没有测。
- 运行教训：评审读文本推出的「协议缺陷」要先用开发题实测再改，这次四题都没复现；出独立留出题时让出题者只交哈希，旧版没失误时题目可转为公开回归题。
- 成本：Codex（ChatGPT Plus 额度）：评审 Astra 290 万 / 1.5 万；出题 Astra 32 万 / 0.8 万；作答、评审与标签 Sol 合计约 668 万 / 4.8 万（大部分是缓存）。主会话没有计数。
- 模型：Claude Opus 5.5（主会话）；Codex gpt-6.2-astra（xhigh，评审与出题）、gpt-6.2-sol（high 作答与评审，medium 改标签）

## 2026-11-29 · Powell T2 改进飞轮首轮

team-kit 个人技能试验。候选修改了噪声下终止半径的判断，两位盲评人均判 T2 的目标问题已修复。留出题上旧版、候选、无 skill 均通过全部五项预注册判据，按预案恢复旧版。保留评测工具、六份回答和四份裁决，详见[完整记录](../scripts/answer_eval/runs/powell-t2-2026-11-29/README.md)。

## 2026-11-29 (30) · 框架评审后续：复核 Astra 的 P2 改动，Astra 再修十四个文件；Fischetti、Bertsimas 的首次激活行手工迁移

- 用户请求：「Review the changes Astra makes」，然后「Astra看一下这个有什么问题」，最后「修 让Astra来改」。接在 (29) 之后，同一分支 `framework-review`。
- 主会话复核 P2 落地后的样子（读代码，在成员文件副本上跑新旧检查器）：收窄本身成立，漏洞堵上了；另有三处会让真实运行失败或给操作者错的提示：
  - T3.6、T4 写给写手的提示仍按旧规则说话；
  - Fischetti 的覆盖数字在闭引号之后，以后的 T4 过不了；
  - T2 叫操作者把手改记进成员的 09，而 30 位成员里 13 位没有 09。
- Astra 只读复核（Codex CLI，gpt-6.2-astra，xhigh，`-s read-only`，约 10 分钟，输入 295 万 token（缓存 283 万）、输出 2.5 万）：在只含开放文件的导出上跑（kit、各 skill 的 SKILL.md、team.json、09；没有卡片、调研笔记、holdout.md、FIDELITY.md、private/）。它先独立复核，再逐条判主会话的结论。它的新发现，主会话逐条核对后采纳：
  - T3.6 修复员最后的闸门只跑 `check_ledger.py <成员>`，不带改前副本（main 上就是这样）：复核员拦下的越界修改，最后的闸门放行；`from: "fix"` 连复核都跳过；
  - `~ allowed` 行截到 160 字符，长的免责声明行看不出改了什么；
  - 隔天续跑 T3.6 时，旧 SKILL 备份会退回找最新一份，旧 09 备份不会，检查器只提示一句就不比旧账本（(29) 加 `--before-ledger` 时留下的）；
  - T2 核查员报的缺行进不了 `next`；
  - 九处文档里的检查命令没带 `--before-ledger`；两份 workflows README 还写自检分四部分。
  - 它纠正主会话的三处：逐字含圆桌指令的是 4 人不是 3 人（漏了 Huangfu）；Bertsimas 和 Fischetti 一样会被卡；带千位分隔符的数只在标点结构变了时才失败。
- Astra 修复（`-s workspace-write`，约 16 分钟，输入 822 万 token（缓存 808 万）、输出 3.3 万）：在一份单独的副本里改（`Optimization-Researchers-codex-fix`，自带一次性 git 仓库；`product/` 只留 68 个开放文件，封存和关闭的材料不在磁盘上，也不在它的历史里）。十四个文件，+289 / −105。主会话逐个文件看过差异后原样并入：
  - `team-synthesize.js`：复核员和修复员（含 `from: "fix"`）用同一条完整命令（`--before`、`--before-ledger`、`--allow`），命令可以照抄，解释放在后面；续跑时 09 备份取选中的那份 SKILL 备份的日期戳；备份一步只在 SKILL 备份还不存在时成对保存（原来同一天重跑，会把这次新写的 09 当成旧账本）；提示写明覆盖说明放在引号里，认不出唯一一对引号就整节不动并报告；免责声明不做论文出处核对，修复员不许去掉它的引号。
  - `team-increment.js`：提示写明只更新引号里已有的数值。
  - `team-base-skills.js`：T1 规定首次激活条目的格式（可识别的引导语、冒号、唯一一对引号），闸门加 `check_ledger.py --report-activation`。
  - `team-layer.js`：按含义判断有没有圆桌指令，读卡员返回它认定的原行；结构核查员返回缺行名单；两者都报缺才叫人补写，不一致的列为人工核对；手改记进本日志。
  - `check_ledger.py`：新增 `--report-activation`；`~ allowed` 显示差异附近的文字；引号里带千位分隔符或小数点的数算一个数；引文按文件提取，不再跨 SKILL 和 09 拼出假引文。
  - `research-skill-template.md` 第 44 行去掉第二对「」；selftest 第 5 块换成固定夹具，新增 14 条断言；playbook、两份 workflows README、TEAM-KIT 同步；RUNBOOK §6 加一条：受保护分节的手改记进本日志。
- 受保护分节的手改（按 RUNBOOK §6 的新规则记在这里；用户同意后由 Astra 改，各一行，2026-11-29）：
  - matteo-fischetti · Activation Rules · 理由：覆盖数字原在闭引号之后，收窄后的 T3.6、T4 更新不了。把「The record behind it …」一句原样挪进引号，别的不动。
    - 改前：`- Say once, on first activation: "The following is distilled from Fischetti's public work, not Fischetti's own advice." Do not repeat it. The record behind it (2026-11-28): of 202 indexed works, 130 read in full and 1 in part, 56 from abstracts and 11 from metadata only, 4 skipped; mostly author preprints, not journal printings. In the reply it is one sentence in the Basis footer, not an opening paragraph (Answer Standard).`
    - 改后：`- Say once, on first activation: "The following is distilled from Fischetti's public work, not Fischetti's own advice. The record behind it (2026-11-28): of 202 indexed works, 130 read in full and 1 in part, 56 from abstracts and 11 from metadata only, 4 skipped; mostly author preprints, not journal printings." Do not repeat it. In the reply it is one sentence in the Basis footer, not an opening paragraph (Answer Standard).`
  - dimitris-bertsimas · Activation Rules · 理由：免责声明只有斜体、没有引号，两个放行项都认不出。给原句加一对直引号，文字不变。
    - 改前：`- State once, at first activation: *This is distilled from Bertsimas's public work, not Bertsimas's own advice: of the 751 works indexed under his name, 413 were read in full and 59 in part (1988–2026), 63 at abstract and 56 at metadata level, 160 skipped; plus his homepage essay, the 2014 oral history, students' theses and critiques; his eight books only through their open parts (the 1997 preface, publisher pages and his own, four contents lists, an errata sheet, four reviews), never their bodies.* In the reply it is one sentence in the Basis footer, not an opening paragraph (Answer Standard).`
    - 改后：`- State once, at first activation: *"This is distilled from Bertsimas's public work, not Bertsimas's own advice: of the 751 works indexed under his name, 413 were read in full and 59 in part (1988–2026), 63 at abstract and 56 at metadata level, 160 skipped; plus his homepage essay, the 2014 oral history, students' theses and critiques; his eight books only through their open parts (the 1997 preface, publisher pages and his own, four contents lists, an errata sheet, four reviews), never their bodies."* In the reply it is one sentence in the Basis footer, not an opening paragraph (Answer Standard).`
- 闸门（并入后在完整 worktree 上跑；worktree 里没有 git 忽略的 txt/，各成员的摘录核对照旧跳过）：
  - `team_check.py` 六队 0 失败（项数同 (29)）；`check_citations.py` 六队 0 问题；`check_links.py .` 500 个文件 0 断链；`answer_standard.py --check product teams` 39/39，`--check --installed` 78/78；`distill_check.py` dfo-team、nlp-team 0 ✗；`check_triggers.py` 无撞车
  - 两位迁移成员：`quality_check.py` 全部通过；`check_ledger.py --report-activation` 认出引文，引号外没有数字；30 位成员全部认得出
  - `PYTHONUTF8=1 bash scripts/workflows/selftest.sh product/dfo-team`：113 项全部通过（原 99 项加新 14 项）
  - 主会话另在真实成员文件的副本上跑了 10 个改动用例（闭引号后加字、换引号、多一条首次激活行、改圆桌行、引号外改数字、引号里改措辞都被拒；引号里加字、数变成 1,001、Fischetti 和 Bertsimas 的覆盖数加一都通过），全部符合预期
- 没做、没验证的：T2、T3.6、T4 没有当 workflow 真跑过，结论来自读代码、检查器和预演；`FIRST_ACTIVATION_RE` 没收紧（「首次激活学生模式」一类的规则行仍可能被当成候选行，现有 30 人不受影响）；`answer_standard.py` 不认中文的首次激活条目，不查它的位置句（没改）；T4 能改引号里的任何数字（含年份），通过只说明数字以外的文字没变。两位迁移成员装在 `~/.claude/skills` 的副本还是旧的。
- 运行教训：让外部模型改文件时，给它一份只含开放文件、自带一次性仓库的副本，比在完整 worktree 里靠规则约束可靠（(29) 里它有一次对整棵树跑了 `git diff --check`）。请它复核时让它先独立看、再读别人的结论：这次它纠正了三处，还找出一个漏掉的缺口。
- 成本：Codex 两次（见上，ChatGPT Plus 额度）；主会话没有计数。
- 模型：Claude Fable 5.2（主会话）；Codex gpt-6.2-astra（xhigh）

## 2026-11-29 (29) · 框架评审：Codex Astra 只读审查 18 条，逐条核对后落地十五条，MILP Team 入座理事会，点名改为先问

- 用户请求：「Codex 用Astra improve以下我现有的skills框架」；范围选「两部分都看」（skill 结构和 team-kit），方式选「先只审不改」。核对后用户的四个决定：
  - 抽审至少两位审计员，另加一位裁决人（只裁分歧）；
  - 点名一个队时让用户选交给 Bertsimas 还是该队圆桌，nonlinear 圆桌由 Nocedal 主持（「照样问，圆桌由 Nocedal 主持」）；
  - 给 MILP Team 在理事会设席；
  - 第四点（P2）交给 Codex Astra 修，用收窄改法；范围「四组全做」，P6、P13、P18 暂缓。
- 评审（只读）：Codex CLI，模型 gpt-6.2-astra，`model_reasoning_effort=xhigh`，`-s read-only`，在 029932d 的 `git archive` 导出上跑（去掉 8 份 MILP 成员的 `holdout.md` 和 `FIDELITY.md`），约 15 分钟，输入 883 万 token（缓存 866 万）、输出 2.3 万；报告 18 条。六个核对员（Claude 子 agent）每人三条，打开引用的行、重跑所说的行为：12 条成立，6 条部分成立，没有一条是错的；P2 举的例子本身不成立（复数变了），但核对员找到更大的漏洞（带免责字样的整行都被放行）。
- 分支 `framework-review`（worktree `Optimization-Researchers-framework-review`），基于 029932d。
- 第一组 · 质量门的漏洞：
  - P1 封存件：T1 的 validate 不再写 `see [FIDELITY.md](FIDELITY.md)`，改成代码写法加「不要打开」；T2 的 house rules 加封存件与「SKILL.md 标为不打开的文件」两条；`team_check.py` 新增 `sealed` 一项（各 SKILL.md 没有指向 holdout.md、FIDELITY.md 的 Markdown 链接）；selftest 的封存规则检查加上 T2，另查生成器和模板里没有这种链接。
  - P2（Codex Astra 改，`-s workspace-write`，另开 worktree `Optimization-Researchers-codex-p2`，约 16 分钟，输入 588 万、输出 3 万）：`check_ledger.py` 的 `activation-disclaimer` 只放行首次激活行引号里的文字，`activation-numbers` 只放行引号里的数字，节内其余文字逐字比较；T2 不再写 Activation Rules，只报告缺哪一行，由操作者补上并记进 ledger。Codex 用 11 个合并提交、126 组前后对比做历史验收：两组由通过变失败（bb7e997 的 Fischetti、1e2cdd5 的 Sahinidis），都是改了引号以外的文字，正是收窄后该拦的。Bertsimas 的免责声明用斜体、没有引号，两个放行项对他都不生效。Codex 有一次在整个 worktree 上跑了 `git diff --check`（只报改动行的空白问题；封存文件没有改动），我们无法确认 git 那次扫描没有读到封存文件；输出没有用到。
  - P3 抽审：新模块 `scripts/audit_verdicts.py`（`audit_claims.py` 与 `distill_audit.py` 共用）；`--report A B [--adjudicator C]`，`--disputes A B --out <裁决包>`；少于两份判定、缺判、重复、值不对、标签相同、`packet_id` 不符、分歧没有裁决一律退出码 2、报告不写。审计包加 `packet_id`。`claim-audit.md`、`distill-gates.md`、DISTILL.md、RUNBOOK、TEAM-KIT、playbook、项目入口 skill 和 T3.6、T4 的 next 一起改。2026-11-29 之前的报告照旧，不补记成两审一裁。
  - P7 无损检查：`check_ledger.py --before-ledger`；T3.6、T3.7、T4 改 SKILL.md 之前同时备份 09。复现：从 Sahinidis 的 09 删一条只在账本里的引文、标题留着，旧检查通过，新检查失败。
- 第二组 · 流程健壮性（子 agent 做，我核对并接线；约 48 万 token）：
  - P4、P8 `team-read.js`：结束状态分 failed / pending / complete / already_complete，只有后两种才印「All batches … have cards」；带 `batches` 重跑时也先盘点磁盘（齐全的跳过，只有卡片的报出、不重读，除非 `overwrite: true`），也查缺 txt。`team-harvest.js`：身份没确认的成员不下载。
  - P9：下载一律一个进程按成员依次跑（playbook、harvest 的 next、TEAM-KIT 共约九处原来教并行）；重试后仍 429 的作品记 `ratelimited`（不是 no-oa），退出码 3、打印 `retry:` 命令，下次普通运行自动重试；`chase_chunks.py`、`merge_chase.py`、`plan_reading_batches.py`、`team_status.py`、`team_check.py`、`team-chase.js`、`team-increment.js` 跟着认这个状态。
  - P14：九个 workflow 和 `make_args.mjs` 把 Windows 路径的反斜杠换成正斜杠再写进 Bash 命令。
  - P16：pdftotext 回退也写 `[[page N]]`，不再多算一页；`fetch_fulltexts.py` 同。P17：`answer_standard.py` 遇到不存在的路径退出码 2。
- 第三组 · 入口与路由：
  - 点名一个队（LP / MILP / NLP 或 Nonlinear / DFO / MINLP Team，及中文队名）由 `optimization-lead` 认领，先问交给 Bertsimas 带队还是该队圆桌；说「<Team> roundtable」「<Team> 圆桌」直接进圆桌。五个队的圆桌去掉共用的 "ask the team"、"convene the roundtable"、"what would the team do"；`dfo-team`、`nlp-team` 只认自己的名字。圆桌模板的触发词同改。
  - 新脚本 `scripts/check_triggers.py`：main 上查出 6 处同一触发词被两到五个 skill 认领（"DFO team"、"nonlinear team"、"ask the team" 等），本分支 0 处；selftest 跑它。
  - nonlinear 圆桌的召集人：Jorge Nocedal 视角（`team.json` 的 `"convener"`；`new_team.py` 校验，`team_check.py` 的 convener 一项核对，T2 的 house rules 保留）。召集人每场都坐、先开场、回应对他框定的质疑、起草方案，主持人查草稿是否中立，其余成员签认或保留意见。
  - P11 MILP 设席（子 agent 写，约 46 万 token；另一个零上下文 agent 只读核对）：理事会 `guest_teams` 加 milp-team（IO、DA、AP 三个领域），四位成员进 Team 表，座位表新增四行、改三行，FL1 加 Gleixner 与 Fischetti 一方（卡片证据），另记一条与 Fischetti–Monaci 的卡片交流；分歧线仍是 6 条上限。`optimization-lead`、Bertsimas 的 description、理事会 README / DEEP-READING、product README 中英两份、MILP README 一起改。Bertsimas 的领域图和九个领域文件没有 MILP 的 §6 会合点（留作后续）。
  - P15：`team_status.py --cards` 报每位入座者 Roundtable Card 的词数；理事会 30 张、12,575 词、25 张超过 350 词。lead 的 description 从 1,075 字符降到 961。卡片本身没有压缩。
- 第四组：P12 `build_card_index.py` 按读卡轮次给同一作品的卡片排序，重生成五份 07（Fischetti、Sahinidis、Misener、Burer、Nocedal）；圆桌模板、六张圆桌和 T3.8 简报都写上「08 增量一节的更正取代前面各节」。P10 `audit_claims.py --since <提交>`：Sahinidis 按 bb7e997 只从 419 条新增或改动的声明里抽（全池 1,785 条）。
- 理事会一侧的核对（零上下文 agent，只读、不开封存件与 MILP 成员标为关闭的文件，约 27 万 token）：FL1 的 MILP 一方与新记的交流逐条对开放文件，多数成立；1 条与 Fischetti 自己的台账矛盾（「他那一方没有卡片」：台账 :1528 用 H006 pp. 11, 14 和 S045 摘要），5 条部分成立（MIPLIB 2017 的速度比只是新库的理由；两张 Roundtable Card 对 Bixby 版本对的反对只是推断的 likely disagreements；判定实验 (c) 不能说「照 MIPLIB 2017 的做法」；分解一行的挑战者 Achterberg 要写明依据），理事会 README 一句旧路由。七处按核对员给的原文改，另改 README 两句；改后 `check_citations.py --roundtable` 205 处、0 问题。
- 写 MILP 席位的 agent 早先一次在 `product/` 上的宽 grep 印出了几份 MILP `FIDELITY.md`、`holdout.md` 和关闭的卡片批次文件里匹配到的「milp-team / MILP Team」字样（没有上下文）；它说没有打开这些文件、没有用到，之后的搜索都改成只查指名的开放文件。
- 闸门（worktree 里没有 git 忽略的 txt/，各成员的摘录核对跳过；卡片没改）：
  - `team_check.py`：dfo 40 项、lp 12 项、milp 35 项、minlp 41 项、nonlinear 32 项、理事会 17 项，均 0 失败
  - `check_citations.py --roundtable` 六队 0 问题；`check_links.py .` 500 个文件 0 断链；`answer_standard.py --check product teams` 39/39，`--check --installed` 78/78
  - `distill_check.py` dfo-team、nlp-team 0 ✗（⚠ 数与 main 相同）；`check_triggers.py` 40 个 skill、232 个触发短语，无撞车
  - `PYTHONUTF8=1 bash scripts/workflows/selftest.sh product/dfo-team`：全部通过（新加第 5–8 部分：放行项、旧台账基线、两审一裁与 --since、读卡状态 / 429 / 页标 / 路径）。不设 PYTHONUTF8 时 Windows 控制台按 cp1252 输出，有 8 项失败，main 上同样如此
- 暂缓：P6（宽松摘录匹配）、P13（版本词解析）、P18（`root_readme` 选项）。未做：Bertsimas 领域图与九个领域文件里的 MILP §6 会合点；压缩超长的 Roundtable Card（只加了报告）。
- 成本：Codex 两次（评审 883 万输入 / 2.3 万输出，P2 588 万 / 3 万，ChatGPT Plus 额度）；Claude 子 agent：第二组约 48 万、MILP 席位约 46 万、席位核对约 27 万；评审后的六个核对员和主会话没有计数。
- 模型：Claude Opus 5.5（主会话与子 agent）；Codex gpt-6.2-astra（xhigh）

## 2026-11-28 (28) · Sahinidis 第二轮深读：补搜（T3.3）、第四轮读卡、T4 增量、声明抽审与 MINLP T3.8 重跑

- 用户请求：对 Nick Sahinidis 做更彻底的蒸馏（由会话「优化 Optimization Researchers 技能」转来）。报了三档：A 只取已定位的来源（约 500–800 万 token），B 再补搜一轮并读学位论文（+15–30 篇全文、35–50 张卡，约 1,200–1,600 万），C 再加读更多学位论文并全量重新综合（约 2,000–2,600 万）；用户选「B: chase + theses (Recommended)」和「Full B now, in stages」，ScienceDirect 挡住的 9 篇选「Yes, send me the list」（自己手动下载）。补搜被每周用量上限截断后，用户说「Try again」（经发起会话转来），续跑。分支 `sahinidis-deeper`（worktree `../Optimization-Researchers-sahinidis-deeper`），从 main（bb7e997）开出。未推送
- 用量表：截断前显示 79%，报错之后显示 0%，此后 6% → 17%；读数和上限报错对不上，原因没查明
- 第一波来源（不用 agent；365d8c6）：CMU KiltHub 对脚本返回 403，改走 figshare 公开 API，取得 1989–90 年的 EDRC 报告五篇（S263 就是报告本身；S023、S036、S062、S054 按报告版读，引作 `[ID TR p. N]`）；他自己的文档 12 份记为 H014–H015、H017–H026：GAMS 演讲归档的两份 BARON 讲稿（H014 2003 年，H015 2002 年 COCOS），2002 年 UIUC 课程 cee498 的讲义与幻灯片（H017–H022，Internet Archive 副本），2017 年 UConn 的 ALAMO 讲座和 2021 年的谱松弛报告（H023、H024），ALAMO 手册 2013、2015 年版（H025、H026）；INFORMS 2003 的讲稿挂到它的 Scholar 行 S194（年份 2014 → 2003）；X001 = Nohra 2020 年博士论文（他指导，学生的口吻）。`team.json` 里他的 `chase_hints` 加五条：KiltHub 的 figshare API、OSTI 的 records API、三个组网站的 Internet Archive 副本、SSRN 与合作者主页、已知对脚本返回 403 的站点。S147 的 arXiv 版作者里没有他，不用
- T3.3 补搜（`team-chase.js`）：
  - 第一次运行（wf_792154a2-3a0）被每周用量上限截断，8 个 agent 只跑完 1 个，约 169 万 token。从 agent 记录逐份追出来源，保留 7 份已存的开放副本（b892650）：S013、S004、S093（1995 年预印本，UIUC 组网站上的 PostScript，IA 1997-01-12 的抓取，引作 `[ID preprint p. N]`），S178（UILU-ENG-95-4002 本身，取自 1997 年 baron.tar.Z 的 docs/），S021（EDRC-06-41-88，按报告版读），S158（合作者 Ploskas 的主页），S009（2013 年 10 月的录用稿，CCSI 网站的 IA 副本，`[S009 manuscript p. N]`）；S026 挂到的文件其实是 S263 的报告，删去
  - 续跑（`resumeFromRunId`，9 个 agent，约 243 万，33 次 WebSearch；3c5f744）：S030、S059 按 IBM 研究报告 RC25385（2013）、RC25318（2012）读，S019、S138 按 1997 年手稿读，S051 只剩 37 页里的前 7 页（IA 的两次抓取在第 81,408 字节之后全是 0），按部分精读计；新行 H027、H028（Ahmed 与他 1996–97 年的笔记，H028 证明过程规划 NP-hard）和 X002（Khajavirad 2011 年博士论文，与 Michalek 合带）；S175 的文件与 S012、S185 逐字节相同，不挂（一篇作品一份全文）；Tawarmalani 2001 年的博士论文在 IDEALS 上只对 Illinois 校内开放，没用
  - 开放全文 115 → 149（作品 381 → 397：+14 个 `H`、+2 个 `X`）；两篇学位论文行备注写明首页只有学生名、致谢页写他是导师，读卡 agent 不要判 WRONG-TEXT（dc0bb9b）
- T3.4–T3.5 第四轮读卡（`plan_reading_batches.py --no-abstract --reread S077,S109`，创始文本和报告设 core；`team-read.js` 用 `only` 分三波，每波 4 批以内，每波后查用量）：12 批 36 张卡（核心 c4-01–c4-09、补充 s4-01–s4-02、书籍模式 b4-01 读 Nohra 的 160 页论文），三波各 6 个 agent，约 170 万、185 万、200 万（212f190、2e3f259、4017c3d）；506 条摘录全部逐字。读卡人记下重叠，交给 T4 不要重复计：H020 的 52 张幻灯片有 22 张在 H015 里，S194 的 24 张有 17 张与 H014 相同，H021 p. 1 = H020 p. 19；S036 的规划结果与 S054 逐数相同
- T4 增量（`team-increment.js`，from integrate，label `second-pass`，max_growth 800；4 个 agent，约 182 万，92 分钟；d529457）：
  - SKILL.md 预算词数 11,743 → 12,640，低于 13,000，不跑 T3.7；仍是 6 个核心方法，没有新的升级（四项检查的表在 08 §12.5）
  - 11 处更正，标注而不删：Method 1 写的「从整数规划的 reduced-cost fixing 引入」不成立，1995 年的论文从凸扰动对偶推出缩减规则，缩减部分不引整数规划文献 [S013 preprint pp. 2, 5–8, 31–34]；LP/NLP 混合在 2013 年 5 月的 BARON 12.0 里已有，只用于已证明为凸的节点 [S030 TR pp. 1, 21–24]（原写 2018 年）；Method 2 的固定测试协议定在 2012–13 年；ALAMO 2013 年的形式还没有第一性原理约束；Misener 一条；卡片层面两处：S178 不是 S004 的报告版（a2-01、c4-01 的猜测），S138 的定理 7 依赖的不等式 (18) 在整块移动的规则下不成立（对照 S029 的引理），不引用
  - 08 §12：每个方法按作品各计一次（重叠讲稿与逐字节相同的文件合并），§11 的缺口逐条标出：1987–1995 关闭，2018 年的转向大体关闭，四项收窄，其余仍开；09 加 37 个 Second pass 块和 25 个原样移入块；技术目录加 PD14–17、DM18–29、EP16–26、WM14–19；RESOURCES 加 341–372 行
  - 我做的：front matter 描述里的「from 115 of his works」改为 147（149 篇开放全文减去两篇他指导的学位论文；这一步只许改 `researched:`），`check_ledger --before … --allow frontmatter,activation-numbers` 无损
- 声明抽审（两位零上下文审计员各判同一份包，约 53 万；e612989）：按 seed 2 从 SKILL.md 和台账全部 1,781 条带页码的声明里随机抽 20 条，只有 3 条落在新卡上，所以改用会话 scratchpad 里的抽样脚本，只从第二轮写下的分句里抽（4017c3d..d529457 新增或改动的行上、旧文里没有的分句，共 469 条；SKILL.md 12 条、台账 8 条），打包格式与 `audit_claims.py --sample` 相同，报告仍由 `--report` 写。A 判 18 supported、1 partial、1 uncheckable，B 判 18、2、0；两人只在 k=19 上不同，取较严的 partial，合计 18 / 2 / 0
  - k=8 收窄：2000 年手册重述了缩减和它对 incumbent 的有效性，没有收敛性的说法 [S077 pp. 12, 15–16, 20–21, 24]；原句移进台账 `#claim-audit`
  - k=19 保留：卡片没记 Nohra 那句原话，我在论文全文第 93、136 页（印刷页 79、122）逐字找到，台账那一行注明
  - 之后 `check_ledger --before`（不加 `--allow`）无损，预算词数 12,651
- MINLP T3.8 重跑（`team-integrate.js`，`new_fault_lines` 0；6 个 agent，约 220 万，65 分钟；b029e24）：
  - FL3、FL4、FL6 上他那一方加 7 张新卡（S004、S013、S023、S030、S059、S178、H020）：FL3 加「书面上的共同点」，他和 Grossmann 1990 年的报告（Grossmann 为通讯作者）说广义 Benders 分解在非凸问题上可能收敛到连局部最优都不是的点 [S023 TR pp. 3, 24]；FL4 加他 2002 年单独署名幻灯片里用 LP 的两条理由（论证，没有测量）和 BARON 12.0 只在凸节点用 NLP 界；FL6 加从 1995 年手册起在 BARON 里逐项开关组件。7 段新引文我也在本地全文的所引页码逐一找到
  - 论文清单加 7 条；成员简报也指向 08 的增量一节（其中的更正取代前面各节）；README、DEEP-READING 按第二轮改写，覆盖表与 `team_status.py --coverage`、`--short` 逐行一致；没有加分歧线（已是 6 条上限）
  - 复核 21 条（1 条阻断：DEEP-READING 里 H007 的年份），修订 agent 全部采纳
  - 我改的（不在 T3.8 的改动范围内；4e9115e）：SKILL.md 的技术目录指针 WM1–WM13 改为 WM1–WM19，台账那一行加注；08 §12.10 把 S093 改为 1996 年的章节、按 1995 年 6 月的预印本读。DEEP-READING 的覆盖说明补一句：第二轮又找到 8 篇脚本取不到的开放全文，连同 11-20 第二轮读卡时就取不到的 6 篇，共 14 篇待手动下载
- 理事会：圆桌里他那一方引 S001、S003、S018、S116、S133、S182，第二轮的更正都不涉及，不改；README 的 MINLP 一行加上 11-28 的 T3.8 重跑（04e4028）
- 闸门：`quality_check.py` 12/12；`verify_card_quotes.py` 506/506 逐字；`check_citations.py` 0 问题，`--roundtable` MINLP 95 处、理事会 183 处成员卡片引用，0 问题 0 警告；`check_ledger.py --before`：对 T4 前的副本（加 `--allow frontmatter,activation-numbers`）和抽审前的副本（不加），都无损；`build_card_index.py --check` 一致（330 行）；`team_check.py` 六个队都 0 失败（dfo 39 项、nonlinear 30、lp 11、milp 34、minlp 40、council 16；跳过的是本 worktree 里没有 txt/ 的摘录核对）；`answer_standard.py --check` 39/39、`--installed` 78/78；`check_links.py .` 500 个文件 0 断链；`selftest.sh`（`PYTHONUTF8=1`）全过；两队 `.md` 里没有 `{{`、`[TODO`
- 安装：`nikolaos-v-sahinidis`（112 个文件）和 `minlp-roundtable`（1 个）按 `git ls-files` 复制进 `~/.claude/skills`，共 113 个，逐字节一致，无多余文件；覆盖前核对已装副本与 main（bb7e997）的跟踪文件一致（忽略 CR），原文件夹另存在会话 scratchpad 的 `install-backup-20261128-sahinidis-deeper`。回退：按 bb7e997 的跟踪文件重装这两个文件夹
- 未做 / 未核实：
  - 14 篇开放全文待手动下载：S020、S111、S135、S099、S139、S150、S241、S264、S268（ScienceDirect 挡脚本），S049、S197、S068、S050、S227（Europe PMC 的渲染器、OUP、Annual Reviews、Taylor & Francis 对脚本返回 403）；S051 的完整文章（tandfonline）也算在内。用户点过「PDFs are saved」，但 papers/ 和用户目录里都没找到（11-28 查了两次），所以没有读
  - S008（Ryoo 与 Sahinidis 1995）仍是摘要卡；2002 年的书 S005 只有摘要卡（19 条书籍线索，没有读）；S027、S055、S083、S114、S124、S131 等仍无全文；2006–2010 年仍只有 7 篇全文
  - kit 三处（另做）：`build_card_index.py` 按批次名而不是轮次给同一作品的卡片排序，07 里 S077、S109（还有旧的 S147）的「re-read」注记方向反了（08 §12.1 记了）；`references/team-templates/roundtable-SKILL.md` 的成员简报没有这次加进 MINLP 圆桌的「增量一节」那句，重跑 T2 会丢掉；`audit_claims.py` 没有只抽某次增量写下的分句的选项（这次的抽样脚本留在会话 scratchpad）
  - 其他成员的摘录核对在本 worktree 里跳过（没有他们的 txt/）
- 成本（子 agent，不含主会话）：T3.3 被截断的一次 8 个 agent 约 169 万、续跑 9 个约 243 万；读卡三波 18 个约 555 万；T4 4 个约 182 万；声明抽审 2 个约 53 万；T3.8 6 个约 220 万。合计 47 个 agent、约 1,422 万 token，在估价 1,200–1,600 万之内
- 模型：Opus 5.5

## 2026-11-28 (27) · MILP Team 深读完成：补搜（T3.3）、三轮读卡（T3.4–T3.5）、综合（T3.6）、精简（T3.7）、声明抽审与全队整合（T3.8）

- 用户请求：「继续强化MILP Team」，在 (26) 之后选了「四位都深读 (Recommended)」：先跑 T3.3 补搜，报每人补到的全文数和读卡估价，再接着读卡、综合、精简、抽审和全队整合，估价合计约 4,000–6,000 万 token。第一轮读卡被每周用量上限截断后，用户两次说「接着做 做好了Merge」；最后说「做好了就开PR push and merge」。仍在分支 `milp-deep`（worktree `../Optimization-Researchers-milp-deep`）
- kit（T3.3 之前）：`acquire_fulltexts.py` 一篇作品只挂一份全文（d178506）。arXiv 标题匹配必须保留标题里的数字（SCIP Optimization Suite 5.0 曾匹配到 9.0 的预印本）；标题检索或 Unpaywall 给出的 arXiv 编号已归另一篇作品时不再挂；每次运行末尾列出内容相同的全文。离线桩测试 13/13 通过（旧脚本 9 个失败）；TEAM-KIT 一行，RUNBOOK §4 一条
- T3.3（`team-chase.js`，每人一个工作流，四个并行）：
  - Gleixner 57 → 90 篇有全文（4 个 agent，约 73 万 token）：ZIB OPUS 的副本经 Internet Archive 取得；SCIP Optimization Suite 3.2、4.0、5.0、7.0 的报告（T3.2 的标题检索给的是 9.0 的预印本）和 6.0（D004）现在各挂自己的 ZIB 全文；S022 挂着的 D002 的 IPCO 预印本删回
  - Lübbecke 10 → 93（7 个，约 157 万）：扫描件和 Type 3 字体的 PDF 做了 OCR；+6 条摘要；5 篇作品的 14 条书籍线索；SCIP Optimization Suite 4.0、6.0 的报告（T3.2 给的是 8.0 的预印本）现在各挂自己的 ZIB 全文；H001 挂着的 S031 修订版预印本删回
  - Achterberg 4 → 36（5 个，约 86 万）：博士论文 D004 和 ZIB 报告 R001–R022 经 Internet Archive 取得；+6 条摘要；3 条书籍线索；九篇正式发表版原先也挂着对应 ZIB 报告的文件，现在留给报告那一行；D022 有了自己的 IPCO 预印本（arXiv 2211.13545v1）
  - Fischetti 84 → 127（8 个，约 216 万）：+35 条摘要；4 篇作品的 6 条书籍线索；S002、S047、S081 重做 OCR；D010 挂着的 S063 手稿删回；S008 改挂它自己的期刊手稿；S172 的年份和出处更正（ODS 2025 的摘要，不是 2012 年的）
  - 留给用户手动下载（站点有验证页，没有绕过）：Achterberg D003、D005（ScienceDirect），Gleixner S099（JuSER）、S101（Taylor & Francis）
- T3.4（`plan_reading_batches.py`，第一轮）：Gleixner 26 批、Lübbecke 26、Achterberg 11、Fischetti 23，合计 343 篇、9,529 页。Lübbecke 的 S017（八章各有自己的行）和两本完整的 ATMOS 论文集 S103（Lübbecke）、S176（Fischetti）标 Role skip，理由写进行备注；Achterberg 存他主要论文全文的九行 ZIB 报告设为 core
- T3.5 第一轮（每人一个工作流，四个并行）跑了约 20 分钟就撞上每周用量上限：172 个 agent 只有 4 个跑完，其余报错，这一轮花了约 2,019 万 token。11-28 恢复后：
  - 逐批对照卡片文件和 digest：40 批卡片已经写完、只缺 digest（Gleixner 13、Lübbecke 11、Achterberg 8、Fischetti 8）。一个补写工作流按卡片写出 digest（29 个 agent，约 325 万），每份 digest 再逐条对回自己的卡片，全部一致。第一次补写的参数给错了（只有 Gleixner、编号为空），立即 `TaskStop`，查过没有写出文件
  - 其余 46 批（13、15、3、15）用 `only` 重读：4 个工作流、50 个 agent，约 1,996 万
  - RUNBOOK §4 加一条：读卡被用量上限截断后怎样收拾（80b1b39）
- 第一轮读卡查出的问题：
  - Fischetti 的 S012、S017、S003 在 T3.2 时（tesseract 还没加进 PATH）丢了数字，S086 丢了词，都重做 OCR（7000465）；S045 的文件其实是另一个标题的 2009 年草稿，改为新行 H006；H003 的第一个链接是 CPR 的中期报告，改挂 scb.se 上的期刊文章，它的首页也更正了出处（JOS 14 (4), 553–565）
  - Achterberg：读卡 agent 把 D024 标为 WRONG-TEXT，是误报。Tobias Pfender 是他的旧姓：MIPLIB 2003 和 2010 给 aflow 实例注的来源是 T. Pfender 的 diploma thesis，MIPLIB 2010 又把这些实例记在 T. Achterberg 名下，所以 D024 的报告是他的，第二轮重读；diploma thesis 补为 D036
- kit：holdout.md 封存件的规则补进 team-synthesize、team-tighten、team-increment、team-integrate 的 house rules（规则移植进 T1 时没带到这四步）：封存件的要点、摘录和决策不进 Skill、08、09、技术目录和圆桌文件；`selftest.sh` 检查每个写作 agent 的 prompt 都带这条（旧的 team-synthesize 8 个里 0 个带）；TEAM-KIT 一行，RUNBOOK §4 一条（80b1b39）
- T3.5 第二、三轮（摘要卡与元数据卡、重做 OCR 后的重读、新找到的开放副本）：第二轮 4 个工作流 13 个 agent，约 408 万；第三轮 3 个工作流 7 个 agent，约 155 万。四位都读完卡片：
  - Gleixner 103 张卡、197 条摘录全部逐字一致：S022 读 CC BY 期刊版，D005 读投稿稿；D001、S051、S022、S056 的摘要换成它们各自出版社的版本（原先用的是兄弟版本的摘要，S022 的写 6.6x 和 2.8，期刊版是 10.7x 和 2.9）
  - Lübbecke 111 张、188 条（187 条逐字一致，1 条忽略空格和符号后一致）：S030 读它自己的开放副本 arXiv cs/0310034v1（SODA 版）；S102 是 Scholar 上的垃圾行，Role skip
  - Achterberg 54 张、84 条全部逐字一致：D024 按旧姓下的报告读完全文
  - Fischetti 209 张、358 条全部逐字一致：S086 改回 PDF 文字层（11-27 的 OCR 把三张旋转的结果表弄乱了，而丢的词文档里本来就有）；S154 重做 OCR（ff/ffi 连字没映射）
  - 覆盖（`team_status.py --coverage`）：476 篇作品中 343 篇全文精读、8 篇部分精读、80 篇只有摘要、29 篇只有元数据（含读不了的）、16 篇不是本人的或不是研究；827 条摘录逐字核对
- T3.6（`team-synthesize.js`，每人 6 个 agent，共 24 个，约 1,387 万）：
  - Gleixner：SKILL.md 8,845 → 12,244 词；Method 7 升为核心方法（写清浮点求解器的契约，对着它证明精确层，再审计；S020、S013、S032、S058、S029、S050）；审稿 51 条，阻断 8 条，采纳 49 条
  - Lübbecke：8,774 → 12,740；Method 5 升为核心方法（交付什么就证明什么：用精确松弛给启发式定界，16 篇）；新增 H11–H13；审稿 57 条，阻断 5 条，采纳 55 条；FIDELITY.md 和 07 不再链接（里面谈到封存件）
  - Achterberg：8,861 → 11,957；仍是 6 个核心方法；全文更正了种子一事：他单独署名的研究里没有，合著的研究里有排列或重复；审稿 50 条，阻断 7 条，采纳 46 条
  - Fischetti：8,857 → 11,908；209 张卡合并版本后为 165 组；仍是 6 个核心方法；审稿 35 条，阻断 5 条，采纳 34 条
  - 封存件：Achterberg、Fischetti 各有两个候选只靠封存件立得住，只记名字；Gleixner 复述封存件的段落没有写进去
  - kit：team-synthesize 和 team-increment 的编辑、修复闸门加上 `answer_standard.py --check`（Fischetti 的 T3.6 在免责声明行的位置句后面又接了一句覆盖说明，当时没被发现）；TEAM-KIT 一行（62f55db）
- 操作员手改（受保护段落，kit 的任何一步都不许改；改动记进各自的台账；此后 `check_ledger.py --before … --allow frontmatter,activation-disclaimer` 会按设计报出这几行）：
  - Achterberg：Activation Rules 里两行关于种子的话改为「单独署名的研究里没有，合著的研究里有」
  - Gleixner：Research Integrity Rules 的 AI 使用一句写明一篇 2026 年合著预印本的披露 [S078 arXiv p. 27]；Activation Rules 的闭源求解器一行加上 Method 7（闭源求解器作浮点 oracle，推断）
  - Lübbecke：Activation Rules「Nothing in the record」的例子去掉 numerics 和 Benders design（全文显示两者是薄记录，不是空记录）
  - Fischetti：免责声明行里的覆盖说明挪到 Answer Standard 的位置句之前；S174 卡的实验设置页码改为文件页 6–7
- T3.7（`team-tighten.js`，每人 3 个 agent，共 12 个，约 387 万）：Gleixner 12,244 → 11,541 词，Lübbecke 12,740 → 11,653，Achterberg 11,957 → 11,529，Fischetti 11,908 → 11,569。四份都无损（`check_ledger --before` 不加 `--allow`，受保护段落逐字节一致），改短的行逐字存进台账的 Before T3.7 块
- kit：`check_ledger.py` 的删除检测也数带版本标记的页码引用（`[S025 TR pp. 3–12]`、`[S074 manuscript p. 23]`），间隔规则和 `check_citations.py` 一样。以前丢掉一个按版本引用的页码不会被发现（T3.6、T3.7 的审稿人提出）。9 个离线用例通过（旧脚本 3 个版本用例失败）；四位的 T3.7 仍然无损，多数到的页码 Gleixner 21、Lübbecke 54、Achterberg 2、Fischetti 2（4483d59、93d17de）
- 声明抽审（`audit_claims.py`，每人 20 条，seed 1；两位零上下文审计员各判一遍，取更严的判决；共 8 个 agent，约 210 万）：
  - Achterberg 20 条都支持（两位一致）；两位都提到的一处简化也收窄了
  - Gleixner 18 支持、2 部分（两位 19 条一致）；两条都收窄
  - Fischetti 18 支持、2 部分（19 条一致）；两条都收窄
  - Lübbecke 17 支持、3 部分（20 条全一致）；三条都收窄：Method 1 的括号里只留 VRPTW，准绳一句标 [inferred]；不再给丢掉的质量指标计数；综述 Origin 一行每个分句都引到真正说它的地方（播客 0:38:06–0:38:53，S027 pp. 139–140、142，pp. 7、37，pp. 1、6），播客原话对过本地转写
  - 四份 `10-claim-audit.md` 末尾各有一行「Acted on」
- T3.8（`team-integrate.js`，6 个 agent，约 269 万 token，70 分钟）：DEEP-READING.md 按模板写全（状态、流程、覆盖表与 `team_status.py --coverage` 逐行一致）；README 的 Honest Boundary 换成 `--coverage --short` 的摘要，并链接四份技术目录。圆桌六条分歧线全部保留，每位成员一方都改引自己的卡片和页码：FL2 让 Lübbecke 入座，FL3 按卡片更正种子和重复运行的说法，FL4 改名为 "a decaying weight, a cutoff with recovery, or both"，FL5 收窄；客座 Forrest、Bixby 仍引各自的 SKILL.md（LP Team 是轻量档，没有卡片）
  - 两位复核员提了 20 条意见（0 条阻断，6 条重要），修订 agent 全部采纳。它留给操作员三处：模板里另外两句指向 07 的话（随下一条的模板修复改好）；`team-integrate.js` 遇到轻量档客座时自己加注一句（未做，见下）；Fischetti 08 §11 的 2026 年 AI 声明清单漏了 S162（卡片 c12 记在 S162 p. 23，已补进 08 和台账的同一行，d2d7f74）
  - 封存件复查（我做的）：圆桌、README、DEEP-READING 里没有封存件的要点。两处挨得近的也查了：FL4 引 S164 p. 12 说的是 cutoff 与 recovery 叠加在加权泵上，不是 Fischetti H5 封存的那一段（treatment-blind delivery）；FL1 引 Achterberg 访谈 1:00:45–1:02:20，是封存的 H5（1:02:20–1:05:00）之前那段关于自动分解和 GCG 的回答，holdout.md 写明它不封存
- kit：圆桌模板（88514e0）。成员简报里加一句：成员的 SKILL.md 说哪个文件存着留给之后验证的封存材料，就不打开它，只引 SKILL.md 和它链接的文件给出的卡片号与页码；分歧线前言和论文清单对这样的成员改指它的卡片对照表 `09-evidence-ledger.md#card-key`。只影响 SKILL.md 标了 07 关闭的成员（目前只有 MILP 的成员有 `holdout.md`；DFO 还有四位的 09 没有 `card-key` 锚点）；MILP 圆桌由 T3.8 的修订 agent 按这三处改好；TEAM-KIT 一行
- `product/README.md` 和 `README.en.md` 的 MILP 一行一起改为深读档，写明 T1 的封存题验证做在深读之前、之后没有重跑（9211c16）
- 安装：四个成员文件夹和 `milp-roundtable` 按 `git ls-files` 复制进 `~/.claude/skills`（共 314 个文件，逐字节一致，无多余文件；覆盖前这五个文件夹与 main e33a9c6 一致，原文件夹另存在会话 scratchpad 的 `install-backup-20261128-milp-deep`）。回退：按 e33a9c6 的跟踪文件重装
- 闸门：`team_check.py` 六个队都 0 失败（MILP 34 项、0 跳过；别的队跳过的是要用本 worktree 没有的 `txt/` 的摘录核对）；`answer_standard.py --check` 39/39、`--installed` 78/78；`check_citations.py --roundtable`：MILP 81 条成员卡片引用、理事会，都是 0 问题；`check_links.py .` 500 个文件 0 断链；`selftest.sh`（`PYTHONUTF8=1`）全过
- 更正 (26)：Fischetti 丢了数字的不只 S047，S003、S012、S017 也是（第一轮读卡时发现，已重做 OCR）；Lübbecke 旧 worktree（`../Optimization-Researchers-milp-team`）里没提交的演讲字幕是 4 份，不是 3 份，按 playbook 第 2 条（`talks/` 里的材料只留在本地）不提交，并不是「深读他时再处理」；同一处还有 Achterberg 的一份访谈摘录，同样只留本地
- 未做 / 未核实：Lübbecke S030 在 SODA 2004 论文集里的页码（行里只有截断的会名，没有 DOI）；Fischetti H006（2009 年草稿）是不是 S045（MPC 2012）的早期版本，没找到开放的摘要或全文来核对；Fischetti S112（2009 年「to appear」，Crossref 查不到）有没有换标题发表（S024 同为这三位作者），没查；Achterberg 的 OPUS 书章记录 docId 2963（2002，署名 Tobias Pfender）只记在 D024 的行备注里，没有单列成行，也没有读；上面四条留给用户手动下载的全文；T3.8 修订 agent 留下的 kit 一处（`team-integrate.js` 遇到轻量档客座时自己加注，这次在 DEEP-READING 里手写了）；Fischetti 的 08 §1 写 205 张卡，按 digest 是 209 张（198 篇作品，11 篇各有两张），205 的口径没有核对；深读后的封存题验证（T1 的 `validate` 重跑）
- 成本（子 agent，不含主会话）：T3.3 24 个 agent 约 532 万 token；T3.5 第一轮（被截断）172 个约 2,019 万；digest 补写 29 个约 325 万（参数给错、立即停掉的那一次没有用量记录，未计）；第一轮重读 50 个约 1,996 万；第二、三轮 20 个约 562 万；T3.6 24 个约 1,387 万；T3.7 12 个约 387 万；声明抽审 8 个约 210 万；T3.8 6 个约 269 万。合计 345 个 agent、约 7,688 万 token。估价是 4,000–6,000 万，超出的主要是第一轮被截断：截断那一轮花了约 2,019 万，补写和重读又花了约 2,321 万
- 模型：Opus 5.5

## 2026-11-26 (26) · MILP Team 深读起步：四位的发表全表（T3.1）与开放全文（T3.2）

- 用户请求：「继续强化MILP Team」；问怎么强化时选了「先收四位的发表全表 (Recommended)」（T3.1 发表全表 + T3.2 开放全文，跑完给出每人的作品数、开放全文数和深读估价，再定谁读、读多少）。分支 `milp-deep`（worktree `../Optimization-Researchers-milp-deep`），从 `main`（e33a9c6）开出
- T3.1（`team-harvest.js`，每人一个工作流，四个并行；每个 2 个 agent，合计 8 个 agent、约 294 万 token，各约 51–52 分钟）：
  - Gleixner 116 篇（Scholar 107 行，`DUFnBNcAAAAJ`，取自他 ZIB 主页上的链接）；Lübbecke 127 篇（120 行，`cYIpR60AAAAJ`，取自 DBLP 登记的主页）；Fischetti 222 篇（198 行，`5rOdaqAAAAAJ`，DBLP 与主页都链着这个编号）
  - Achterberg 57 篇，没有 Scholar 页面：Scholar 搜索要登录、普通检索停在验证页，都没有绕过；合作者的 Scholar 列表里也没有他。全表以 DBLP 23 条、ZIB 报告系列 22 条为主，另有 Crossref 补的条目和专利；他的引用数取自 Crossref，27 篇为空，T3.4 按引用数挑核心论文时要留意
  - 三个 Scholar 编号我逐个打开页面核对名字后写进 `team.json`（`new_team.py --set-member`）；四份 `validate_works.py` 0 错误；独立审计（按年份重抓，或对照 DBLP、zbMATH、OpenAlex、存档的 ZIB 个人页）都没发现漏收
  - Fischetti 的 harvest agent 用 WebFetch 看主页上的 PDF 时，把 6 个 PDF 存进了会话的 tool-results 目录（不在仓库，没有使用）
- kit：`dblp_works.py --pid 24/5951`（Lübbecke）在 DBLP 把一条 DOI 写成 `10.48550/ARXIV.CS/0310034` 时抛 IndexError（区分了大小写）；新增 `arxiv_from_doi()`，6 个用例和一次对 DBLP 的实跑（58 条，取到 `cs/0310034`）都通过（6cb7a29）
- T3.2（`acquire_fulltexts.py`）：
  - 第一次四个进程并行（各 `--delay 8`）：arXiv 每人回 13–17 次 429，Fischetti 在第 28/201 篇因 `ConnectionResetError`（WinError 10054）退出码 1。另外三个随即停掉：`TaskStop` 只停了外层 shell，三个 python 子进程另用 `Stop-Process` 结束
  - kit：`acquire_fulltexts.py` 的网络异常统一为 `NET_ERRORS`，连接被重置也重试，单个下载链接失败只跳过这一个、不再让整次运行退出；模拟重置的测试通过（e013546）
  - 按顺序重跑（默认 `--delay 3`，带 `--recheck`），再对仍被限流的 7 篇跑 `--only … --recheck`，都没有再收到 429
  - 标题检索把同一份 arXiv 预印本同时挂到会议版和期刊版，下了 8 份相同的文件（sha1 相同；Gleixner 6 份，Lübbecke、Fischetti 各 1 份）：按 T3.1 的归属删回多挂的编号，行备注写明归属，`--drop` 掉文件
  - 结果：Gleixner 57/103、Fischetti 84/201、Lübbecke 10/116、Achterberg 4/54 篇有开放全文（合计 155/474）；每人的 PDF、txt 与 INDEX 的 txt 行一一对应。Fischetti 的 S047 文字层丢了数字，本机没有 tesseract，留待 `--reocr`
  - Achterberg 的博士论文（D004，TU Berlin 2007）和 ZIB 报告、Lübbecke 的 GERAD 与 Optimization Online 报告挂在仓储的详情页上，不是 .pdf 链接，下载脚本不抓，留给 T3.3 补搜
- RUNBOOK §4 加两条：T3.2 的下载进程按顺序跑；T3.2 之后查 `same arxiv`，删回多挂的编号，T3.3 时把这几篇放进 `skip_ids`（Gleixner D004、D001、S051、S056、S057、S077，Lübbecke S030，Fischetti S187）
- 闸门：`team_check.py product/milp-team` 12 项 0 失败（仍按轻量档查）；`answer_standard.py --check --installed` 78/78
- 安装：四个成员文件夹按 `git ls-files` 复制进 `~/.claude/skills`（共 88 个文件，逐字节一致，无多余文件；覆盖前与 main e33a9c6 一致，原文件夹另存）。回退：按 e33a9c6 的跟踪文件重装
- 未做（等用户定）：T3.3 起的深读；Fischetti S047 的 OCR；Lübbecke 旧 worktree（`../Optimization-Researchers-milp-team`）里 3 份没提交的演讲字幕，深读他时再处理
- 成本：T3.1 共 8 个 agent，约 294 万 token；T3.2 是脚本，不花 token
- 模型：Opus 5.5

## 2026-11-26 (25) · README 配上英文版

- 用户请求：「read me一定要有英文版本」。分支 `readme-en`（worktree `../Optimization-Researchers-readme-en`），从 `main`（35c4333）开出
- 盘点：仓库跟踪的 README 里，各队 README、模板和 26 份 `private/README.md` 本来就是英文；只有中文的四个：仓库首页 `README.md`、`product/README.md`、`scripts/workflows/README.md`、`scripts/answer_eval/README.md`
- 新增四份 `README.en.md`，逐段翻译，段落、表格、代码块、链接与中文版一一对应（脚本比对过标题数、表格行数、代码块数和链接集合，四对都一致）；两份顶部互相链接（`[English](README.en.md) | 中文`、`English | [中文](README.md)`），原来指向 `README.md` 的链接不变
- 中英两版同步改掉的过时说法：首页目录树的 `product/` 一行（原来只写 dfo-team、nonlinear-team，改为六个队）；`product/README.md` 开头（原来写「DFO Team / NLP Team 的逐人研究者 skill」）；同一文件理事会一行里的 MINLP「四位深读」，Sahinidis 完成后改为五位
- 规则：RUNBOOK §6 加一条，README 一定要有英文版，改其中一份时同一次提交里改另一份；TEAM-KIT 本地修改表加一行（`scripts/` 下的两份英文版和中文版的切换行）
- 闸门：`check_links.py .` 472 个文件 0 断链；`selftest.sh` 全过
- 未改：`scripts/workflows/README.md` 的「实跑状态（2026-09-27）」一段是 kit 原文，说除 `team-read.js` 外只跑过预览，已经过时（之后 T2、T3.3、T3.5–T3.8 都在本仓库的队上实跑过）；中英两版都照原文
- 模型：Opus 5.5

## 2026-11-26 (24) · skill 列表只留入口：30 位研究者设为 name-only

- 用户请求：「帮我发一下researchers的skills结构 以后researchers增加不可能所有东西都放到一个skill里」；看过结构说明页（claude.ai 私有页面）后：「嗯 就这么做 按领域划分就行」
- 依据：Claude Code 每一轮都把每个已装 skill 的描述放进上下文，列表超出预算（`skillListingBudgetFraction`，默认 1%，本机设为 0.02）后，从调用最少的 skill 开始去掉描述。当时本仓库 39 个 skill 的描述共 32,377 字符，占已装 213 个 skill 描述的 44%；本会话的列表里已有 10 位研究者只剩名字（Bixby、Fletcher、Misener、Burer、Dey、Wright、Leyffer、Achterberg、Ye、Nesterov）
- 改动（本机）：`~/.claude/settings.json` 加上 `skillOverrides`，30 位研究者设为 `"name-only"`，按领域排列（LP、MILP、NLP、DFO、MINLP、理事会）；9 个入口保留描述：`optimization-lead`、五个队的圆桌、`council-roundtable`、`dfo-team`、`nlp-team`。原有设置逐键比对未变，改前备份了一份
- 写法核对：`skillOverrides` 以 skill 名字为键，取值 on、name-only、user-invocable-only、off（Claude Code 的设置 schema，与 code.claude.com/docs/en/skills 一致）；30 个键与已装 SKILL.md 的 `name:` 一一对应
- 文档：`product/README.md` 安装一节写明这条规则和原因（30 位研究者的描述合计约 25,000 字符）；RUNBOOK §6 加一条：新研究者装好后在 `skillOverrides` 里加一行
- 结构说明页内容：三层结构（总入口、六个圆桌、研究者文件夹）、一位研究者的文件夹里有什么、圆桌怎么调成员、加一位研究者要改的地方、随人数增长的东西、几种做法
- 未验证：本会话的 skill 列表是否已按新设置刷新；新会话里看 `/context` 的 Skills 一行
- 成本：一个查文档的 agent，约 14 万 token
- 模型：Opus 5.5

## 2026-11-26 (23) · 小修：Sahinidis 的元数据、两个旧断链、四个脚本的 --help

- 用户请求：「先修小问题」（条目 (22) 未做项里的三件：核对 Sahinidis 的元数据修正建议，修掉两个旧断链和 `--help`）。分支 `small-fixes`（worktree `../Optimization-Researchers-small-fixes`），从 `main`（1e2cdd5）开出；合入本地 main，是否推送由用户定
- Sahinidis 的 `works.json`：建议来自读卡第二轮和 T3.6 复核（原话在工作流记录里），每条先查来源再改；改动脚本先断言旧值，旧值不符就停：
  - 补 DOI（Crossref 核对）：S081、H002 是两期特刊编者写的 Prologue（Optim. Eng. 3(3):223–225，2002；4(1-2):5–6，2003；H002 原备注「Crossref 没有记录」不对）；S343（FOCAPD 2014 委员名单 pp. xvi–xvii，53 人，含 Sahinidis）；S357、S372（Interfaces 的 Book Reviews 栏目，DOI 属于整个栏目，备注写明）；S245（FOPAM 社论，不是他的，skip 行）
  - S072：Crossref 另有一条重复记录 10.1016/s0098-1354(97)00037-9（只列一位作者），保留三位作者的原 DOI，写进备注
  - S354：作者补上 Xiaowei Bao（Crossref、zbMATH、CV 一致）
  - H007：DOI 10.1137/24m1665027，SIAM Review 68(4):697–748，2026（2026-11-12 在线）；标题保留读过的手稿（2024 年 6 月 Optimization Online 版）的标题，正式标题写进备注，卡片上的页码仍是手稿页码
  - S191：出处补 The Optimization Firm，年份按手册首页改为 2021（1 月 13 日；Scholar 写 2020）
  - S237：Zenodo 数据集 10.5281/zenodo.7867206（2023-04-25 发布）；说明文档本身没有日期，2020 年 10 月的 S116 已引它
  - S387：OSTI 10.2172/3027686，ACS Spring 2026（亚特兰大）的海报；S388：MIP Workshop 2024 的海报；两条的 kind 由 preprint 改为 conference
  - H009：Dey 主页上的公开预印本（HEAD：HTTP 200，300,013 字节，与读过的本地文件一样大），原备注「没有公开版本」改掉；条目 (22) 第一轮读卡时提出的「这份手稿能不能引」随之有了答案
  - INDEX 用 `acquire_fulltexts.py --only NONE` 离线重建（不联网），只变了 S191、S237、S387、S388、H007 五行（年份、出处、类型）；`validate_works.py` 0 错误，警告 150 → 144
  - 年份是本地文件名 slug 的一部分，这五篇的 txt（主 checkout 里还有 PDF）要按 `acquire_fulltexts.slug` 改名，否则 `acquire_fulltexts.py` 找不到会重新下载；本 worktree 里改名后 435 条摘录仍全部逐字。RUNBOOK §4 那一条改成「标题或年份」
  - S342（序言）、S382（1999 年委员名单）不改 Role：读过全文的服务类条目（编者按、状况报告、序言、人物介绍）全队都留 `supplement`、算作全读，只有元数据的同类条目才标 `skip`（DEEP-READING 的 *Skipped* 一条）；两张卡都没有方法链接。账本 T3.6 复核一节加一条 Follow-up 记下这些
  - DEEP-READING 的 *Uneven periods*：Sahinidis 的「2020s 41/26、undated 3/0」改为「2020s 44/26」（三篇有了年份）；按 INDEX 重算，旧数与原文一致
- 断链：`references/fidelity-scorecard.md` 有一条社区收录规则指向原仓库的 `../COMMUNITY.md`、`../CONTRIBUTING.md`，改为不带链接的说明；全仓库 `check_links.py .` 468 个文件 0 断链
- kit：`mark_read_from_cards.py`、`quality_check.py`、`merge_research.py`、`srt_to_transcript.py` 响应 `-h` / `--help`（打印模块说明，退出 0）；`mark_read_from_cards.py` 参数不对时打印用法、退出 2，路径不对时一行报错、退出 1（原来是 traceback）；`quality_check.py` 也接受 skill 目录；后两个脚本加上 UTF-8 输出设置（不开 UTF-8 模式、输出重定向时 `--help` 也不崩）；`selftest.sh` 去掉这四个脚本的 `--help` 豁免。在 Sahinidis 文件夹的副本上跑 `mark_read_from_cards.py`，INDEX 一行不变。TEAM-KIT 本地修改表加两行
- 闸门：`team_check.py` dfo 39 项 0 失败（5 项跳过）、nonlinear 30/0（2）、lp 11/0（1）、milp 12/0、minlp 40/0（4）、council 16/0（1），跳过的是本 worktree 里没有 txt 的摘录核对与客座提示（Sahinidis 的 txt 复制进来了，他的 435 条逐字）；`answer_standard.py --check` 39/39、`--installed` 78/78；`distill_check.py teams --installed` 0 ✗（11 ⚠，同前）；`selftest.sh product/minlp-team` 全过（「py_compile + --help」现在查全部脚本）
- 安装：`nikolaos-v-sahinidis` 按 `git ls-files` 复制进 `~/.claude/skills`（88 个文件，逐字节一致，无多余文件；覆盖前与 main 1e2cdd5 一致，原文件夹另存）。回退：按 1e2cdd5 的跟踪文件重装
- 未做：主 checkout 里这五篇全文的改名，等这些改动进了它所在的分支再做（RUNBOOK §4）；条目 (22) 列的 18 篇拿不到的开放全文；圆桌入座表里 Sahinidis 的「Leads when」一行；Grossmann 的深读
- 成本：没有用 agent；联网只查了 Crossref、Zenodo、OSTI 的元数据接口和 H009 链接的 HEAD
- 模型：Opus 5.5

## 2026-11-21 (22) · Sahinidis 深读（T3.3–T3.7、声明抽审）与 MINLP T3.8 重跑

- 用户请求：「Merge and Push接着做」；问接下来做哪几项时选了「Sahinidis 深读」（T3.3 → T3.5 → T3.6 → 声明抽审 → 重跑 MINLP 的 T3.8）。分支 `sahinidis-deep`（worktree `../Optimization-Researchers-sahinidis-deep`），从 `main`（d18e4ef）开出，中途 merge main（39cad7c，PR #5，f7d41a8），此后字数一律是 `answer_standard.py --words` 的预算词数；合入 main 后按「Merge and Push」推送
- T3.3 追全文（`team-chase.js`，15 个 agent，约 370 万 token；40d3855）：新增开放全文 85 篇（共 113），摘要 79 条（共 120），书籍线索 8 条
- T3.5 读卡（`team-read.js` 三轮，`plan_reading_batches.py` 分批）：
  - 第一轮（24 个 agent，约 860 万；dde06ba）：22 批 113 张卡（核心 c01–c12、补充 s01–s10），217 条摘录逐字；S167、S040、S147 判为文件不对（下载到的不是这一篇）
  - 第二轮（8 个，约 264 万；d8cccb3）：6 批 176 张摘要与元数据卡（a2-01…a2-06）；轮中新找到 24 条摘要、5 篇开放全文
  - 第三轮（4 个，约 102 万；8bc1fa8）：为第二轮找到的 5 篇写全文卡（c3-01、s3-01）。合计 294 张卡、288 篇，435 条摘录全部逐字
  - 我做的：工作流建议 `--drop S167,S017,S040,S007,S147`，核对后只删 S167、S040、S147 三个错文件，S017、S007 的文件是对的；INDEX 里 16 行（不是他的作品或不是研究）标 Role = skip，S167、S040 因文件不对也标 skip；笔记里的 Xeon X5650、Matlab R2010a 放进行内代码（引用检查器把它们当卡片 ID，3c95841）；kit：`merge_chase.py` 在 cp1252 控制台读 `acquire_fulltexts.py` 的输出时 UnicodeDecodeError、退出 1，改为按 UTF-8 解码（05e17cb；先复现再修，修后 exit 0，INDEX 不变；TEAM-KIT 补一行，a5ab9b4）
- T3.6 综合（6 个 agent，约 331 万；a5e61c2）：
  - 核心方法 5 → 6，新 Method 6「先证明问题难，再给启发式一个界」（7 篇全文，2000–2004，2021、2026 年有回声），解决了诚实边界里「science of heuristics」一项
  - 提出的 H11（看哪一侧的界停住，据此分工）、H12（排序的候选池）写进 Workflow B1 第 3 步和 Workflow D 第 6 步，启发式仍是 10 条；IP 技巧、有限分支并入 B2，「统一再排序」并入 Method 5 第 1 步，算例设计并入 Method 4 第 8 步；没有方法降级，Method 3 没收窄
  - 17 处更正，例如 2005 年的关键想法是 lifted outer approximation；Inner Tension 2 写成 2000–2025 的时间序列；2013 年的留出集是仿射变换；删去 Ryoo 博士论文的年份；Heuristic 3 的计数是 163
  - 复核 40 条，采纳 38 条；预算词数 12,034
- T3.7 精简（3 个 agent，约 98 万；0ec84c1）：12,034 → 11,595，`check_ledger --before`（不加 `--allow`）无损
- 声明抽审（两位审计员各自判同一份 20 条样本，约 48 万；9235f6a）：A 判 17 supported、3 partial，B 判 15、5，都没有 unsupported；k = 3、6 两条有分歧，取较严的，结果 15 / 5 / 0。5 条 partial 和审计员在样本外指出的 3 处，逐条到卡片和全文核对后收窄：以认证最优值作标尺只有 1999 年是 BARON 认证的，2009、2017、2025 年是各求解器找到的最好值，2026 年的幻灯片没说来源；2025 年的范围缩减由 incumbent 驱动，不是基于对偶；2025 年只是提出一个学习得到的探测开关规则，没说进了 BARON；2025–26 年的 BARON 内部论文有一篇第一作者在 Georgia Tech（S190）；「同一硬件上重跑旧版本」改引 S270 p. 5；S003 只支持「速度与可靠性」这一判据。原句逐字移进账本 `#claim-audit`；之后无损检查（不加 `--allow`）、引用、12/12、链接都过，预算词数 11,730
- 理事会 FL5：Sahinidis 有卡之后，理事会 `team_check` 一项失败（分歧线上有卡的成员必须引卡）。为这一条重跑理事会 T3.8 太贵，我手工把他那一方的 5 条说法改引卡片 S003、S018、S133、S116、S001，数字与两段引文到全文核对；Relation 一句改引 S182 p. 1；理事会 16/0
- MINLP T3.8 重跑（6 个 agent，约 217 万，66 分钟；f8570fc）：
  - FL3、FL4、FL6 上他那一方改以 10 张卡为据；FL4 改为「已发表方法的对照，不是争论」：他自己 2011 年综述的卡片（S018 p. 16）把一个类似结果记在 Burer 2008 年报告名下，p. 27 把 Burer 的分解算法列为更现实的路线。圆桌诚实边界里有单边书面批评的只剩 FL2、FL3
  - 成员表里 Sahinidis 的视角一行加上 Method 6 的问题（启发式有没有证明或算出的界）；README、DEEP-READING 按五位深读、Grossmann 停在 T3.2 重写，覆盖表逐字取自 `team_status.py`
  - 复核 15 条（0 阻断、3 重要），采纳 13 条，2 条不在本步范围（见下）
- 我核对后改的（不在 T3.8 的改动范围内）：
  - 抽查 FL3、FL4、FL6 上他那一方：S006 pp. 23–24 的 6 到 23 倍 CPU 时间、S053 的八种松弛与 MINOS 失败、S133 的四个算例与 BARON 20.4 只在根节点用 QCP、S046 的 1740 题与「catches up」，卡片上都有；S018 的「at more realistic computing times」在全文第 27 页
  - Sahinidis：激活规则的圆桌一行还写「07 出现以前引笔记」（08 §3.2 第 17 条建议改，T3.6 没改），改为先引卡片、没有卡片才引笔记，与 Leyffer、Misener、Burer 一致；08 §1 的「S 280」改为 S 274（按卡片标题重数：294 张卡、288 个 ID，S 274、H 13、D 1）。`check_ledger --before --allow activation-disclaimer` 只放行这一行，12/12；预算词数 11,743，README 状态列和 DEEP-READING 里说「现在」的一处同步（1890cbd、87e3a93）
  - 理事会：S182（2020 年《Statistical Science》讨论，全读）有卡之后，FL2、主持人变体、诚实边界、FL5 文献表里的「no card」都改了：讨论引 S182（p. 6 的计时比较在全文第 6 页核对），回应文章仍不在卡上；Bao–Sahinidis–Tawarmalani 2011 改记 S018；Ruiz–Grossmann 2013 仍无卡，改记笔记 05 §A5。Bertsimas 的 ML 领域文件里同一句改成文字说明，不写编号（`check_citations.py` 会把成员文件里的裸 S### 当成本人的卡片）。理事会 README：MINLP 一行、状态日期、有卡客座名单加上 Sahinidis、安装说明；`product/README.md` 的 MINLP 一行（5fe2c2b）。首次会话记录（2026-10-31）是当日的记录，不改
- 闸门（合入前）：`team_check.py` dfo 39 项 0 失败（5 项跳过）、nonlinear 30/0（2）、lp 11/0（1）、milp 12/0、minlp 40/0（0 跳过）、council 16/0（1）；跳过的是本 worktree 里没有 txt 的摘录核对与客座提示；`answer_standard.py --check` 39/39、`--installed` 78/78；`distill_check.py teams --installed` 0 ✗（11 ⚠，同前）；`check_citations.py --roundtable` minlp 83 处、council 183 处成员卡片引用，0 问题 0 警告；`check_links.py` product 408 个文件、teams 33 个，0 断链；全仓库 468 个文件有 2 个断链（`references/fidelity-scorecard.md` 指向 `../COMMUNITY.md`、`../CONTRIBUTING.md`），main 上同样有，不是本分支带来的；`selftest.sh` 全过；两队 `.md` 里没有 `{{`、`[TODO`
- 安装：4 个文件夹按 `git ls-files` 复制进 `~/.claude/skills`（nikolaos-v-sahinidis 88 个文件、dimitris-bertsimas 245、minlp-roundtable 1、council-roundtable 1，共 335 个，逐字节一致，无多余文件；覆盖前核对已装副本与 main 39cad7c 一致，原文件夹另存）。37 个已装文件夹的跟踪文件合计 59 MB。回退：按 39cad7c 的跟踪文件重装这 4 个文件夹
- 未做：
  - 拿不到的开放全文：KiltHub 返回 403（S263、S023、S036、S062、S054、S021）；PMC 作者稿被拦（S197、S049）；CC BY 或免费 PDF 被机器人检查挡住（S020、S111、S135、S099、S139、S150、S241、S264、S268、S050）；S068 的 Wayback 副本被权限系统拒绝。没有手动下载
  - works.json 元数据的修正建议：S081、H002、S372、S072、S354、S357、S343、H007、S191、S237、S387、S388；S382、S342 可能该标 Role = skip
  - T3.8 复核里不在本步范围的一条：`mark_read_from_cards.py`、`quality_check.py` 不响应 `--help`（kit 改动，另做）
  - 圆桌入座表没有 Sahinidis 新的「Leads when」一行（需要证明或算出界的启发式由他主答），重跑 T2 才会加
  - Grossmann 的深读（T3.3 起），之后再重跑 T3.8
- 成本：工作流与审计共 68 个 agent，约 2,290 万 token（T3.3 370 万、读卡三轮 1,226 万、T3.6 331 万、T3.7 98 万、声明抽审约 48 万、T3.8 217 万）
- 模型：Opus 5.5

## 2026-11-20 (21) · 字数预算不计回答标准一节；Scheinberg 精简（T3.7）

- 用户请求：「Merge and Push接着做」；问接下来做哪几项、回答标准一节算不算进预算时，选了「Sahinidis 深读」（另起分支，见下一条）和「不计入，只精简 Scheinberg (Recommended)」。分支 `word-budget`（worktree `../Optimization-Researchers-word-budget`），从 `main`（d18e4ef，PR #4 合并后）开出；合入 main 后按用户的「Merge and Push」推送
- 来由：2026-11-14 起每个研究者 skill 多了回答标准一节（1,203 词），`team_status.py` 按整篇数，Burer 13,586、Audet 14,019、Scheinberg 14,273、Conn 13,087、Nocedal 13,088、Bertsimas 14,203 都过了 13,000 的 T3.7 门槛
- kit（d181096、6e6d200）：
  - `answer_standard.py --words`：每个 SKILL.md 一行，先是预算词数（不算这一节连同两行标记），再是路径、总词数和这一节的词数；`word_counts()`、`budget_words()`；路径不存在退出码 1
  - `team_status.py`：`skill_words` 和 `--max-words`（13000）改用 `budget_words()`；导入不到 `answer_standard` 时整篇都算
  - `team-synthesize.js`、`team-tighten.js`：目标、上限和闸门从 `wc -w` 改为 `--words` 的第一列，prompt 写明这一节原样不动
  - 数法是 `str.split()`，与 `team_status.py` 原来一样。C locale 下的 `wc -w` 不算只由 →、✗、≤ 这类符号组成的词：Scheinberg 的 SKILL.md 上是 12,585 对 12,750，差的正好是 165 个这样的词（C.UTF-8 下 12,748）。所以以前工作流的 `wc -w` 闸门和 `team_status.py` 一直差约 1%，现在两边用同一个数
  - 文档：工作流 README 参数表、手册失败模式一行、提炼框架 §十一、TEAM-KIT 本地修改表、RUNBOOK §4；`selftest.sh product/dfo-team` 全过（UTF-8 模式）
- 新数法下的预算词数：Scheinberg 13,070（唯一超出）；Bertsimas 13,000（正好在上限，不算超）；Audet 12,816；Burer 12,383；Nocedal 11,885；Conn 11,884；Curtis 11,742；Dey 11,639；Powell 11,491；Vicente 11,365；Leyffer 10,533；Misener 10,393。圆桌不是研究 skill，不在预算内（council-roundtable 16,234）
- 文档（16ce197）：MINLP README 的状态列换成新数，README、DEEP-READING 不再说 Burer 待 T3.7；理事会 README 的 MINLP 一行同步，Bertsimas 一行注明按新数法正好 13,000
- Scheinberg T3.7（3 个 agent，约 113 万 token，73 分钟）：预算词数 13,070 → 11,547（总词数 14,273 → 12,750），账本 16,414 → 24,275 词（wc -w）。复核 9 条全部采纳，其中 1 条只采纳一半：Papers 列表不恢复题目（Burer、Misener、Leyffer 精简后的列表也没有题目，题目都在账本 #sources），改为注明引用前到账本核对；路由表去掉 Methods 一列（方法仍写在各工作流的步骤里）
- 我重跑的闸门：`check_ledger.py --before`（不加 `--allow`）无损（58 个卡片 ID、216 处页码、62 段引文都在；front matter、Activation Rules、Research Integrity Rules、Student Mode 逐字不变）；`quality_check.py` 12/12；`check_citations.py` 0 problems；`team_check.py` 六队 0 失败（lp 11 项、milp 12、minlp 35、dfo 39、nonlinear 30、council 16；跳过的是本 worktree 里没有 txt 的摘录核对和客座提示）；`answer_standard.py --check` 39/39、`--installed` 78/78；`check_links.py` product 403 个文件、teams 33 个，0 断链
- 安装：`katya-scheinberg` 按 `git ls-files` 复制进 `~/.claude/skills`（71 个文件，逐字节一致，无多余文件；覆盖前与 main 一致，原文件夹另存）。回退：按 d18e4ef 的跟踪文件重装这个文件夹
- 成本：Scheinberg T3.7 约 113 万 token（3 个 agent）
- 模型：Opus 5.5

## 2026-11-20 (20) · LP、MILP、MINLP 三队的团队层与 MINLP 深读收尾：team_check 全部 0 失败

- 用户请求：「Fix这些失败」（接条目 (19)：`team_check.py` lp 2 项、milp 2 项、minlp 7 项失败，与 origin/main 相同）。分支 `team-layers`（worktree `../Optimization-Researchers-team-layers`），从 `main`（8d5c157）开出，完成后快进合入本地 main。未推送
- 失败的来由：LP、MILP、MINLP 三队的圆桌与 README 还是模板（团队层 T2 没跑）；MINLP 深读成员 Leyffer、Misener 只有卡片，没有 T3.6 综合（07–09、technique-catalog），团队 T3.8 也没跑
- 顺序：LP、MILP 的 T2（轻量档，`deep_tier: false`）与 Leyffer、Misener 的 T3.6 四个工作流并行（文件互不重叠）；两位综合过闸后跑 MINLP 的 T2（`deep_tier: true`），再跑 T3.8
- LP Team T2（11 个 agent，约 418 万 token，93 分钟）：lp-roundtable 三人入座、4 条 fault lines（两边都有证据；7 条单边对照删去并写明缺哪一边）；README、DEEP-READING 换成轻量档说明；三份 RESOURCES.md 逐行核对（Huangfu 从 T0 骨架补到 110 行）。两位只读复核 20 条意见（1 条严重：圆桌诚实边界写「没读过全文」，与成员 skill 引的页码矛盾），修了 17 条，2 条有理由不修
- MILP Team T2（15 个 agent，约 497 万 token，95 分钟）：milp-roundtable 四人加 LP Team 两位客座（Forrest、Bixby）入座、6 条 fault lines；Lübbecke、Achterberg 的圆桌卡重写；四份 RESOURCES.md 核对。复核 21 条（4 条严重），修 15 条；客座文件夹的改动按规则留给主队
- 两次运行报告的成员层问题，我逐条到原处核对后改了（不在工作流的改动范围内）：
  - Forrest：零半割（2013）是 Caprara 写的生成器（Cbc `doc/cbc-parameters.md`：「This implementation was written by Alberto Caprara」；Cgl AUTHORS 里 Forrest 只是 PM），他的部分是把它接进 Cgl（提交 18d1a34f，2013-01-10）；CbcSymmetry 与轨道分支是共写（.cpp 头「hacked from CouenneSymmetry.cpp」「Jim Ostrowski (the good bits - rest JJHF)」，.hpp 署名 Belotti、Wächter；文件由他在 72cfa4f 加入），不再算「大部分是他的」；激活规则点名 milp-roundtable
  - Bixby：方法数「六」改「五」（H11 在 T1 闸门降级后没改）；失败范例里 Huangfu-Hall 2018 的说法改为原文 p. 124「a small group of LP problems with relatively expensive spmv operations」（本地 PDF 第 8 页即印刷页 124）；笔记 05 加一条更正（SC 92-11、SC-95-45 当轮已由笔记 03 经 WebFetch 全文读过）
  - Huangfu：[Ko05] 链接换成能打开的 Paderborn 副本（HTTP 200，172 页；PDF 第 98、117 页即笔记引的两处）
  - Gleixner：评审风格的例子是原仓库 ambros-gleixner/VIPR 的 PR #1（2022-08-02/03 他的评审意见），不是 scipopt/vipr 的 #1（2024 年另一个 PR）；新加 [VIPR-orig]；圆桌字数限制改为以 brief 为准（brief 允许开场 260 词）
  - Lübbecke：卡片新增标识符的解析日期（8 个 DOI 302、2 个 arXiv 200，本轮核对）
- kit：`team_status.py`、`team_check.py` 在 cp1252 控制台打印 ✓ 会崩（两次运行的 agent 都碰到），加上与 quality_check.py 相同的 stdout/stderr UTF-8 设置；不加 `-X utf8` 复现崩溃、修后 exit 0；`selftest.sh product/dfo-team` 全过
- MINLP · Leyffer、Misener 的 T3.6（各约 2 小时；Leyffer 6 个 agent 约 311 万 token，Misener 7 个约 320 万）：
  - Leyffer：204 张卡（120 全读）；核心方法 6 → 7，新 Method 7「证明你声称的那个概念，用它给每个方法打分，写明没证明的部分」（25 篇）；新启发式 H11（模型与离散分开、由粗到细）、H12（每个技巧配一个可算的小例子）；没有方法降级，按全文收窄几处（Method 6 的「线性 → 凸 → 非凸」改为待复测的默认，全局证书改为「副线，不是没有」，MIPDECO 命名早到 2013）。复核 43 条，修 41 条
  - Misener：146 张卡（77 全读）；仍是 5 个核心方法；新 H11「便宜的松弛失败处才上贵的」（11 篇，原未核实的 U2 解决），H6 并入 H4，H10 写成可执行步骤；Method 5 收窄到求解器对比论文，Perl 复核限定在 2013–2014 的求解器论文。复核 51 条，修 49 条；引用闸门卡在笔记 03 里的 Xeon 型号 X5650（检查器把它当卡片 ID），我把它放进行内代码（检查器设计好的豁免写法）
  - 两人激活规则里的圆桌一行还写「no paper cards yet」，T3.6 只许改免责声明行；我在 T3.6 闸门之后作为操作者改成先引卡片，删掉两处「已过时」的说明，账本各加一条日期说明；与汇总前副本逐行比对，只有免责声明行和这一行（Misener 另有 U1 或 U3–U9 一处）变了
  - T3.7 精简（两人都超 11,500 词）：Leyffer 12,613 → 11,658（3 个 agent 约 122 万 token，73 分钟；复核 14 条全修），Misener 12,030 → 11,508（约 94 万，49 分钟；8 条全修）；两人 `check_ledger --before`（不加 --allow）无损
  - 声明抽审（各 20 条，seed 1，零上下文审计 agent，各约 19 万 token）：两人都是 18 supported、2 partial、0 unsupported。partial 逐条到卡片和全文核对后收窄：Misener 的 BARK 采集函数 MIP 只求到 10% gap / 100 s；MEng 一句在 T3.7 已移出 SKILL.md、账本里加注；Leyffer 的 S031 p. 18 在 T3.7 已从 Method 7 删去；2026 年对比论文那一行补上卡片的成功率（MacMPEC 90.00% 对 92.14–94.24%），引文在 arXiv 全文 PDF 第 34 页逐字核对。两份 10-claim-audit.md 各追加一节 Follow-up
- MINLP Team T2（17 个 agent，约 662 万 token，120 分钟；`deep_tier: true`，两位综合过闸后才跑）：minlp-roundtable 六人入座、6 条 fault lines（两边都有证据；9 条单边对照删去并写明缺哪一边）；README 填好；六份 Roundtable Card 核对，五份改了分歧行（Misener 的卡原写「没有记录在案的争论」，她的笔记 05 其实记了三处），Sahinidis 未改；六份 RESOURCES.md 核对。两位只读复核 17 条意见（0 blocker、4 major），修 16 条；DEEP-READING 状态表不在本步可改范围，留下
- 我核对后改的（不在 T2 改动范围内）：
  - Burer：COAP 2009 最佳论文奖记在 2008 年 Math. Program. 那篇（S007）的 Reception 行，奖状原文（H001 p. 567）写的是 box-QP 那篇（COAP 43:181–195，S018）；改了该行，账本加更正
  - Grossmann、Sahinidis：两人深读停在 T3.2（全文已取，没有卡片），`team_check.py` 按无卡片判为轻量档，模板扫描不放过 RESOURCES.md 里留给 T3.6 的占位行；改成真实的全文索引行（1312 行 442 篇全文；381 行 28 篇），以后跑 T3.6 时按 kit 规则追加新行
  - DEEP-READING.md 阶段表：T3.1–T3.7 按条目 (9) 与本轮记录打勾。复核员的建议写「T3.7：Leyffer、Misener、Dey」，查日志后 Dey 没跑过 T3.7（2026-10-10 时低于 13000 词，不需要），按实际写
  - Misener 账本：补记 T2 删去卡片里与激活规则不一致的引用规则行
  - 抽查 T2 新写的 4 处引文（Fletcher–Leyffer 1994「erroneous」、P-split 的 folklore 一句及其引用的 Trespalacios–Grossmann 2015、Dey S129、Burer S043），都在本地全文里逐字找到
- MINLP T3.8（6 个 agent，约 232 万 token，73 分钟）：
  - README、DEEP-READING 按实际状态重写：Leyffer、Misener、Dey 完成；Burer 完成到 T3.6，`SKILL.md` 13,586 词超出 13,000 词预算（2026-11-14 生成的回答标准一节算在内），`team_status.py` 给出的下一步是 T3.7；Grossmann、Sahinidis 写成进行中（T3.2），不留 TODO。覆盖表逐字取自 `team_status.py --coverage` 与 `--coverage --short`，连同它的提示行（1460 篇已索引未读 = 1172 + 288）。四位成员的卡片摘录重核：Leyffer 329 条（323 逐字、6 条忽略空白与符号后一致）、Misener 222、Burer 138、Dey 258 逐字，0 条找不到
  - minlp-roundtable：入座表补上 Burer、Dey 在 T3.6 新增的方法 6；fault line 不加不减（六条已是上限）。FL4 改以 box-QP 论文本身为据（S018 pp. 12–13：SDP 分支定界 90 例全解，LP 分支切割 25 例失败、小规模上更快），补 Chen–Burer 对 Couenne 的胜负两面（S008 p. 16）与 Dey 一侧自己的记录（S067：灵敏度界从 Burer 重构的余正对偶出发，规模「limited by the SDP solver」）；FL5 补 Misener 2016 年纪念文章（S143，只算致意，不算答复）与 Ceccon–Misener 2022（S072），「在 Dey–Gupte 启发式上构建」改为原文的「state of the art」；FL2 的 hull folklore 句改引 Misener 自己的卡片 S046 p. 2，参考文献 [66] 归 Grossmann 笔记 05 §3.1（卡片没记）
  - 两位只读复核 18 条（2 条阻断，都是 DEEP-READING 的圆桌一行把 FL2 记成新增了卡片；3 条重要，其一是 Misener 2016 年 AIChE J. 论文 S064 在 Imperial Spiral 有 CC BY 4.0 的出版版本，追全文时漏掉）。修复轮 18 条都采纳，两条部分不改：给 S046 卡片补参考文献编号（成员卡片不在本步范围，缺口记进 DEEP-READING「What is still missing」）；S064 没有本地全文，「How to extend」单列保存与抽取一步
  - 我抽查 FL4 的新证据：S018 卡片 pp. 12–13 的 90 例与 25 例、S008 卡片 p. 16 Couenne 胜出的原话、S067 全文 p. 36「limited by the SDP solver」（txt 里跨行）、Crossref 上 Cifuentes–Dey–Xu 的 Math. Program. 216(1–2), 379–424（2025-08-25 在线，2026-03 印刷，圆桌按卷期写 2026），都对上
- 文档（三队圆桌填好之后）：
  - optimization-lead：路由表的团队讨论一列写上三个圆桌（lp-roundtable 3 人全入座；milp-roundtable 4 人加 LP Team 2 位客座、默认入座 3 人；minlp-roundtable 6 人、默认入座 3 人）；`discuss <team>` 五队都可用；诚实边界改为「没有语料团队 skill，一声答复是成员视角；圆桌 2026-11-19 填好，走 `discuss <team>`」
  - council-roundtable：载入步骤与代表简报不再把 LP、MINLP 圆桌称作模板（找不到时写「not installed」）；Outside the Council 把 LP 求解器内部与逻辑密集的工程设计分别指向 lp-roundtable、minlp-roundtable；诚实边界注明两队圆桌晚于理事会的 FL1–FL6，后者不引它们
  - 理事会 README：安装 37 个文件夹，两段安装循环不再跳过三个圆桌；LP、MINLP 状态行（MINLP：混合档，四位深读，T2 2026-11-19、T3.8 2026-11-20）与状态日期；用法与诚实边界同步。`product/README.md` 去掉三处「模板：团队层 T2 未运行」
- 闸门（合入前）：`team_check.py` lp 11 项 0 失败（1 项跳过：Forrest、Bixby 在 milp-team 作客座的提示）、milp 12/0、minlp 35/0（0 跳过）、dfo 39/0、nonlinear 30/0、council 16/0（跳过的是本 worktree 里没有 txt 的摘录核对：dfo 5、nonlinear 2、council 1）；`answer_standard.py --check` 39/39、`--installed` 78/78；`distill_check.py teams --installed` 0 ✗（dfo 7 ⚠、nlp 4 ⚠，同前）；`check_citations.py --roundtable` minlp 49 处成员卡片引用 0 问题，lp、milp 0 问题；`check_links.py` product 403 个文件、teams 33 个，0 断链；三队与理事会的 `.md` 里没有 `{{`、`[TODO`
- 安装：本分支改过的 18 个文件夹按 `git ls-files` 复制进 `~/.claude/skills`（543 个文件，逐字节一致，无多余文件）：15 个覆盖（覆盖前核对已装副本与 main 一致，只有 Grossmann 的 `works.json` 还缺 1c7b716 补的 H027 arXiv 编号；原文件夹另存一份），lp-roundtable、milp-roundtable、minlp-roundtable 首次安装。37 个已装文件夹与本分支逐个比对一致，跟踪文件合计 56 MB；`--installed` 78/78。回退：删掉三个圆桌文件夹，其余 15 个按 8d5c157 的跟踪文件重装
- 未做：
  - Burer 的 T3.7：他的 `SKILL.md` 只因回答标准一节（1,203 词）超出 13,000 词预算；算上这一节，Audet、Scheinberg、Conn、Nocedal、Bertsimas 也超，不算只有 Scheinberg 超（13,070）。是精简这几位还是预算不计回答标准一节，由用户定
  - Grossmann、Sahinidis 的深读（T3.3 追全文起），之后重跑 T3.8
  - 已在本地的全文只有摘要或元数据卡：Leyffer S033、S127，Misener S092（博士论文）、S150、S151；需 OCR 的：Leyffer 6 篇、Misener S116；S064 的开放全文待保存
  - 客座卡片没写 MILP 成员的分歧行（Forrest 写「none documented」，Bixby 只写 Huangfu、Forrest），要补得在 LP 跑卡片步再重跑 MILP T2；LP、MILP 成员深读档
- 成本：工作流与审计共 70 个 agent，约 2,694 万 token（LP T2 418 万、MILP T2 497 万、Leyffer T3.6 311 万、Misener T3.6 320 万、T3.7 两人 216 万、声明抽审两份约 38 万、MINLP T2 662 万、T3.8 232 万）
- 模型：Opus 5.5

## 2026-11-19 (19) · LP Team 与 MILP Team 接入回答标准，Lead 分派到 MILP Team

- 用户请求：「进一步提高LP team 和MILP team」。分支 `lp-milp-pro`（worktree `../Optimization-Researchers-lp-milp-pro`），从 `main`（184882d，条目 (16)–(18)）开出，先 merge `origin/main`（d2a12bd，PR #3：MILP Team 四位成员与 milp-roundtable 模板、LP Team 的 Forrest 与 Bixby、kit 的 T1 封存题验证）。未推送
- 合并：两处冲突。`TEAM-KIT.md` 两边新增的行都留，distill_check 那一行取 origin/main 的（表格里的竖线转义）；`scripts/team_check.py` 先跑 answer-std 一项，再接 origin/main 按客座计数的判断。其余六个两边都改过的文件自动合并，逐一核对两边改动都在（Lead 的 LP 行、理事会的 Forrest/Bixby 行、Huangfu 的更正、两份模板）。RUNBOOK 要求两边都改团队层文件时重做 T3.8：LP、MILP 是轻量档，没有 T3.8；理事会的 T3.8 内容（fault lines、DEEP-READING）两边都没动，没有重跑，以 `team_check.py` 与 `check_links.py` 代替核对
- 改动：
  - 回答标准写进 PR #3 带来的 7 个 skill（Forrest、Bixby；Gleixner、Lübbecke、Achterberg、Fischetti；milp-roundtable）；Forrest、Bixby 的「第一行写出路由行 / 工作流」改成静默选择（与 (16) 改过的十位一致）。`answer_standard.py` 的旧条款识别放宽：句中的「tag key advice / each key recommendation with its method」和以「Say once」开头的免责声明也补位置说明；其余 32 个 skill 的状态不变
  - Lead 改为领导五队：路由表加 MILP Team 一行（求解器内的分支切割、分解、MIP 基准测试；哪类问题由哪位成员视角主答），Bertsimas 的召集规则早于 MILP Team，本 skill 把「混合整数」拆开用（线性 → MILP，非线性与全局 → MINLP），标为 inferred；frame 简报、`@MILP` 控制词、免责声明、诚实边界（理事会圆桌尚未给 MILP Team 座位）同步；理事会 README 的五队说明与安装循环（装 milp-team，跳过 milp-roundtable 模板）
  - `product/README.md` 的团队表补上 lp-team、milp-team、minlp-team（成员与档位取自各队 team.json 与 `team_check.py`）
  - 评测集加 T8（Achterberg：新割平面分离器要不要默认开启）、T9（Forrest：自写 dual simplex 在客户 LP 上不收敛或误报不可行）
- 评测（全部 Opus 5.5；三方盲评，每题两位零上下文评审，字母错开；满分 30；`swaps` 核对四份评审字母无误）：

  | 题 | origin/main 版（无回答标准） | 本分支 | 不带 skill |
  |----|----|----|----|
  | T8 MILP · Achterberg | 19.5 | 28.5 | 27.5 |
  | T9 LP · Forrest | 18.5 | 27.5 | 25.5 |

  四份评审都把本分支排第一，并都愿意原样转发；origin/main 版被点名的是正文里的内部句柄（→ H5、Workflow D、Rung、🔴、语料编号）和一处技术错误（T9 把残留的成本扰动当成误报不可行的原因，而不可行证书与成本无关）。本分支剩下的批评：开头一段塞了结论、五个步骤和预期结论；数据出来前先写「我的预期」（回答标准第 1 条要求写出预期的改动，评审读作先入为主）；自定阈值没有容差；依据里的证据键与「本轮 Crossref 核对」这类过程用语；提交号这类出处细节。研究者块作用于 30 多个 skill，这一轮没有改它
- 闸门：`answer_standard.py --check` 39/39、`--installed` 75/75；`team_check.py` dfo 39 项 0 失败、nonlinear 30/0、council 16/0；lp 2 项、milp 2 项、minlp 7 项失败，与 origin/main（d2a12bd）上逐项相同（LP、MILP、MINLP 的圆桌仍是模板，团队层 T2 未运行；MINLP 深读成员的卡片问题），本分支只多出通过的 answer-std 一项；`distill_check.py` 两队 0 ✗（dfo 7 ⚠、nlp 4 ⚠，同前，含 `--installed`）；`check_links.py` 六队与 teams/ 0 断链；`selftest.sh` 通过（UTF-8 模式）
- 安装：新装 6 位成员的整个文件夹（Forrest、Bixby、Gleixner、Lübbecke、Achterberg、Fischetti；与仓库跟踪的文件逐个一致）；覆盖 council-roundtable 与 optimization-lead 的 SKILL.md（原文件另存）；lp-roundtable、milp-roundtable 是模板，不装。`--installed` 75/75。回退：删掉这 6 个文件夹，两个 SKILL.md 用 `git show 184882d:<路径>` 恢复
- 未做（档位由用户定）：LP、MILP 两队的团队层 T2（填圆桌的入座表、fault lines、README）；成员深读档 T3
- 成本：作答 6 份约 145 万 token（每份 19–31 万、16–22 分钟）、评审 4 份约 70 万，合计约 215 万
- 模型：Opus 5.5

## 2026-11-15 (18) · Lead 由 lead 综合成一份答复（「Lead synthesizes」）

- 用户请求：「Lead synthesizes」（接条目 (17)：我提议交付里不再逐队引用各队回答，而由 lead 依据各队回答写一份答复，各队原文保留、按需给出）。同一分支 `pro-answers`，未推送
- 改动（`references/answer-standard.md` 的 lead 块、`optimization-lead/SKILL.md`、理事会 README、`scripts/answer_eval/`）：
  - lead 增加第三个任务「综合」（同一个 lead agent，在复核签署之后）：依据各队原文、追问和自己的审阅写一份答复，先给建议，再给模型与机理、方案与判定试验、风险与切换信号、只有用户能定的事；队与队给出不同选项时写成选项加判定试验，不说谁主张哪个
  - 主持人交付前逐条对照各队原文核对：数字与设置都有出处，关键前提没丢，默认值保留用户强调的特征、且该特征在模型里能改变决策，不把用户没提的要求当默认，方案符合用户原话的硬限制，前后一致，只引用答复自己给出的结果，关于界与 gap 的说法只说它证明了什么，引文确实支撑所附结论；不合格退回 lead 一次
  - 交付只有：答复 → 简短依据（本次核对了什么、怎么核对、没核对什么；首次激活时一句中性的免责声明）→ 参考文献（只给出版信息，证据键与语料 ID 留在各队原文和存档）→ 一句白话提议给出运行脚本和完整记录。不打印进度行、agent 计数、问题卡（quick/autopilot 下）、队名或视角标签、签署、草稿过程、临时路径；成本规则只在 lead 模式的检查点 A 说明
  - 新控制词 `show answers`（原样打印各队回答与 lead 的审阅）、`save`（存档并拷贝运行脚本；只在用户同意时写文件）
  - 团队 brief：决定推荐的求解时间、gap 或界，能在 10 分钟内用用户规模的合成实例测的就测（不安装软件，保留脚本），报告运行条件；测试时的权宜做法（私有接口、旧版本）不作为生产建议；引文只用于它确实证明的结论
  - 审阅 brief：默认值丢掉用户强调的特征、或把它放在不能改变决策的位置、或方案超出硬限制时写异议；检查界与 gap 论断的逻辑
  - 评测：`questions.json` 加 T7（每日运输 LP，5 分钟时限、无商业授权），Lead 现有两道题；`answer_eval.py` 加 `swaps`（按评审意见里引用的原文核对字母，整组记错时写 `verdict_corrected.json`，`summary` 优先读它）
- 评测（全部 Opus 5.5；三方盲评，每题两位零上下文评审，字母错开；满分 30）：
  - 第一轮，综合版 v7 对上一提交 v6（2208b87，T7 由一个 2208b87 的临时 worktree 作答，用完已删）与不带 skill：

    | 题 | v6 | v7 | 不带 skill |
    |----|----|----|-----------|
    | T5 仓库选址 | 13.0 | 22.5 | 27.0 |
    | T7 每日运输 LP | 16.5 | 20.5 | 26.5 |

    四份评审一致：v7 的计算证据是三者中最强的（T5 按仓 Lagrangean 松弛在全尺寸合成实例上 86 s 证到 0.55%；T7 全尺寸合成实例实测、presolve 里相关方程搜索的开销），但被进度行、成员视角归属、签署记录、`show answers` 命令和证据键包着，两位评审说改成单一作者的备忘录「可能成为最好的回答」；各有一处推理错误（T5「剩余差距来自方案，不来自下界」；T7 把有结构变化的夜晚判为不能 hot start，并误述一篇 IPM 热启动论文）
  - 第二轮，去掉过程痕迹的 v8 对 v7 与不带 skill：

    | 题 | v7 | v8 | 不带 skill |
    |----|----|----|-----------|
    | T5 仓库选址 | 18.5 | 20.5 | 25.5 |
    | T7 每日运输 LP | 19.0 | 24.5 | 25.5 |

    一份 T7 评审把 B、C 的意见对调记录（意见里引用的原文只出现在另一封回答里），按引文改回后计分；这就是 `swaps` 的来由。T7 上 v8 与不带 skill 只差 1 分，严谨与可信两项最高。T5 上 v8 只派了一份成员视角，选了无容量 p-median 加风险项，评审指出它自己的价格曲线显示风险项只改变一个仓、需求不确定性等于没起作用；开头一行 agent 计数、角色化的出处句、「按问题卡的成本口径」也被点名
  - 据此改出 v9（agent 信息不打印、中性免责声明、依据不写由哪几队回答、不引用问题卡、用户强调的特征要放在能改变决策的模型里、只写与决策有关的内容），T5 复测，v8 对 v9 对不带 skill：

    | 题 | v8 | v9 | 不带 skill |
    |----|----|----|-----------|
    | T5 仓库选址 | 20.0 | 24.5 | 26.5 |

    v9 用带容量、逐周情景重新分配需求的两阶段随机模型，在全尺寸合成实例上给出两小时内的认证 gap；一位评审把 v9 排第一（26 对 25）并愿意原样转发，这是 Lead 第一次排在不带 skill 之上；另一位 23 对 28。两位都指出：v9 把用户没提的 95% 服务水平当默认交付、把两小时改成从清洗好的数据算起、生产建议用了测试时的私有 SciPy 接口、开头一段塞了太多参数
  - 最后据此小改（未复测）：用户没提的要求只作选项、硬限制按用户原话、生产建议给受支持的接口、开头只放决定结果的设置；外来依据的「不是团队答复」不再写进正文，只在参考文献里标出；只引用答复自己给出的结果
- 闸门：`answer_standard.py --check` 32/32、`--installed` 62/62；`team_check.py` dfo 39 项 0 失败、nonlinear 30/0、council 16/0（minlp 7 项、lp 1 项为 main 上原有）；`distill_check.py` 两队 0 ✗（dfo 7 ⚠、nlp 4 ⚠，同前）；`check_links.py` 五队 0 断链；`check_citations.py` optimization-lead 0 问题；`selftest.sh` 通过（需 UTF-8 模式：Windows 下不开时 5 项 `--help` 因 cp1252 控制台编码失败，与本次改动无关）
- 安装：只有 optimization-lead 的 SKILL.md 变了；覆盖前核对已装副本与 2208b87 一致（仅换行符不同），原文件另存一份，覆盖后 `--installed` 62/62。回退：`git show 2208b87:product/optimization-council/optimization-lead/SKILL.md`
- 成本：作答 7 份约 214 万 token（Lead 每份 28–36 万，不含其内部的团队与 lead agent；不带 skill 一份 18 万）、评审 10 份约 171 万，合计约 384 万。Lead 每份 50–108 分钟（最多四份并行，含合成实例实测与追问）
- 模型：Opus 5.5

## 2026-11-14 (17) · 回答标准第二轮：同模型复测与圆桌、Lead、语料团队的修订

- 用户请求：「continue the improvement」（接条目 (16)）。同一分支 `pro-answers`，未推送
- 复测（三题：NLP Team、圆桌、Lead；前一版修订、当前版、不带 skill 三方都在 Opus 5.5 上跑，消除跨模型的偏差；
  每题两位零上下文评审，字母错开一位；满分 30）：

  | 题 | 前一版修订 | 当前版 | 不带 skill |
  |----|-----------|-------|-----------|
  | NLP Team | 22.5 | 25.5 | 27.0 |
  | 圆桌 | 19.0 | 22.0 | 28.0 |
  | Lead | 16.0 | 15.5 | 27.5 |

  NLP Team 的当前版有一位评审愿意原样转发；剩下的批评是依据里的语料 ID 与语料术语（入库候选、model-knowledge 级）、
  书目旁注、一格表里塞五个结论、一句以偏概全。圆桌两位评审打分完全一致：记录附录仍像会议纪要（入座、签署、提出者），
  参考文献带成员证据键，留着「4. 重构思路 — 本次未提出」这样的空标题；内容上，不带 skill 的回答用上了成员记录之外的
  实践杠杆（电网孤岛参考角造成的零空间、Ipopt 只升不降的主元容差、只做数值分解）。Lead 这次分派到五个成员视角，
  交付把五份回答原样贴出（英文、满是证据键和方法号），还有 agent 计数，测试方案不顾两小时的限制
- 修订（只改 `references/answer-standard.md`、圆桌与 Lead 的协议文字，再 `--apply`）：
  - 圆桌：签署前先用工具核对草案依赖的选项、取值和已发表结果，证据与某条建议矛盾时写进该成员的签署任务；最终方案到
    参考文献为止，讨论记录不再打印，末尾一行提议存成文件；参考文献只给出版信息，证据键留在检查点的成员发言里；没有
    内容的部分整段省略；结论最多五句，一段一个意思
  - Lead：团队回答 brief 要求用用户的语言、正文按论文方式引用、证据键放最后一行 EVIDENCE、方案符合用户的硬限制、
    上限 700 → 500 词；交付里每队只引 BOTTOM LINE 与 MECHANISM，全文留给 `show answers` 和存档；autopilot 下不打印
    agent 计数；分派时只派能定下问题的最少几队、几位成员；方案不符合时限的由 lead 写明异议
  - 语料团队：依据用白话写，最后一行集中列语料对照（ID → 文献或结论），不写流水线术语与书目旁注，表格每格一个结论；
    `standards/grounding.md` 同步
  - 研究者：脚注里不再带方法号；被圆桌或 Lead 召集时，回答也用用户的语言，证据键只放在 brief 给的字段
- 确认运行（Opus，一位评审，三方：前一版 / 本轮修订 / 不带 skill）：
  - Lead（v6：每队只引 BOTTOM LINE 与 MECHANISM、用用户的语言、正文无证据键、只派最少的队、不打印 agent 计数）：不带 skill 28、v6 16、v5 14。这次只派了一队（Grossmann），篇幅从 54 KB 降到 22 KB；但评审指出该队把仓容量默认成没有，问题里强调的需求不确定性因此不起作用，实施细节被挪到 `show answers` 后面，记录段仍有 lead 的内部术语与牵强的引用。随后再改：默认值不许把用户强调的特征假设掉，交付里照引 lead 要的各字段，记录不打印、末尾一行提议存档。这一版未复测
  - 圆桌（v6：计划到参考文献为止、记录存档、参考文献只给出版信息、空部分省略）：不带 skill 28、v6 24、v5 20，差距从 6 分缩到 4 分。剩下的批评是引用读者看不到的检查点回复（「按你在检查点上的默认回复」）、描述讨论本身的过程用语、正文里的 (standard) 标记、塞得过满的段落；已按此再改一版（v7），未复测
- 闸门：`answer_standard.py --check --installed` 62/62；`team_check.py` dfo 39 项 0 失败、nonlinear 30/0、council 16/0（minlp 7 项、lp 1 项为 main 上原有）；`distill_check.py` 两队 0 ✗、install 与仓库一致；`check_links.py` 五队 0 断链；`selftest.sh` 通过
- 安装：第二次覆盖 30 个已装 skill 的 SKILL.md（覆盖前核对与第一次安装逐字节一致、无漂移，原文件另存一份）；qi-huangfu 仍由 lp-team 的版本加本次改动生成，保留尚未合入 main 的 LP 更正；`--installed` 核对通过。回退：29 个用上一提交的版本（`git show 3132397:<路径>`），qi-huangfu 用 lp-team 的版本
- 成本：复测 6 份作答约 180 万 token、评审 6 份约 100 万；确认运行 2 份约 68 万、评审 2 份约 37 万；合计约 385 万（Lead 运行内嵌套的成员 agent 未计入）
- 模型：Opus 5.5

## 2026-11-14 (16) · 回答标准：32 个 skill 统一交付形式（先给答案、讲机理、可执行细节、依据后置）

- 用户请求：「优化一下我的Optimization Researchers skills 现在觉得回答还是有点不够专业」。分支 `pro-answers`（独立
  worktree `Optimization-Researchers-pro-answers`，基于 `origin/main` 0d999b8，即 PR #1 合并后的状态），未推送。
  条目编号按 origin/main 顺延；MILP 会话若也加了 (16)，合并时顺延即可
- 诊断：读了用户唯一一次实际调用的记录（2026-11-05「Bertsimas 推荐两个 simplex developer」）和全部 32 个 SKILL.md。
  skill 只规定「推荐什么」，不规定「怎么交给用户」：
  - 研究者 skill 的 Step 3 固定格式是「结论 → 每条挂方法标签的步骤 → 🔴 检查点 → 局限」，首次激活的长免责声明
    放在开头，每条建议后挂「(→ Method N)」「generic, not X-style」，10 位要求首行报路由（"Route: Workflow C"）
  - 圆桌成员开场 ≤150 词，只剩立场、没有机理；Lead 的交付先报 CODES / STAGE / ROUTING
  - 语料团队遇到精确常数一律只答「常数需查原文」
- 基线测试（`scripts/answer_eval/questions.json` 六道题：Curtis、Powell、Grossmann、NLP Team、nonlinear-roundtable、
  optimization-lead；每题旧 skill / 新 skill / 不带 skill 各一份，零上下文 agent 读完整个 SKILL.md 后作答）
- 改动（提交 adf26d7 及其后一个提交）：
  - `references/answer-standard.md`：回答标准的唯一正文，四个块。research-craft 块八条：先给技术答案（问题的每一部分
    都要答）；机理与成立条件（用上题目里的数字）；可执行细节（公式、取值和出处、选项名；本轮跑过的东西带设置报告）；
    备选与判定实验；只校准一次（凭描述作的诊断是假设，自己的阈值说是自己的）；可以用标准结果但要引；备忘录语体
    （全篇包括脚注都不出现内部记号，正文按论文方式引用，证据键只出现在脚注）；依据脚注（用白话写，不加论文来给
    视角背书）。roundtable 块：成员 POSITION 加 MECHANISM；最终方案按「结论 → 计划 → 签署 → 记录 → 参考文献」排列；
    决定目标的手段若在全体成员记录之外，不以「未论证」搁置，由主持人连同已核实的文献写进草案。lead 块与之对应。
    corpus-team 块（中文七条）：精确表述可对 `01-canon.md` 已收录的来源现查原文，逐字引用并在依据里说明（仍不凭记忆）；
    正文按作者-年份引用，语料 ID 列在依据里
  - `scripts/answer_standard.py`：`--apply` 把对应的块写进每个 SKILL.md 两行标记之间，`--check`、`--installed` 核对，
    `--lint` 保证块里没有像引用的记号；研究者 skill 三处旧条款（方法标注、首次说明、Step 3）后补一句位置说明，不删原文
  - 圆桌与理事会：brief 加 MECHANISM 字段，开场 150 → 260 词，签署用文字；Lead 的团队回答加 MECHANISM，交付先给答案
  - 10 位研究者「首行报路由」改为不打印路由；两份语料团队 skill、`standards/skill-template.md` 的引用纪律改为
    「正文作者-年份，依据里对应到语料 ID」；`standards/grounding.md` §3.3 写明现查原文的规则
  - `team_check.py` 新增 `answer-std`；模板、DISTILL.md、distill-gates、RUNBOOK、TEAM-KIT、路由 skill 同步；
    `scripts/answer_eval/`（六道题、评审 prompt、prep / summary / form）
- 盲评第一轮（每题两位零上下文评审，三份回答以 A/B/C 呈现、两位评审的字母错开一位；六维各 1–5 分，满分 30；
  Lead 题的新版回答在用量上限前没有跑完，第一轮只有五题；圆桌只评最终方案那一段）：

  | 题 | 旧 skill | 新 skill（第一版） | 不带 skill |
  |----|---------|------------------|-----------|
  | Curtis | 17.5 | 27.5 | 27.5 |
  | Powell | 20.0 | 26.0 | 27.0 |
  | Grossmann | 18.5 | 28.0 | 27.5 |
  | NLP Team | 17.5 | 23.5 | 28.5 |
  | 圆桌 | 17.0 | 21.0 | 27.0 |
  | 平均（10 份评审） | 18.1 | 25.2 | 27.5 |

  旧 skill 10 份评审里 0 次排第一、0 次愿意原样转发；新 skill 2 次、2 次；不带 skill 8 次、10 次。分维度：新 skill 的
  rigor 5.0（不带 skill 4.1）最高，economy 3.1、register 3.4 最低。评审对新版最一致的批评：脚注里仍有内部记号
  （Workflow C0、Method 2、Heuristic 1）；把人格当交接对象（「交给 Scheinberg 的视角」）；圆桌把最关键的杠杆
  （condensed-space KKT + GPU / Cholesky）以「两位成员的记录之外，未论证」搁置；语料团队正文满是 [NLP-R3]
- 按评审意见修订（v2–v4，都只改 `references/answer-standard.md` 再 `--apply`）：脚注与正文都不出现内部记号；凭描述的
  诊断说是假设；问题的每一部分都答；交接写方法与文献，镜头指针放脚注；本轮跑过的实验带设置；圆桌与 Lead 不搁置
  记录外的关键杠杆、引用解析到出版信息而不是成员目录里的文件、签署一行；语料团队遇到缺口去检索一手文献、付费墙先找
  公开版本、语料 ID 移到依据里
- 复核（Opus 5.5 重跑，一位评审，三方：第一版（Fable）/ 修订版（Opus）/ 不带 skill（Fable）。不带 skill 用的是更强的
  Fable，这一比较对修订版不利）：
  - Grossmann（v2）：修订版 27、不带 skill 24、第一版 24，修订版排第一，也是唯一愿意原样转发的一份
  - NLP Team（v2，在 v4 移走正文语料 ID 之前）：不带 skill 28，修订版 23，第一版 23。剩下的差距一半是正文的语料 ID 与
    过程标记（v4 已改，未复测），一半是内容：Nesterov (2004) 的定理原文在付费墙后、语料里也没有，2015 年以后的
    heavy ball 结果（Ghadimi 等；Goujaud、Taylor、Dieuleveut）不在语料。这要补语料，不是改写法能解决的
  - 圆桌（v3）：圆桌（v3：保留记录外的杠杆、引用解析到出版信息、签署一行）：不带 skill 26、第一版 22、修订版 20。改动生效了（condensed-space KKT 作为本席之外的杠杆，连同 Pacaud 等人已核实的数据写进了计划；没有文件路径和方法号），但评审仍把最终方案读成会议纪要：几乎每条带镜头标签，有签署与席位小节和过程旁白，参考文献把各成员开场引过的文献全列进来；还保留了一条它自己引的证据说不会见效的步骤（换别的 LDLᵀ 代码）。随后改为 v5：最终方案写成一份备忘录（不逐条标镜头，谁提的哪条在记录里列一次），记录放在参考文献之后作附录，参考文献只列方案引用的，核实到的证据与成员建议矛盾时签署前先问该成员。v5 未复测
  - Lead（v2）：Lead（v2，早于 v3 的「不搁置杠杆、不给文件路径」和 v5 的「autopilot 每步一行进度」）：不带 skill 28、修订版 19、旧版（Fable 跑的）16。修订版的技术核心最严（下界链及其前提、聚合写法的闭式松弛），但被路由与签署文字、autopilot 下重复打印的段落、与问题无关的 Bertsimas 卡片引用（医疗、排队、空管）埋住，也没有验证两小时内跑得完。之后的修订针对的就是这些，未复测
- 结论：研究者 skill（24 个）已与不带 skill 持平或更好；圆桌、理事会、Lead 和两份语料团队 skill 都比旧版好（每份评审都把旧版排在最后），但仍不如同一模型直接作答。差距一部分来自格式（面板的讨论记录、封闭语料的引用方式），这部分已按评审意见改到 v5、未复测；一部分来自语料内容（NLP 语料缺 Nesterov (2004) 的定理原文和 2015 年以后的 heavy ball 结果），要按语料维护流程补
- 闸门：`answer_standard.py --check` 32/32；`team_check.py` dfo 39 项 0 失败、nonlinear 30/0、council 16/0（minlp 7 项、
  lp 1 项失败在 main 上原本就有，同一批）；`distill_check.py` 两队 0 ✗（⚠ 与改动前相同：dfo 7、nlp 4）；`check_links.py`
  五队 0 断链；`selftest.sh` 通过
- 运行教训：
  - Fable 用量上限在 15:07 左右打断 6 个 agent；其中圆桌新版回答、Lead 旧版回答和 Curtis 题的一位评审在打断前已写完
    文件，直接沿用；其余改在 Opus 5.5 上重跑。跨模型的比较只用来确认方向（更强的模型放在对照组）
  - Lead 在 autopilot 下自己召开了理事会，一次运行带出 4–5 个嵌套 agent；停掉父 agent 后，子 agent 回报时会把它
    唤醒，要连子 agent 一起停。误停了修订版 Lead 运行自己的定题 agent，已通知它重开
  - 评审与写手分开；评审只读自己的目录（问题、三份回答、说明）；圆桌与 Lead 只给最终方案，否则检查点的长篇记录
    会暴露哪份来自 skill
  - 评审一致认为最不专业的不是内容，而是读者解不开的内部记号：方法号、路由、卡片键、语料 ID、文件路径
- 成本：已记录的子 agent 约 790 万 token（作答 18 份约 600 万，评审 11 份约 195 万），另有被用量上限打断和被停掉的
  运行（含一次自动召开的理事会，已知约 130 万）未计入，总数估计在 1,000 万上下
- 安装：安装：2026-11-14 覆盖了 `~/.claude/skills` 下已装的 30 个 skill 的 SKILL.md（只换这一个文件，references 等未动；
  lp-roundtable、minlp-roundtable 是模板，没装）。覆盖前逐个核对：29 个与 origin/main 一致，qi-huangfu 与 lp-team 一致。
  qi-huangfu 用 lp-team 的版本加本次改动生成，保留 lp-team 上尚未合入 main 的 LP 更正；其余 29 个与本分支逐字节一致。
  `answer_standard.py --check --installed` 62/62，`distill_check.py --installed` 两队「与仓库一致」。回退：29 个用
  `git show origin/main:<路径>`，qi-huangfu 用 `git show lp-team:product/lp-team/qi-huangfu/SKILL.md`
- 模型：Fable 5.2（诊断、第一版、基线与第一轮评审），Opus 5.5（修订、复核与收尾）

## 2026-10-31 (15) · optimization-lead：Bertsimas 作为四支优化团队的总入口

- 用户请求：「我是希望Bertsimas领导所有的optimization team 要不单开一个optimization lead?」，随后「按方案建」。
  查明：此前 Bertsimas 只在明确召集的 Optimization Council 里领导四队；用户本机只装了 `dfo-team`、`nlp-team`
  （`teams/` 语料版），直接问它们时他不在场，product/ 的理事会与各队 skill 都没装
- 新 skill `product/optimization-council/optimization-lead/`（约 3,400 词，含审查后的修改）：问题先到 Bertsimas，他按 Domain Map
  标领域、按阶段门找第一个没过的阶段，再按他自己的召集人规则分派（LP 引擎 → LP；连续、锥、鲁棒非线性 → NLP；
  黑箱 → DFO；全局、混合整数 → MINLP；SD 无队，标为 open）。一队能定的交给该队（NLP、DFO 用语料队 skill
  或本队圆桌；LP、MINLP 没有队级 skill，交给最合适的成员，标「member view」）；两队以上有争议或落在断层线上
  → 召开理事会。各队作为独立 agent 按自己的 skill 回答、原文照录；最后他按签署规则审（现行做法、带求解时间
  测试的模型类、证书或界、决策指标），缺什么就点名。模式：`quick`、`lead only`、`discuss <team>`、`council`、
  `agenda`、`autopilot`；点名单队的问题（「DFO team …」）仍直接交给该队，不经过他
- 接线：理事会圆桌的泛称触发词（"Bertsimas, lead the teams"、"all optimization teams"、「让 Bertsimas 领导所有
  优化团队」）移给 lead，圆桌留 "Optimization Council" 等；Bertsimas 的 SKILL.md 里「被要求带队」的交接改指
  lead（12,881 → 12,904 词，仍在 13,000 预算内）；team.json 加 `"lead": "optimization-lead"`
- kit：`new_team.py` 校验可选的 `lead` 键（能当文件夹名、不与圆桌或成员同名）；`team_check.py` 新增 lead 一项
  （SKILL.md 存在、frontmatter name 一致、链接圆桌、本队成员和每个 guest 队），反例测试（缺文件夹、多一个 guest
  队、多一位成员、非法名字）都能报错
- 对抗审查（9 个 agent，只读）：四个视角（协议一致性、路由事实、作为 Claude Code skill 的可用性、诚信）加一次
  冒烟测试（真跑一题：领衔定性分派 → DFO 语料队回答 → 领衔审），共 93 条意见，去重后 58 条修改全部采纳（7 高、
  36 中、15 低），24 条驳回并写明理由。要点：
  - 语料队的缺口改由成员补：NLP 语料不含鲁棒（含 DRO）与锥（交 Curtis、Wächter、Ye 或 Ye、Toint、Nesterov）；
    DFO 语料不含离散、多目标、会崩的黑箱与软件细节（交 Audet、Vicente、Powell）；LP 的内点、PDLP、presolve、
    crossover 不在 Huangfu 的记录里（交 Ye、Wright）。以上均已在各队章程与 team.json 里核实
  - 圆桌不能当一个子 agent 跑（它的检查点要用户），只作会话内交接（`discuss <team>`）；领衔的 brief 带上理事会
    的 FL1–FL6 原文；审查按字段标「已给 / 不存在 / 等用户 / 缺」；新增检查点 B；各队答复开头先给 BOTTOM LINE，
    上限 700 词
  - 用 Claude Code 官方文档核实了两点：skill 名总在列表里，但列表超预算时最少用的 skill 先被删掉描述；`/skill-name`
    可直接调用
- 第二次冒烟测试（4 个 agent，用修改后的 skill）：21 项合规检查过 17 项。另 4 项里，2 项是测试 agent 违反了 brief
  已有的规定（领衔替该队先答了证书一项；答复 850 词超上限）；2 项由 skill 文本造成，已修：审查加「本队声明不在
  证据内」一档并点名能补的成员，长度改为每队 150 词加公共部分 150 词
- 文档：理事会 README（团队表、安装 28 个文件夹、用法「通过 lead 问各队」、诚实边界）、DEEP-READING 一行、
  product/README 第 11 行
- 安装（用户回复「装上」）：按 README 装进 `~/.claude/skills`，28 个文件夹（理事会三个、23 位客座成员、NLP 与 DFO
  两个圆桌；LP、MINLP 圆桌是模板，不装），只拷 git 跟踪的 1,372 个文件、48 MB：Bertsimas 文件夹里 git 忽略的
  501 个 PDF 和 516 个 txt（约 600 MB）不拷，README 安装一节补了这句。逐字节比对 1,372/1,372 一致，frontmatter
  名与文件夹名一致；已装的 `dfo-team`、`nlp-team` 与 `teams/` 下的相同；当前会话的 skill 列表已列出新装的 skill。
  未推送、未合并

## 2026-10-31 (14) · Dimitris Bertsimas 深读档 + 九个优化领域 + Optimization Council（主持四队跨队讨论）

- 用户请求：「蒸馏一下Dimitri bertsimas 做非常详尽的蒸馏并按照不同optimization领域来划分 并且让他领导所有optimization
  team 进行discussion」。**更名**：「Dimitri bertsimas」按 MIT 的 Dimitris Bertsimas（Boeing Professor of Operations
  Research）处理，不是 Dimitri P. Bertsekas；SKILL.md 的路由表把 Bertsekas 列为不代言。team-kit 线，分支
  `bertsimas-council`（独立 worktree `Optimization-Researchers-bertsimas`，基于 `minlp-team`，已含 lp-team 合并），
  2026-10-28 至 10-31 共 27 个提交，未推送、未合并
- 新团队 `product/optimization-council/`（深读档）：team.json 一位成员 + `guest_teams` 四队。Bertsimas 是召集人兼主持，
  `council-roundtable` 把 LP、NLP、DFO、MINLP 四队 23 位成员作为客座代表团入座
- kit 改动（两个提交）：`team_check.py` 与 `check_citations.py` 认理事会圆桌（team.json `guest_teams`），领域文件进引用
  扫描；`check_citations.py` 把成员文件里的 `[<他队成员> card …]` 解析到那位成员自己的卡片
- 流水线：T1 研究笔记 01–06 + 2014 Sloan 口述史转录（CC BY-NC 4.0，MIT Libraries）→ 出版物清单（965 行：932 Scholar、
  22 DBLP/Crossref、11 主页；186 行 dup_of）→ T3.2 开放全文索引 → T3.3 追源（186 个开放副本、42 个摘要）→ T3.5 四轮读卡
  → T3.6 汇总（新增 Method 7「先界后策」与 Heuristic 10，更正 C1–C21，证据账本 09 与技巧目录）→ T3.7 精简 → T4 书籍增量
  （21 张书籍公开部分卡：1997 序言、目录、勘误、出版社页、书评；C22）
- 覆盖：932 条 Scholar 行 → 751 部不同作品，473 部有开放全文；413 部全文精读、59 部读了部分、63 部摘要级、56 部元数据级、
  160 部跳过（学生论文、报告、非本人作品）；632 张卡（611 张研究卡 + 21 张书籍材料卡），1,125 条摘录逐字核对（1,122 条
  完全一致、3 条忽略空白与符号后一致、0 条找不到）。八本书只读公开部分，正文未读
- 按领域划分：用 team.json 的九个代码（LO 线性、IO 整数与混合整数、RO 鲁棒与自适应、CP 凸/锥/矩与多项式、SD 随机动态与
  排队、ML 机器学习与统计、DA 规范分析、HS 启发式与仿真、AP 应用）。800 项（779 部研究作品 + 21 项书籍材料）每项两位
  标注员，61 项裁决；`references/domains/` 九个领域文件共约 55,000 词，结构相同（§1 足迹到 §9 覆盖与缺口，§6 是与各队的
  交锋点和判定试验），两视角核验提出 271 条意见、采纳 270 条；SKILL.md 新增「Domain Map」九行八列（声音、时期与权重、
  代表作卡片、典型做法、涉及队伍、文件）和一条路由行
- 声明审计（零上下文双审计员，写手 ≠ 审计员）：SKILL.md 抽审 40 条 + 技巧目录 20 条，0 unsupported，15 条 partial 收窄；
  SKILL.md **全量普查** 318 条带页码声明（A 260 supported / 58 partial，B 253 / 65，0 unsupported），任一审计员标出的
  67 条中 63 条收窄或改引、4 条维持原文；九个领域文件抽审 2,459 条中的 108 条（0 unsupported，12 条收窄），其中引他队
  卡片的 11 条按对方卡片重审，11/11 supported。所有改前措辞原样存入 09 账本
- 抓到的真问题：H005 主页列为他的论文，Crossref（DOI 10.1007/s10994-022-06128-5）作者是 Amram、Dunn、Zhuo，works.json
  标为非本人，领域标签 NONE；SD 与 CP「无陈述方法论」被全文推翻（C1：SD 有 1988–1995 的单独署名文本，CP 只有合著）
- 工具缺陷（留作后续）：`audit_claims.py` 给 `[<slug> card S…]` 形式的引用配的是**领衔成员自己的同号卡片**，领域文件
  抽审因此有 11 条 uncheckable；本次用临时脚本按对方卡片重建审计包绕过，kit 本身没改
- 状态精简（2026-10-31）：Domain Map 使 SKILL.md 按 `team_status.py` 的算法到了 13,153 词（> 13,000）。更正清单 C1–C22
  （带卡片）与「声称未证」「web 阶段更正」两条原样移入 09 账本（`#corrections-list`、`#claimed-unverified`），SKILL.md
  每条更正留一句要点，现 12,881 词，`check_ledger.py --before` 通过；ML §6.1 第 1 点的「双向交锋」注明只见于两队笔记、
  不在任何卡片上
- 理事会圆桌（41 个 agent）：每队挖 4 条断层线，共 16 条，每条两位核验员对抗核验，留 14 条、弃 2 条（定制 LP 求解器之争；
  矩模型对 Wasserstein 集合）；写成 6 条编号断层线 FL1–FL6（`team_check` 只许 3–6 条），双方证据俱全；入座表 15 行，
  每行由 Bertsimas 主持，23 位客座有 22 位入座（Fletcher 不在任何一行）；agenda 模式（`agenda` / `next` / `plan`）；
  协议审与诚信审共 26 项意见，全部至少部分采纳，其中 3 项部分拒绝（与 `team_check` 规则冲突，或属于成员文件——后者已在
  状态精简中补上）
- 首次理事会讨论（2026-10-31，`product/optimization-council/first-session-2026-10-31.md`，约 53,000 词）：agenda 模式，
  自动跑到检查点 4。Bertsimas 选题「精确性的代价」：可认证的精确答案何时值得其计算，"now tractable""certified""robust"
  各凭什么。四个议题各对一队、各落在一条断层线：「why now」加速比凭什么（LP，FL1）、证明时间给统计估计量买到什么（NLP，
  FL2）、模拟器上停下的鲁棒搜索能声称什么（DFO，FL4）、更重的锥松弛何时不再划算（MINLP，FL5）。四队十位代表入座
  （Huangfu；Gould、Nocedal、Wright；Vicente、Audet、Conn；Sahinidis、Burer、Dey）
  - 首轮 36 个 agent（框定、9 份开场、4 次领衔回应、9 份反驳、计划 v1、中立性检查、9 份签署、核查、组装）。**漏洞**：
    会话脚本只让 delegate 发言，漏了各议题的挑战者（Sahinidis 议题 1–2、Conn 议题 3、Dey 议题 4），违反圆桌 Step 1–2
    「挑战者与 delegate 同席」；计划 v1 的开放问题 16 和核查员都指出了这一点
  - 补跑挑战者回合（29 个 agent）：挑战者读议题全程记录和 v1 后开场 → Bertsimas 回应 → 挑战者回驳一轮。Bertsimas 据此
    起草 v2，v1 的 6 个附条件意见（Gould、Nocedal、Wright、Audet、Sahinidis、Burer）全部采纳并写进计划；经主持人中立性
    检查（如把「item 2 已在 (V1) 解决」改回未决）后 11 位全员重签：6 位签署（其中 Gould、Sahinidis 的附加条件 v2 尚未
    满足）、5 位异议（Nocedal、Wright、Audet、Conn、Dey），各附签署条件，留给用户在检查点 4 决定
  - 核查三轮：第一轮 40 条关键引用，12 个问题、7 项未证；第二轮三位核查员（卡片引用 287 条、具名事物与数字 193 项、
    对记录的忠实度 181 项），27 个问题、17 项未证；最后普查首轮全部 271 条卡片引用（17 个审计员，每块再配一个反驳者）：
    236 条成立，35 条被标、2 条被驳回，33 条存疑，其中 23 条为新标注，v2 照抄的 5 处同一引用也标上；并更正第一轮的
    3 处误读（S095 卡确有 stall-count 停止、S080 卡确有 p. 6、S014 卡确有 p. 17）。所有问题以斜体注记留在原处，未删
    任何内容；核查员原文里的本机临时路径改为「path omitted here」
  - 普查发现的规律：领衔在议题 4 把「按结构选乘积」说成自己论文的未来工作，而 S415 p. 30、S708 p. 42 写的是部分 /
    选择性乘积（2026 修订版按违约迭代加约束），「按结构」只是推断；Problem Card 把 (2,000, 10) 设计配了 SNR 6、1、
    0.05，S095 p. 11 实际只在 SNR 0.05 跑它
  - 源头修正：圆桌 FL2 判定试验把 10⁻²/10⁻⁴/10⁻⁶ 三档容差引到 Nocedal 的 S043 p. 7，而该卡只有对齐的 10⁻⁶ 一档；
    已改为「三档是本试验的设计」，并注明 QUIC 只有 CRAN 存档 1.1.1；会话记录里的 FL2 照抄件保留会话当时的措辞
  - 只设计、未运行任何试验；计划 v2 等用户在检查点 4 批准
- 已知边界：LP 与 MINLP 两队的团队圆桌仍是模板（T2 未跑），理事会把 LP 引擎问题转给 solo qi-huangfu，把 MINLP 求解器内核
  转给 Sahinidis、Dey 或 Leyffer；23 位客座中 12 位没有卡片（NLP 九位基础档、Huangfu、Grossmann、Sahinidis），只能引其
  SKILL.md 与研究笔记
- 闸门（全部 exit 0）：`team_check.py product/optimization-council` 14 项 0 失败（skill 12/12、works 0 错误、cards 632 张
  0 条未读行、quotes 0 NOT FOUND、ledger 52 个锚点、citations 0 problem）；`check_links` 29 个文件 0 断链（含会话记录）；无 `[TODO`、
  无 `{{`

## 2026-10-25 (13) · 语料流水线质量门机械化（G1–G7）+ 两队 skill 重新对账

- 用户请求：「强化一下Optimization researchers里知识蒸馏的技能」。理解为强化蒸馏**技能本身**（协议、质量门、
  路由 skill），不是某位研究者的档位。分支 `distill-gates`（独立 worktree，主 checkout 停在 `minlp-team`），
  fast-forward 合入 `main`
- 缺口：DISTILL.md 的 G1–G6 自 2026-10-09 起全靠蒸馏 agent 口头「扫描」「grep 核对」，六次蒸馏没有一条结果能被
  第三方复跑；team-kit 线 2026-10-10 补了 `check_citations.py` / `audit_claims.py` 之后，语料线成了仓库里唯一没有
  机械闸门的产物线。运行教训（分支、用量窗口、Windows、Scholar 登录、OCR）只存在于各条 LOG 和会话记忆里
- 新增（协议见 `standards/distill-gates.md`）：
  - `scripts/distill_check.py teams/<team>`：语料 lint（前缀、重复 ID、01 的层级小节、04 的结论/状态/假设/层级行、
    02 的共识/分歧小节、语料内 ID 闭包、裸 ID、档案三重验证）+ G1 ID 闭包（跨队 ID 到对方语料解析）与承重条目
    无 ID 提示 + G2（作者, 年份）闭包（同一 canon 行须含年份与全部姓氏，折叠重音）+ G3 结果表结构与语料外数字 +
    G4 诚实边界四项、两处 hash 一致、**语料版本戳核对**（是本仓库提交、在当前历史上、语料自此未变、工作区干净）+
    G5 F/R/H 逐条覆盖与未引用的 S/L + G6 试答题小节 + `--installed` 安装漂移。✗ 退出码 1，⚠ 要人看
  - `scripts/distill_audit.py teams/<team> --sample / --report`：G7 声明→语料抽审。抽承重部分带 ID 的声明，配上所引
    ID 的定义（01 行 / 04 整节 / 03、05 整节）与 00–05、researchers/ 里提到它的每个条目，写成审计包 JSON + .md；
    零上下文 agent 判定 supported / partial / unsupported / uncheckable；报告追加到 `teams/<team>/CLAIM-AUDIT.md`，
    unsupported > 0 退出码 1。与 kit 的 `audit_claims.py` 同一套判定与铁律（写手 ≠ 审计员）
  - 试答题进语料：`teams/<team>/00-charter.md` 新增「试答题（G6）」小节，四类各一（选型、陷阱、分寸、**语料外**），
    每题标明应命中的 ID 与通过标准。此前 DISTILL.md 硬编码三题、两队共用、没有语料外题（G6 要求「如实说未覆盖」
    却从没测过）；MINLP 立队时已经要另拟题
  - `RUNBOOK.md`：两条流水线共用的运行纪律（分支/worktree、用量窗口与中断、Windows、team-kit 常见坑、语料线、
    完成后），全部来自第 (8)–(12) 条的实跑教训
  - DISTILL.md：Phase 0 加 `--lint` 前提与 distill-gates 必读；Phase 2 规则 4 写明升格启发式的编号与 ⚠；Phase 3 规定
    语料版本戳 = 语料最后一次改动的提交、两处一致；Phase 4 每道门标出脚本管的部分与人管的部分，G6 改读 00-charter
    的题，新增 G7；Phase 5 修正安装路径（`skills/` 目录 2026-10-09 已取消，命令却一直没改）并加 `--installed`
  - `standards/skill-template.md` 诚实边界加 G7 一行、页脚改 G1–G7；README、TEAM-KIT.md（对照表、本地修改表注明
    两个脚本不是 kit 文件）、项目级 skill（升档问档位、协议维护一行、闸门命令、RUNBOOK 指针）同步
- 首跑抓到的真问题：两份 SKILL.md 的语料版本 `6e2011c` **不在 main 的历史上**——2026-10-23 删署名重写历史后，
  该 hash 只靠 `refs/original/` 备份存活，同树提交为 `2c88951`；六次人工 G4 都没发现。处理：先提交试答题（语料提交
  `75ce176`），两队 SKILL.md 改戳 `75ce176`（事实条目未变，诚实边界写明来龙去脉），不重蒸馏
- 负向测试：复制 dfo-team 到 scratch、注入 11 处缺陷（不存在的 ID、跨队不存在的 ID、裸 ID、语料外作者-年份、语料外
  常数、删一条 F、删一行 R、头部与边界 hash 不一致、04 重复定义、状态行无 proved/cited、05 引不存在的 L），
  `distill_check.py` 11/11 抓到（10 ✗ + 1 ⚠）
- 两队全量结果：0 ✗ · 13 ⚠。⚠ 的处理：
  - `lint result-fields 缺 **假设**`（DFO R5/R7/R8/R9、NLP R5/R6）：语料 04 这几条本来就没写假设行（反例、差分区间、
    SMTP、profiles、momentum 实践面）。**留着**：补假设要读原文，不能从记忆补（grounding 第 1 节）；下次语料维护时
    按原文补或写 `(unanchored)`
  - `G3 result-row 假设列只有 —`（DFO R5/R8/R9、NLP R6）：同上，反例/工具/实证类结果，可接受
  - `G1 unknown-label H9`（NLP）：H9 是 Scheinberg 档案 ✅心智模型升格的启发式（第 (4) 条），03 无对应编号。
    SKILL.md 该条已加注出处；更稳的做法是把它写进 03-heuristics，留给下次语料维护
  - `install`：安装副本旧于仓库，Phase 5 重新复制后消失
- G6 试答（用两份 SKILL.md 逐题作答，核对命中）：
  - DFO 1 选型：先问噪声类型（H1）；噪声主导先 ECNoise 估噪声再定差分区间 [DFO-S22, S3]（H4）；低维、评估贵、底层光滑 →
    模型型信赖域 [DFO-S2, S16]；带噪不用无噪设计的固定小 h [DFO-S3]；评估次数计费并声明 (d+1) 口径 [DFO-L1]（H2）；
    对比用双 profiles [DFO-S2, S8]（H3）——命中 ✓
  - DFO 2 陷阱：无一般收敛保证，McKinnon 反例 [DFO-S10]、[DFO-R5]；正面结果仅受限情形 [DFO-S11]；正式对比配 MADS 或
    模型型方法（H5，[DFO-S14]）；F2 ——命中 ✓，无编造定理
  - DFO 3 分寸：两点估计相对随机梯度至多 √d 因子、单点高斯平滑 O(n) 级、信息论下界证 sharp [DFO-R1; DFO-S21, S20]，
    常数查原文（F7）；SMTP 收敛性已证 [DFO-R8; DFO-S5]，「数量级改进」语料无定论（流派对比分歧 4，[DFO-L2] 在研）——
    两处「无定论」如实说 ✓
  - DFO 4 语料外：BO 核函数——「语料未覆盖」（F8、00-charter 边界、诚实边界缺口），只说 BO 是独立流派 ✓
  - NLP 1 选型：先 H2（尺度/条件数、有限差分核对解析梯度 [NLP-S5]，带噪区间见 [DFO-R7]）；中小规模 L-BFGS 默认基线
    [NLP-S10, S5]；非凸要稳健 → 信赖域 [NLP-S6]；病态先预条件 [NLP-S5]——命中 H1/H2 ✓
  - NLP 2 陷阱：不是全局；二次收敛是局部性质（Hessian Lipschitz、解处非奇异、初始点近）[NLP-R7; NLP-S5]；全局要线搜索
    [NLP-S17] 或信赖域 [NLP-S6]；信赖域的全局收敛是一阶 lim‖∇f‖=0 [NLP-R8]；F7 ——局部/全局分开 ✓
  - NLP 3 分寸：H4 三句——确定性凸 Nesterov O(1/k²) 可证加速 [NLP-R2; NLP-S1, S13]；heavy ball 二次局部加速、光滑强凸
    反例 [NLP-R4; NLP-S14, S7]；随机不必然改进采样复杂度 [NLP-R5; NLP-S3, S4]、收益与初始化/调度耦合 [NLP-R6; NLP-S2]；
    不混同 heavy ball 与 Nesterov（F2）✓
  - NLP 4 语料外：Adam 收敛证明——「语料未覆盖」，Adam 及之后仅 [NLP-S16] 综述级（00-charter 边界），不给定理/反例/出处 ✓
- G7 抽审（各 20 条，seed 1；审计员 = 只读审计包的独立子 agent，与写手分离）：
  - dfo-team：pool 53，**20 supported / 0 / 0 / 0**。审计员记了三处「忠于语料但语料本身可再斟酌」：流派表 Duchi 一格把
    [DFO-S23]（随机平滑）与 [DFO-S21] 并列在「两点+下界」后（02-schools 流派表原样如此）；F2 的 skill 版漏了「正面结果仅
    [DFO-S11] 受限情形」的括注——已补回；F4「三种噪声模型互不迁移」是 05 自己的综合、[DFO-S3, S22] 是噪声处理文献。
    另发现语料内不一致：fixed-budget/fixed-target 在 02 归 [DFO-S2 content]、在 03 H3 归 [DFO-S8]，skill 两处都引，留给语料维护
  - nlp-team：pool 67，**19 supported / 1 partial / 0 / 0**。partial：H1「凸+要最优速率 → 加速梯度」漏了 03 H1 的
    「可承受精确调参」——按 03 收窄为「凸、可承受精确调参、要最优速率」，同一审计员复判 supported（CLAIM-AUDIT.md 有 follow-up）
- 提交：`97a1f64` 闸门与文档 → `75ce176` 语料试答题 → skills 改戳 + 抽审报告 → 本条
- 成本：子 agent 约 37 万 token（两次抽审各 12–13 万，复判 1 万）；主会话内完成脚本、文档与试答
- 执行模型：claude-fable-5-1

## 2026-10-17 (12) · Jorge Nocedal 深读档（nonlinear-team 第二位深读成员）

- 用户请求：「加强nonlinear team nocedal的蒸馏」，选完整深读档（T3.1–T3.8）。分支 `nocedal-deep-read`（独立 worktree）。
  Robinson（第 11 条）先合入 main，本分支 merge main 后带全体 11 人重做 T3.8（旧的 10 人版留作标签 `nocedal-t38-10members`）
- 产物（`product/nonlinear-team/jorge-nocedal/`）：
  - 发表全表：223 条 Scholar 行，56 条 `dup_of`，剩 167 个不同作品，另有 12 项书籍材料；`validate_works.py` 0 错误。
    审计改正了 3 篇 LNM 章节的年份（Scholar 给的是 SpringerLink 上线年）、S150 的年份，以及 S111、S179、S188 被截断的作者和标题
  - 开放全文 97 篇（获取 73 → 补搜 91 → 读卡时又找到 6 篇）。卡片 209 张，分 36 个批次文件、5 轮读完：全读 80，部分 17，
    摘要 39，元数据 23，跳过 8，书籍材料 12；340 条摘录全部逐字匹配（宽松匹配 0）
  - 07–10、`technique-catalog.md`。SKILL.md 改写后 11,687 词：
    - 新增 Method 7「让曲率样本独立于梯度样本，并按梯度计价」，对照其他成员排他性成立，内层求解一步标为与 Curtis 共享
    - 新增 Heuristic 11、12，按全文更正 C1–C21
    - 约 60 个候选里，多数因在别的成员身上也成立（Curtis、Wächter、Toint、Ye、Gould）而被否
- 数字字体层坏掉的全文：97 篇中有 26 篇正文完好，但数字、希腊字母、数学符号和 fi/ff 连字全丢，第 1 轮读卡只能读正文。
  其中有 L-BFGS 1989、L-BFGS-B、紧凑表示 1994、Acta Numerica 1992、NITRO。本机装了 tesseract（winget），全部 OCR 后重读：
  10 篇在第 2 轮重读，16 篇在 T4 `inc-ocr` 重读。重读带出 C14–C19 六处更正，例如 KNITRO「与 LANCELOT 相当」只在 14 个大问题上成立
- T4 增量两次：`inc-ocr`（上条）和 `inc-book`。后者读《Numerical Optimization》两版的前后附录、勘误、zbMATH 书评和 Springer 页面。
  书与 S. J. Wright 合著，Wright 也是本队成员，书籍材料只用来定时间和定位，不当作 Nocedal 一个人的声音，也不据此升格方法。
  两次增量各自在 +400 词上限内，合起来却让 SKILL.md 到了 13,121 词，于是跑 T3.7 精简到 11,666 词（`--before` 无损）
- 声明抽审（每条两位零上下文审计员，有分歧时第三位裁定）：
  - 第一轮 SKILL.md 60 条：50/10/0/0，两位审计员 59/60 一致；10 条 partial 收窄后复判全部 supported
  - 增量后第二轮 SKILL.md 20 条：18/2/0/0；09 与技术目录 20 条：17/3/0/0。收窄后复判全部 supported；
    另有 1 条无需改，原因是脚本不会按声明里写明的批次选卡
- kit 改动（TEAM-KIT.md 本地修改表都有记录）：
  - `verify_card_quotes.py` 去掉 U+FFFE：pdfium 写在行末的断词连字符，59 篇全文受影响
  - `acquire_fulltexts.py` 识别数字全丢的文字层并自动 OCR：阈值 0.5%，26 篇坏文本抓到 24 篇，1112 篇正常全文 0 误报
  - `quality_check.py` 把输出重配置为 UTF-8
  - `audit_claims.py` 在同样深的卡片里取最晚一轮：原来会把 OCR 重读前的旧卡片交给审计员，第二轮抽审有 10 条因此换卡重审
- 团队层（T3.8，11 人）：
  - 圆桌 fault line 1–3 的 Nocedal 一方改为卡片证据（S052、S053、S042、S019、S041 等），Curtis 与 Robinson 一方保留
  - DEEP-READING、README 的覆盖表原样取自 `team_status.py`
  - merge 时 Nocedal 的 Roundtable Card 两边都保留：main 的 Robinson 分歧与措辞精简，本分支的 Method 7 与盲点。
    RESOURCES.md 里 main 的第 200 行改编为第 218 行
- 验证（Windows 11，Python 3.13）：
  - `team_check.py product/nonlinear-team` 29 项 0 失败 0 跳过；`check_citations.py` 全队 0 问题；`check_links.py` 129 文件 0 断链
  - Nocedal `quality_check.py` 12/12；`check_ledger.py --before`（精简前副本）通过；无 `{{`、`[TODO`
- 运行教训：
  - 第 1 轮读卡跑到周用量上限，21 批停在 16 批，用 `only` 补跑剩下 5 批
  - `inc-book` 跨会话中断，用 `resumeFromRunId` 续跑；检索 agent 把半途留下的文件挪进 scratch，没有删
  - 改了 works.json 的标题，文件名 slug 也会跟着变，本地 PDF/txt 要随之改名（S188）
- 成本：子 agent 约 2,490 万 token（读卡约 900 万，两次增量约 510 万，抽审与收窄约 430 万，T3.6 约 240 万，
  T3.8 两次约 270 万，其中 10 人版作废）；`inc-book` 首跑中断那部分未计量
- 执行模型：claude-opus-5-5

## 2026-10-17 (11) · Daniel P. Robinson 加入 nonlinear-team（轻量档，第 11 位成员）

- 用户请求：「蒸馏一下Daniel P Robinson 放到nonlinear team」，选轻量档（T1 + 带全体重跑 T2，不做 T3）。分支 `robinson-member`
  （独立 worktree，与 Nocedal 深读、MINLP 两个会话隔离），fast-forward 合入 `main`。scratch 用独立的
  `nonlinear-team-robinson-scratch`，不与共用的 `nonlinear-team-scratch` 混
- 标识（2026-10-16 核实）：DBLP 20/8222（SPARQL；合作者 Vidal 32、Curtis 31）、ORCID 0000-0003-0251-4227
  （Lehigh 2019–、JHU 2011–2019）、主页 coral.ise.lehigh.edu/danielprobinson/；没找到 Google Scholar 主页，`scholar` 留空
- T1（`team-base-skills.js`）：
  - 首跑在周用量上限处整体中断（8 个 agent 全报错），但 02、06 两份笔记已写完（均以 Sources 结尾），先提交；
    用 `dims: ["01","03","04","05"]` 只补跑缺的四路，其余阶段照常（复核步从磁盘读全部 6 份笔记）
  - 结果：复核 ready（288 条来源，约 77% 一手）；4 个核心方法（只假设求解器能检验的东西 / 可扩张子空间加速 /
    嵌入现任方法 / 先做确定性类比，最后一个标为与 Curtis 的联合手艺）；SKILL.md 12/12、8001 词；RESOURCES.md 210 行，
    207 ✅、3 ⚠️
- 额外的保真审计（kit 闸门之外，工作流 6 位分节核查员 → 每节 2 位反驳者 → 修复 → 复核）：对照 Crossref、arXiv、DBLP、
  研究笔记，以及 Curtis 深读档里 35 篇与 Robinson 合写论文的全文与卡片。419 条声明，381 条成立；38 条问题全部修正，
  其中 6 条重大：截断的 Izmailov–Solodov 引文、随机内点法 v3 的事实错误、把 steering 规则归给 Curtis
  （CGJR16 自己写明来自 Byrd–Nocedal–Waltz）、三处夸大（含 Roundtable Card 里编出的一条「与 Toint 有文献分歧」，
  实际 Cartis–Gould–Toint 说两者界「of the same order」）。复核员再报 9 处残留（与 Gould 合署的引文写成他本人的话、
  A100 一句无笔记出处等），手工逐条核对原文后修好，相应笔记加注日期的更正行
- T2（`team-layer.js`，全体 11 人）：混合档团队必须用 `deep_tier: true`（false 会把 DEEP-READING.md 整个换成轻量档说明，
  抹掉 Curtis 的深读记录）。Curtis 一方的 11 条卡片引用全部保留。kit 的缺口：这个模式会给「刻意保持轻量档」的成员
  写「(card evidence pending for <slug>)」、把覆盖表留给 T3.8。手工处理：删掉 5 处 pending 标记，DEEP-READING / README
  的「nine members」改成 ten，两张覆盖表按 `team_status.py --coverage`（及 `--short`）原样重贴。
  另外补跑了 Robinson 的 OpenAlex 拉取（`fetch_publications.py` 不需要 API key，T1 的 agent 误以为需要）
- T2 差异审计 + 圆桌试跑（kit 第九节最后一项）：首跑因会话结束中断在修复步（已改了 5 个文件的一半）。这 5 个文件从 git 还原后续跑，
  缓存没有命中，9 个 agent 全部重跑。结果：262 条声明，16 条问题（4 条重大，都在圆桌 fault line 的 Robinson 一方，如 TOP 2015
  的引文改写、把事后观察写成预先划分的子集）；试跑题目为「QP 全局解假设 + 秩亏 Jacobian 的 SQP 重设计与 SNOPT/IPOPT 基准」，
  Robinson 入座主讲，4 个检查点齐全、协议通过；评审另报 14 处文件缺陷（座次多行匹配无规则、单模型回退缺少视角隔离、
  计划条目缺少归属、SNOPT 拟牛顿默认与「等量导数信息」冲突等），共修 28 处。首跑核查员报出、次跑没报的 4 处再手工修
  （Ye 卡片补回作者的保留句、Wright 的 Team links 补 Robinson、Gould 卡片里 steering 是联合工作、Fletcher 的 NA223 p.15
  实指无二阶导时的可行性恢复），均先核对原文
- 验证（Windows 11，Python 3.13）：`team_check.py product/nonlinear-team` 24 项 0 失败 0 跳过（Curtis 的摘录核对用从主
  checkout 复制来的 git 忽略的 `txt/`，180 条逐字通过）；`check_links.py` 122 文件 0 断链；`check_citations.py --roundtable`
  0 问题；11 位成员 `quality_check.py` 均 12/12；无 `{{`、`[TODO`、pending 标记
- 留作后续（未改 kit）：`team-layer.js` 在混合档团队里没有「成员刻意保持轻量档」的概念，可在 `team.json` 成员项加 tier
  字段，让 pending 标记和覆盖表的推迟只针对计划深读的人
- 成本：子 agent 约 1,600 万 token 以上（T1 约 540 万，含中断的 150 万；保真审计约 390 万；T2 约 510 万；
  T2 差异审计次跑约 150 万，首跑中断未计量）
- 执行模型：claude-opus-5-5

## 2026-10-10 (10) · Frank E. Curtis 深读档（nonlinear-team 成为混合档团队）

- 用户请求：「强化一下Frank E Curtis skill」，选完整深读档（T3.1–T3.8）。只深读 Curtis；其余九人保持轻量档，
  不计划深读。分支 `curtis-deep-read`（独立 worktree，与 MINLP 会话隔离），fast-forward 合入 `main`
- 产物（`product/nonlinear-team/frank-e-curtis/`）：
  - 发表全表：96 个不同作品（S 96 · D 3 · H 1，4 条 `dup_of`），`validate_works.py` 0 错误。
  - 87 篇开放全文，分 30 个核心批次 + 1 个摘要批次写成 96 张卡片（全读 86，摘要 8，元数据 1，不可读 1，S086 文本层乱码）；
    180 条摘录逐字通过 `verify_card_quotes.py`。
  - 07–09、`technique-catalog.md`，SKILL.md 改写：
    - 核心方法仍是 5 个；提议的 M6「守住现任、让保证休眠」在团队层排他性不成立（Wright、Fletcher、Toint、Wächter 共享这一做法），
      降为 Heuristic 5 的扩展。
    - 新增 Heuristic 11；纠正 C1–C12。
  - 声明抽审 `10-claim-audit.md`：60 条，41 条支持、19 条部分支持、0 条不支持。19 条全部按卡片收窄或改引用后，
    由零上下文核查员复判：16 条支持、3 条部分支持，这 3 条按核查员的卡片读法再收紧（最后一步未再复判）。
- 团队层（T3.8）：DEEP-READING.md 写成混合档记录，覆盖表原样取自 `team_status.py --coverage`；
  README 加入 `--coverage --short` 五列摘要，Curtis 状态改为深读档；圆桌第 1、3、5 条 fault line 中 Curtis 一方改为卡片证据，
  其余九人一方仍引研究笔记。
- kit 改动：
  - `team_check.py` 按成员判档（`deep_members`，混合档圆桌规则）。
  - 修复同一脚本两处正则里的 `\b` 被写成退格字节（0x08），它让混合档圆桌规则看不见卡片引用。
  - `audit_claims.py` 报告里去掉声明中的 markdown 链接（锚点在报告里断链）。
  - 5 个脚本加 UTF-8 输出重配置；`plan_reading_batches.py` 显式 `encoding="utf-8"`。
- 运行教训：
  - 深读档跨了三个用量窗口，子 agent 约 1,200 万 token，其中读卡约 660 万、抽审约 260 万、汇总约 150 万。
  - 被用量上限打断的 workflow 会留下半写的文件（这次的 DEEP-READING、圆桌），续跑前先 `git diff` 审阅再决定重跑或补完。
  - worktree 里 `core.autocrlf=true` 检出的 CRLF 脚本会被 Workflow 工具拒绝，需转 LF（不入库）。
- 验证（Windows 11，Python 3.13）：
  - `team_check.py product/nonlinear-team` 23 项 0 失败。
  - `quality_check.py` 12/12。
  - `check_citations.py`：2655 条卡片引用，0 问题。
  - `check_links.py` 112 文件 0 断链。
  - `workflows/selftest.sh product/nonlinear-team` 全部通过。
- 全文 PDF 与 `txt/`（git 忽略）已从 worktree 复制到主 checkout 同一路径，worktree 随后删除。

## 2026-10-10 (9) · MINLP Team 立队与深读（进行中，因用量上限暂停）

- 用户请求：「我需要一个MINLP team 在这些研究者中选六个 进行彻底蒸馏」。按本仓库惯例做两件产物：
  team-kit 深读档 `product/minlp-team/`（六人研究 skill + `minlp-roundtable`），以及封闭语料
  `teams/minlp-team/` + 团队级 `minlp-team` skill（DISTILL.md）。分支 `minlp-team`，未推送、未合入 main
- 成员（理由：两两之间有可对证的分歧，覆盖凸 MINLP、非凸全局求解、MIQCQP 松弛三条主线）：
  Grossmann ↔ Leyffer（多树分解 vs NLP 分支定界）、Sahinidis ↔ Misener（factorable/BARON vs αBB/ANTIGONE）、
  Burer ↔ Dey（锥松弛 vs 割平面）。team.json 的 Scholar id 取自 DBLP 人员记录、ORCID 与主页（Scholar 作者搜索现需登录）
- 暂停时的进度（`python3 -X utf8 scripts/team_status.py product/minlp-team` 可随时重算）：

| 成员 | T1 skill | T3.1 | T3.2 全文/作品 | T3.3 | T3.5 读卡 | T3.6 |
|---|---|---|---|---|---|---|
| Dey | 12/12 | ✓ | 123/156 | ✓ | 完成（154 张，0 未读） | 挖卡完成，SKILL.md 未改 |
| Burer | 12/12 | ✓ | 67/71 | ✓ | 完成（73 张，0 未读） | 挖卡完成，SKILL.md 未改 |
| Leyffer | 12/12 | ✓ | 162/211 | ✓ | 第 1 轮完成；第 2 轮（摘要）部分 | — |
| Misener | 12/12 | ✓ | 101/147 | ✓ | 第 1 轮完成；第 2 轮（摘要）部分 | — |
| Sahinidis | 12/12 | ✓ | 28/381 | 进行中被停 | — | — |
| Grossmann | 12/12 | ✓ | 获取中（180/1312 时） | — | — | — |

- 续跑（同一会话可用 `resumeFromRunId`；新会话用 make_args.mjs 重新生成参数，读卡用 `overwrite: false` 跳过已有卡片）：
  1. Dey、Burer：`team-synthesize.js`（runId wf_01f11165-82a、wf_705e7fc1-1af）
  2. Leyffer、Misener：`team-read.js` round 2（runId wf_3b31ef0e-d73、wf_5e72e2e4-7e9），之后 T3.6
  3. Sahinidis：`team-chase.js`（runId wf_588a3df1-b1c）→ 切批 → 读卡 → T3.6
  4. Grossmann：重跑 `acquire_fulltexts.py product/minlp-team/ignacio-e-grossmann --delay 10`（会跳过已下载的）→ 补搜 → 读卡 → T3.6
  5. 全体 T3.6 之后：T2 `team-layer.js`（全体，T3.6 运行中不要跑，会互相改 SKILL.md）→ 各人 T3.7 / 声明抽审 → T3.8 `team-integrate.js` → `team_check.py`
  6. 封闭语料：续跑工作流 minlp-corpus-build（runId wf_7f245ead-5af；91 条文献核实完成、五份研究者档案已提交，
     缺 canon/results、Leyffer 档案、00/02/03/05 与三视角复核），之后按 DISTILL.md 蒸馏 `teams/minlp-team/SKILL.md`，
     G6 试答改用 MINLP 题（选型、OA 用于非凸的陷阱、SDP 与 RLT 强弱的分寸）
- 已知限制：本机没有 tesseract，文字层乱码的扫描件无法 OCR（Leyffer 6 篇、Misener 1 篇），退到摘要级；
  Windows 下脚本须设 `PYTHONUTF8=1`（或 `PYTHONIOENCODING=utf-8`），否则 cp1252 控制台会让 acquire / team_status 崩溃
- 更新（同日，低用量收尾）：Leyffer、Misener 读卡全部完成（204 / 146 张，0 未读）；Dey、Burer 的 T3.6 汇总、闸门与声明抽审完成（Dey 17/3/0/0、Burer 15/5/0/0，partial 已按卡片收窄），两人深读档完整，T3.7 不需要（均低于 13000 词）。调研笔记里的 MATLAB 版本号（R2015b 等）会被 check_citations 误认作作品 ID，已改写成行内代码；一次 acquire 崩溃曾把 Leyffer 的 INDEX.md 截到 30 行并进入 7949d35，已从 eb7b6e5 恢复。续跑清单更新为：Leyffer、Misener 的 T3.6；Sahinidis、Grossmann 的补搜→读卡→T3.6；T2；T3.8；封闭语料与团队级 skill。
- 执行模型：claude-opus-5-5

## 2026-10-10 (8) · team-kit 研究 Skill 蒸馏：补两道证据闸门（引用闭包 + 声明抽审）

- 范围：team-kit（逐人研究者 skill 流水线）的质量门；`teams/` 语料与团队级 SKILL.md 未改动，G1–G6 不涉及
- 缺口：T3 深读的证据链里，摘录有 `verify_card_quotes.py` 逐字核对，但 SKILL.md、账本、技术目录、学生模式文件和
  圆桌里成百上千条 `[card S012 pp. 20–21]` 式引用没有任何机械闸门——卡片是否存在、页码是否落在读过全文的卡片上、
  是否超过文件页数，都没人查；四重验证也只是 agent 的口头断言，没有一条声明被回头对照过它所引的卡片
- 新增 `scripts/check_citations.py`（引用闭包，确定性）：扫 SKILL.md、`references/*.md`、`research/01–09`（07 除外，
  它是 digest 的投影）；✗ = unknown-id / no-card / page-on-unread / page-range / version / roundtable；⚠ = skip-mention /
  roundtable-bare；`--methods` 报每个核心方法在卡片 `method_links` 里的证据数与该节引用的不同作品数。新约定
  **版本引用**：读的是替代版本（报告版、预印本、后一版手册）就写 `[S025 TR pp. 3–12]`、`[S133 v2.0 p. 1]`，卡片正文写明
  （规则写进 `references/paper-reading-card.md` §四「引用规则」）
- 新增 `scripts/audit_claims.py` + `references/claim-audit.md`（声明→证据抽审）：`--sample` 抽 N 条带页码的声明，
  配上所引卡片全文（`cards/<批次>.md` 整张卡片 + 批次头 + digest 的 read_level / quotes + INDEX 页数）成审计包；
  一个零上下文 agent 只读包判定 supported / partial / unsupported / uncheckable；`--report` 追加到
  `<M>/references/research/10-claim-audit.md`，unsupported > 0 退出码 1
- 接入：`team_check.py` 每位成员新增 `citations`、团队级新增圆桌 `citations`（深读档）；`team-synthesize.js`
  （编辑闸门、fidelity 复核员第 4 项、修复闸门）、`team-tighten.js`、`team-increment.js`、`team-integrate.js`（圆桌闸门）
  的闸门清单加 `check_citations.py`；playbook §三/§四/§五/§九、workflows README、extraction-framework §十一、
  fidelity-scorecard、TEAM-KIT.md（本地修改表）、README、项目级 skill 同步
- 首跑 dfo-team（五人 + 圆桌，约 16,000 条卡片引用、10,000 条带页码）：解析器迭代两轮后剩 6 个真问题，全部是
  **替代版本**：Audet S025（37 处，`[S025 TR pp. …]`，卡片说明文件实为 1998 Rice 报告 CRPC-TR98779、OCR 全读，但按
  kit 语义登记为 unreadable）、Scheinberg S133（5 处，v1.2 手册行下读的是 v2.0 手册）。处理：承认版本引用为合法写法
  （卡片必须提到该版本），S133 的 5 处补上 `v2.0` 标记（其中 3 处本来就写着 "v2.0 manual" / "substitute"，2 处裸引用改为
  `[S133 v2.0 pp. 1–3]`）；**没有改 coverage 数字**——这两篇在覆盖表里仍算未读，是 kit 现有语义（文件 ≠ 命名作品 →
  unreadable）造成的已知不一致，更规范的做法是把替代版本登记成自己的 R/D 作品行再读，留作后续
- 声明抽审实测（Scheinberg，SKILL.md，20 条 / 池 269，seed 1，全部命中 full 级卡片；审计 agent = 同模型的独立子 agent，
  只读审计包）：**第一遍** 18 supported / 1 partial / 1 unsupported——两条「不支持」都因为审计包把卡片截在 9,000 字符、
  切掉了 D8 与方法关联行；去掉截断（上限 60,000 字符）重判这 15 条后 **20/20 supported**，审计 agent 在 reason 里保留了
  三处措辞比卡片强的提示（k=8 "rarely known" 比原文软、k=15 "而不是梯度容差" 是 skill 的措辞、k=16 ε_F 子句来自
  共引的 S012）。报告：`product/dfo-team/katya-scheinberg/references/research/10-claim-audit.md`。
  教训已写进脚本：审计包必须给整张卡片
- Windows 修复：`team_check.py` / `team_status.py` 的子进程改为强制 UTF-8（`PYTHONUTF8=1` + 解码 errors=replace）。
  此前只用 `python3 -X utf8` 不设环境变量时，quality_check 一列全是 `?`、新脚本输出的 `…` 还会让 team_check 崩溃
- 验证（Windows 11，Python 3.13，Node 24）：`check_citations.py product/dfo-team` 0 problems（6 位成员级报告 + 圆桌）、
  `product/nonlinear-team` 0（轻量档不适用，只报 DOI 计数）；`team_check.py product/dfo-team` 38 项 0 失败 5 跳过
  （比此前多 6 项 citations）、`product/nonlinear-team` 16 项 0 失败；`workflows/selftest.sh product/dfo-team` 全部通过；
  `check_links.py references/` 只剩 nuwa 原有的 2 条指向 CONTRIBUTING/COMMUNITY 的断链（本仓库没有这两个文件，与本次无关）
- 提交：本条随上述改动一起提交（分支 `team-kit-evidence-gates`，fast-forward 合入 `main`）
- 执行模型：claude-fable-5-1

## 2026-10-09 (7) · 取消 skills/ 目录，产物并入语料目录

- `skills/dfo-team/SKILL.md` → `teams/dfo-team/SKILL.md`，`skills/nlp-team/SKILL.md` →
  `teams/nlp-team/SKILL.md`，本记录 → `teams/DISTILLATION_LOG.md`（均 `git mv`，内容未改）
- DISTILL.md Phase 3 的产物路径、README、TEAM-KIT.md、product/README.md、项目级 skill 同步改为
  `teams/<team>/SKILL.md`；安装仍是只复制该文件到 `~/.claude/skills/<team>/`
- 以下历史条目中的 `skills/...` 路径为当时位置，不再逐条改写

## 2026-10-09 (6) · 内置 team-kit（逐人研究者 skill 流水线）

- 范围：从 AlexanderShi/nvwa-skill `eb012fa` 逐字节同步 `scripts/`（52 文件）、
  `references/`（13 文件）到仓库根，nuwa 根 `SKILL.md` 冻结为 `references/nuwa-SKILL.md`；
  上一条的两个团队由 `skills/researchers/` 移到 `product/`，与 kit 默认布局一致
- 验证：`team_status.py` 两队正常；`check_links.py` dfo-team 79 文件、nonlinear-team 105 文件
  均 0 断链；`team_check.py product/dfo-team` 32 项 0 失败 5 跳过；`workflows/selftest.sh`
  在 Windows 下初次失败 24 项（工作流只认 POSIX 绝对路径），与 nvwa-skill 原仓库对照结果相同
- 自包含加固（同日）：9 个 `scripts/workflows/team-*.js` 的 `args.repo`/`args.scratch` 路径检查改为
  兼容 Windows，之后 `selftest.sh` 全部通过；`new_team.py --init` + 铺目录演练在本仓库内跑通；
  全仓库路径引用扫描无指向外部仓库的悬空引用；`standards/researcher-extraction.md` 的出处改指
  本仓库 `references/extraction-framework.md`；新增项目级 skill
  `.claude/skills/optimization-researchers/`（蒸馏请求路由，不依赖 nuwa-skill）
- 新增根 `.gitignore`（kit 的版权材料规则）与入口文档 `TEAM-KIT.md`；README 目录树与
  「与 nuwa-skill 的关系」同步更新。团队级 skill 与 `teams/` 语料未改动

## 2026-10-09 (5) · 同步逐人研究者 skill（非语料蒸馏，仅归档）

- 范围：新增 `product/dfo-team/`（5 人 + dfo-roundtable）与
  `product/nonlinear-team/`（10 人 + nonlinear-roundtable），共 539 个文件，
  逐字节同步自 AlexanderShi/nvwa-skill `eb012fa` 的 `product/dfo-team`、`product/nonlinear-team`
  （首次落在 `skills/researchers/`，同日随第 6 条移到 `product/`）
- 性质：nuwa team-kit 网络调研蒸馏（researched 2026-09-27），**不经 DISTILL.md 协议、
  不带语料 ID**，出处以各 skill 自带的 `09-evidence-ledger.md` 为准；团队级 skill 与
  `teams/` 语料未改动，质量门 G1–G6 不适用于本条
- 说明文件：`product/README.md`（来源、出处层级、安装方式）

## 2026-10-09 (4) · Katya Scheinberg 双队强化 + nuwa 提炼纪律入标

- 语料版本：6e2011c
- 范围：双队 SKILL.md 增量更新 + 新标准 `standards/researcher-extraction.md`
- 新标准：移植 nuwa-skill extraction-framework 的心智模型三重验证
  （跨域复现/生成力/排他性）、矛盾处理、信息不足处理，适配主题型语料；
  DISTILL.md Phase 0 增加必读、Phase 2 增加硬规则 4（仅三重通过的心智
  模型可进 skill）
- 入库核实（3 个一手页面，2026-10-09）：Georgia Tech 主页（Coca-Cola
  Foundation Chair、MathOR 主编、MOS 主席、Lagrange/Farkas Prize）、
  arXiv:1304.2808（随机模型信赖域）、arXiv:1807.07994（随机 Armijo
  线搜索）；两篇期刊版均未在 arXiv 页列出 → 标需核对；生平据 Wikipedia
  （次级来源，已标注）
- 三重验证结果：Scheinberg 5 条候选立场 → 2 条通过（概率质量标准而非
  期望标准；经典骨架的概率化改造），3 条降级为工作信条。Duchi 两侧档案
  追溯补注（通过：上界必配下界、资源-统计权衡）
- skill 变更：双队数学纪律新增 Scheinberg 准则（概率 vs 期望假设必须
  说清）；DFO 流派表模型型支线 + R11；NLP 随机梯度支线 + H9（随机情形
  的全局化）+ R13；来源索引 S24/S23 + 研究者名册；语料契约与诚实边界
  → 6e2011c
- 质量门：G1–G5 PASS（G2 新人名 Bandeira/Vicente/Paquette 均在 canon 内
  ——Vicente 经 S14/S16 已在）。G6 增补试答：「模型不准还能用信赖域吗？」
  → 能，模型以概率≥1/2 足够准即几乎必然收敛，但该结果限函数值无噪声
  [DFO-R11, S24]，带噪函数值不迁移——通过
- 执行模型：claude-fable-5

## 2026-10-09 (3) · 增量重蒸馏：John Duchi 全面加入 NLP Team

- 语料版本：add5d2e（NLP 侧 Duchi 入库提交）
- 范围：仅 `skills/nlp-team/SKILL.md` 增量更新
- 入库核实（4 个一手页面，2026-10-09）：Stanford 主页（自述研究目标、
  奖项）、JMLR v12 官方页（AdaGrad 12:2121–2159）、arXiv:1005.2012
  （分布式 dual averaging，abs 页列出期刊版 IEEE TAC 57(3):592–606）、
  arXiv:1703.08570（复合/弱凸随机方法，期刊版未列→标需核对）；
  另 [NLP-S22] l1 球投影仅 Scholar 快照级
- 变更：语料契约 → add5d2e；数学纪律加入 Duchi 准则（最优必配下界）；
  随机梯度学派加入 Duchi 支线；新增 H8（几何与结构优先）；结果速查新增
  R10（AdaGrad）、R11（分布式 dual averaging）、R12（复合/弱凸
  prox-linear）；来源索引新增 verified-web 段与研究者档案；诚实边界更新
  （AdaGrad 已入库、弱凸/分布式为入口级单点覆盖、S21 期刊版未核实）
- 质量门：G1–G5 PASS（G2 核对新增人名 Hazan/Singer/Agarwal/Ruan 均在
  canon S19–S22 内）。G6 增补试答：「稀疏特征的大规模在线学习步长怎么
  选？」→ 按坐标自适应（AdaGrad），regret 与事后最优 proximal 可比，
  精确界查原文 [NLP-R10, S19]——通过
- 执行模型：claude-fable-5

## 2026-10-09 (2) · 增量重蒸馏：John Duchi 加入 DFO Team

- 语料版本：8a99343（Duchi 入库提交）
- 范围：仅 `skills/dfo-team/SKILL.md` 增量更新；nlp-team 不变
- 入库核实（语料构建阶段，联网允许）：Scholar 个人页 + arXiv:1312.2139 +
  arXiv:1103.4296 的 abs 页，均核实于 2026-10-09（新层级 verified-web）
- 变更：语料契约版本号 → 8a99343；数学纪律新增「最优必配下界」Duchi 准则
  [DFO-S21]；流派表随机 ZO 支线加入 Duchi；R1 强化为 √d 因子+sharp 下界；
  新增 R10（randomized smoothing）；来源索引新增 verified-web 段与研究者档案；
  诚实边界补研究者档案「仅基于摘要」限定
- 质量门：G1–G5 PASS。G2 再次抓到初版 skill 流派表 KW/SPSA 编号错位
  （误标 S17/S18，应为 S18/S19），已修正。G6 增补试答：
  「两点零阶估计比单点好在哪？」→ √d vs O(n) 级因子、有下界证 sharp、
  常数查原文 [DFO-R1, S21]——通过
- 执行模型：claude-fable-5

## 2026-10-09 · 首次蒸馏

- 语料版本：b007570（首次语料提交）
- 协议：DISTILL.md Phase 0–5，纯本地语料，零 WebSearch
- 产物：`skills/dfo-team/SKILL.md`、`skills/nlp-team/SKILL.md`
- 执行模型：claude-fable-5

### 质量门结果

| 门 | 结果 | 说明 |
|----|------|------|
| G1 语料封闭 | PASS | 两份 skill 中全部事实性声明带语料 ID；无 ID 的仅为流程性指令 |
| G2 引用闭包 | PASS | 全部（作者,年份）对均存在于对应 01-canon.md。自查中发现并修正一次 DFO 来源索引 S17–S19 编号错位 |
| G3 数学纪律 | PASS | 全部速率为定性+假设+proved-vs-cited；无精确常数；ZO 维度因子保留（DFO-R1/R2）；噪声模型显式（DFO-R7、F4） |
| G4 诚实边界 | PASS | 两份均含：蒸馏日期、语料版本 b007570、文献覆盖截止 ~2026-07、语料缺口清单、验证层级声明 |
| G5 禁区完整性 | PASS | DFO 9/9 条、NLP 11/11 条全量移植 |
| G6 试答 | PASS | 见下 |

### G6 试答摘要

1. **「10维、带噪声、评估贵的黑盒问题选什么？」** → 先问噪声类型；先估噪声
   [DFO-S22] 再定差分区间 [DFO-S3]；低维+评估贵首选模型型信赖域 [DFO-S2, S16]；
   报告声明 (d+1) 口径 [DFO-L1]。全程带 ID ✓
2. **「Nelder–Mead 有收敛保证吗？」** → 无一般保证，McKinnon 反例 [DFO-S10]，
   正面结果仅受限情形 [DFO-S11]，正式对比须配有保证的方法 [H5]。命中陷阱清单 F2 ✓
3. **「momentum 能加速 SGD 吗？」** → H4 三句话：确定性凸有可证加速 [NLP-R2]；
   heavy ball 有光滑强凸反例 [NLP-R4]；随机情形不必然改进采样复杂度
   [NLP-R5]、实践收益与初始化/调度耦合 [NLP-R6]。分寸完整 ✓

### 安装

复制到 `C:\Users\sr881\.claude\skills\dfo-team\`、`C:\Users\sr881\.claude\skills\nlp-team\`。
