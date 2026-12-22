# answer_eval · 回答质量的盲评

## 改进一个 skill 走飞轮

从一个真实失误开始改 skill，用[技能飞轮](../../flywheel/README.md)：`python3 scripts/flywheel.py next`、`start`、`step`。它冻结版本、
匿名打包、按事先写好的规则判定。带逐条判据的题放在 `cases/`，用过的轮次归档在 `runs/`。本页其余部分讲三方六维评分，适合看回答标准这类
写法改动的整体效果，不用来决定采用。下面是 2026-11-29 的第一版做法，留作对照。它要求候选在留出题上严格胜过旧版，旧版满分时谁都过不了，已经不用。

1. 从实际咨询或现有基线选一道开发题，保存原题、旧版回答、版本号和可检查的决策失误。独立出题者另写一道需要迁移判断的新题及逐项给分条件。先提交题目和判据的哈希、采用条件，再开始修订。出题者保管原文。
2. 只向修订者提供开发题和旧版回答。在相应的个人、圆桌或团队层修订，记录差异并冻结候选版本。证据归属仍走该层现有审计。若基线已满足预期，换一个确有失误的案例。
3. 将开发题和留出题写进本轮目录的 `questions.json`，沿用公共题库的列表格式，各题有唯一的 `id` 和 `prompt`。工具优先读取该文件，普通运行仍使用公共九题。按下面的三组流程作答，每题每组用新上下文，答题者看不到评分细则和其他回答。
4. 运行 `prep`。将对应的预注册判据发给两位盲评人，逐项记录通过或未通过的原文依据，同时保留通用评分。运行 `swaps`、`summary`，按预注册规则保留或撤回候选。归档匿名映射、原始回答、判据、裁决和候选差异。下一轮用新的留出题。

[Powell T2 首轮记录](runs/powell-t2-2026-11-29/README.md)

[Powell 终止半径的四题回归组](cases/powell-radius/README.md)提供了逐题判据和校准反例。设计新的留出题时，先明确哪项观测应当使行动改变，再检查固定答案能否蒙混过关。

[English](README.en.md) | 中文

改了 `references/answer-standard.md`，或者改了某类 skill 的回答方式之后，用这里的九道题检验：同一道题由
旧版 skill、新版 skill、不带 skill 各答一遍，交给只看得到三份回答的评审 agent 盲评。写法好不好，闸门脚本
查不出来，只有读回答才看得出来。

| 文件 | 用途 |
|------|------|
| `questions.json` | 九道题：研究者 skill 五道（Curtis、Powell、Grossmann；MILP 的 Achterberg、LP 的 Forrest）、语料团队一道（NLP Team）、圆桌一道、Lead 两道（仓库选址；每日运输 LP，5 分钟时限、无商业授权） |
| `judge_prompt.md` | 评审 agent 的说明：六个维度各 1–5 分、排名、能否原样转发、不专业之处、技术错误 |
| `answer_eval.py` | `prep` 建盲评目录与 key.json；`swaps` 核对评审有没有把意见记错字母；`summary` 揭盲并汇总；`form` 数流程用语、标签、免责声明的位置 |

做法（2026-11-14 第一次运行的经验，见 `teams/DISTILLATION_LOG.md` 同日「回答标准」一条）：

1. 每道题、每个版本开一个零上下文 agent：读完整个 SKILL.md 再照做，把用户会看到的回复原样写进
   `<run>/{old,new,none}/<ID>.md`。圆桌和 Lead 只保存最终方案那一段，三份回答才都是单篇文档。
2. 三个版本用同一个模型跑；模型换了就整题重跑，记进 LOG。
3. `python3 -X utf8 scripts/answer_eval/answer_eval.py prep <run>`，再给每个评审目录开一个 agent，只告诉它去读
   那里的 `instructions.md`、别的文件都不打开。每题两位评审，字母顺序错开一位。
4. 揭盲前先跑 `swaps <run>`：评审偶尔把意见记在错的字母下（2026-11-15 十六份评审里有一份把 B、C 对调）。
   脚本按意见里引用的原文在 A/B/C 里的出处核对，整组对调时写 `verdict_corrected.json`，`summary` 优先读它；
   没有引文可查的评审要人工读一遍。
5. `summary <run> --detail new` 看新版被挑出的问题，改标准、`answer_standard.py --apply`，挑一两道题重跑确认。

成本参考：一份带 skill 的回答约 25–50 万子 agent token、20–45 分钟；Lead 一份约 30–36 万 token（不含它内部的
团队与 lead agent）、65–110 分钟（含合成实例实测与追问，四份并行时）；一位评审约 15–21 万 token。
