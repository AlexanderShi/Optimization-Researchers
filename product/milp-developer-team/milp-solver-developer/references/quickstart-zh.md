# MILP 求解器开发快速上手

在 Codex 中输入 `$milp-solver-developer`，附上你要动的代码、日志或模型。它会先找能复现问题的最小输入。涉及错误最优值、不可行或界冲突时，先核对正确性，再看速度。

## 直接复制一句，换成你的文件名

| 手上有什么 | 发给 Codex 的请求 |
|---|---|
| 源码和回归模型 | `$milp-solver-developer 改动后 case.mps 的最优值变了。先跑出差异，找到第一条排除旧解的推断，改代码并补一个会在旧版失败的测试。保留我的其他改动。` |
| 预处理和回代记录 | `$milp-solver-developer 最优值没变，但枚举最优解少了一个。按每步的变量映射、常数项和保留要求检查，找出丢解的第一步。` |
| 冲突行和乘子 | `$milp-solver-developer 重启后复用冲突就误剪。按来源行、节点路径和新旧目标界重算，区分原问题不可行、没有更优解和证据不足。` |
| 分支代码和日志 | `$milp-solver-developer 节点少了，时间反而变长。检查强分支试探、单侧收紧和双侧截断，区分选点收益和副作用。告诉我还缺哪个计数。` |
| SCIP 卡在启发式 | `$milp-solver-developer RENS 调用数一直为零。对照当前版本定位第一个没过的条件，给一个只动该条件的回归测试。` |
| 两批性能结果 | `$milp-solver-developer 检查计划表和每个实例、种子的配对，先报错解、漏跑、丢解和双方超时，再解释哪些实例与总体趋势相反。` |
| LP 或 MPS 文件 | `$milp-solver-developer 对这个目录的两个 mps.gz 比较 SCIP 默认值和 separating/maxroundsroot=0。种子 0、1，每次上限 30 秒。保留原生统计和解检查，判断是否值得改默认值。` |

需要多人评审工业实现时用 `$milp-developer-roundtable`。列生成定价、精确证明、实验设计等研究讨论用 `$milp-roundtable`。这三个入口都可以直接点名。

## 不装求解器也能复查实测结果

在 Windows PowerShell 中执行以下命令。安装在其他目录时，把第一行换成技能所在目录。示例只读文件。

```powershell
$skill = Join-Path $HOME '.agents/skills/milp-solver-developer'
python -X utf8 "$skill/scripts/compare_runs.py" "$skill/assets/root-rounds/runs.csv" --plan "$skill/assets/root-rounds/schedule.csv" --brief
```

三个公开模型、两个种子、两种配置，共 12 次求解。SCIP 报告的最优目标值一致，所有原模型解都通过可行性复算。测试配置的移位几何均值比是 **0.963**，总耗时却从 **60.33 秒升至 67.13 秒**。在 `air05` 和 `flugpl` 上，两个种子都更慢。在 `p0201` 上，节点变多却用时更短。当前建议是保留默认值。这个小样本不能证明哪种设置普遍更快。

- [实测方法、模型出处和复跑结果](pairs.md#measured-example)提供输入哈希和逐项数据。把命令里的 `runs.csv` 换成 `repeat.csv` 可复查第二遍。
- [日志格式](measurements.md#supply-matched-evidence)说明怎样替换为自己的数据。运行状态、最大化与最小化方向、常数项和限时必须对得上。
- 遇到分支误剪，运行 `python -X utf8 "$skill/scripts/check_branch_bounds.py" --sweep`，复现受限列集给出 14、实际子问题可达到 5 的情况。示例会分别检查队列优先级、子节点下界与剪枝条件。
- [反例日志](witness.md)可以检查一条割是否误删已知解。运行 `python -X utf8 "$skill/scripts/check_witness.py" "$skill/assets/witness.json"` 时，演示会找到第 3 条事件并返回 1。退出码 0 只说明这个解没被排除。退出码 2 表示输入不合格。

## 复现两类容易漏掉的错误

沿用上面的 `$skill`。前两条命令会故意返回 1，表示反例已触发。输入有误时返回 2。

```powershell
python -X utf8 "$skill/scripts/check_presolve.py" "$skill/assets/presolve.json"
python -X utf8 "$skill/scripts/check_dual_proof.py" "$skill/assets/dual-proof.json"
python -X utf8 "$skill/scripts/compare_runs.py" "$skill/assets/runs.csv" --plan "$skill/assets/schedule.csv" --traces "$skill/assets/incumbents.csv" --terminal-importance 0.5 --brief
```

- [预处理回放](presolve.md)中，最优值都是 7。第二步固定 z 后，两个最优解只剩一个。枚举全部最优解时要保留另一条回代路径。脚本只穷举有限整数域。
- [对偶证明回放](dual-proof.md)中，节点 L 上只能排除目标值不超过 6 的解。放宽到 7 后，矛盾余量从 1 变为 0。换到兄弟节点还会失去局部前提。装有 uv 可运行 `uv run --no-project --isolated --with pyscipopt==6.3.0 python "$skill/scripts/check_farkas_scip.py"` 从真实 LP 读取射线。
- [轨迹比较](measurements.md#optional-incumbent-traces)同时给普通积分和受限原始积分。这里把时限处的权重设为初始的 50%。实际评测先确定时间偏好，两边共用时限和参考值。示例是合成数据。

## 在本机跑一次组件实验

已安装 uv 时，可在当前工作目录执行下面的命令。第一次会获取指定版本的 PySCIPOpt。这个例子只跑随技能提供的六变量模型。使用新目录，防止覆盖已有记录。

```powershell
uv run --no-project --isolated --with pyscipopt==6.3.0 python -X utf8 "$skill/scripts/run_scip_pair.py" "$skill/assets/cycle.lp" --out cycle-test --param separating/maxroundsroot --value 0 --seeds 0,1 --seconds 10 --stats
```

预期四次求解的最优值均为 2.25。换自己的模型时，先核对实际链接的 SCIP 和 LP 库版本。输出目录里有完整解向量，请和原模型放在同等保密的地方。复算使用 SCIP 读入的原始行，不能发现解析器本身的错误，也不能验证最优性证明。

| 文件 | 用于复查 |
|---|---|
| `manifest.json`、`schedule.csv` | 软件版本、数据哈希、控制参数和预定配对 |
| `attempt-*.json` | 每次求解的解向量、目标值复算、残差和两种时钟 |
| `runs.csv`、`summary.json` | 全部通过检查后的结果、丢解与耗时 |
| `counters.csv`、`stats-*.json` | 加 `--stats` 时的根 LP、强分支和插件原生统计 |

出现 `BLOCKED` 时，先处理首个错误。不要删除失败配对后重新算均值。进一步的实现定位见 [SCIP 源码索引](scip.md)和[组件排查表](diagnosis.md)。
