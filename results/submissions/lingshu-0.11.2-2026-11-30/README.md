# 灵枢 v0.11.2 的六人物 714 题成绩

Ornn8 Benchmark 1.0 正式集 **675 / 714（94.54%）**，未答 0 题。评测日期为 2026 年 11 月 30 日。提交方委托 Codex 执行回放，作答与自动判分均使用 `deepseek-chat`。成绩由提交方提供，待本仓库维护者复核。

## 项目与测试配置

| 项目 | 配置 |
| --- | --- |
| 项目与作者 | 灵枢（`dsh-memory` / `md_cg`），FuRongJun-1999。[项目仓库](https://github.com/FuRongJun-1999/dsh-memory) |
| 被测版本 | v0.11.2，提交 `87927e6792cce94b985d02bed1eb7a3b43376151`。[版本源码](https://github.com/FuRongJun-1999/dsh-memory/commit/87927e6792cce94b985d02bed1eb7a3b43376151) |
| 测试形态 | 直接调用 Python 记忆后端 `MdCGOS`，使用本地评测脚本 `_ornn_answers_prof_v5.py`。无需 DSH 宿主，作答模型由脚本单独调用。 |
| 题库 | `datasets/natural-timegrid-20261101-v2`，六人物 714 题。核验所用上游提交为 `0d8cde311a0d095f1e2122241294e6ac90b763e9`。 |
| 历史写入与维护 | 六个人物分别使用隔离临时库。按截止轮次增量写入历史用户消息和助手回复，节点时间使用该轮逻辑时间。回放脚本基于已写入历史构建角色档案并重建桶索引。 |
| 原生检索 | 每题以逻辑时间调用 `pick_scopes` 和 `MdCGOS.recall`。`pick_scopes` 请求最多 3 个范围，recall 使用 `k=30`、`budget_tokens=8000`。版本代码使用发布提交。 |
| 作答材料 | 附截止点最近 6 轮对话。对检索命中的前两个日期桶附带相关历史，累计最多 6000 字符。其余 recall 记忆按词面相关性排序并去重，按约 8000 字符的预算组装，附日期、判读合同及本次检索的缺口。角色相关信息来自回放历史。 |
| 模型与附加检索 | 作答 `deepseek-chat`，温度 0，最多生成 400 token。脚本在 recall 结果上做词面排序，无独立嵌入或重排模型。 |

题库 `manifest.json` 的 SHA-256 为 `19b7edf73bde64067a59132f6a58b1756863a880026c1487ee8a4766a377938f`。已对照上游版本核验题面、六份历史、答案键、证据、判分提示词和判分程序。参考答案、判分提示和证据仅用于判分。

## 成绩与运行记录

| 人物 | 通过 / 已判 |
| --- | ---: |
| P01 | 81 / 88 |
| P12 | 69 / 79 |
| P14 | 79 / 82 |
| P16 | 120 / 123 |
| P17 | 164 / 172 |
| P20 | 162 / 170 |

各时间间隔的成绩为当天 183/189、第 3 天 174/184、第 15 天 164/174、第 45 天 154/167。全部 27 个考点及时间间隔的分母和通过数见 [summary.json](summary.json)。

全量分为 132、283、299 题三个互斥批次，使用同一版本、同一作答配置和同一判分规则。各批分别为 119/132、275/283、281/299。132 题复跑得到 121/132，复跑答卷单独统计。每题作答外层最多尝试 3 次，采用首次非空回答。三批均完成，最终空答和 `judge_failed` 均为 0。逐次请求重试次数未单独记录。

测试在 Windows 单机的 Python 3.12.10 上由 Hive 执行。三个批次的各自任务耗时约 340、850、849 秒，均包含回放、作答及判分。部分批次并发，不能把三个任务耗时相加作为实际墙钟时间。未保留完整 token 用量和实际账单。

## 判分与逐题材料

语义判分由 `deepseek-chat` 按上游 `grading/judge-prompt.md` 逐题完成，温度 0，最多生成 900 token。脚本将模型给出的判定字段规范为评分器要求的类型，按 rubric 长度对齐 `required`，缺项补 `false`，并从判分包回填回答和 rubric 的哈希。随后使用本仓库 `grading/grade.py` 对 714 题重新离线校验，评分结果与原始运行记录逐题一致。

- [answers.jsonl](answers.jsonl) 保存 714 条原始最终回答。
- [reviews.jsonl](reviews.jsonl) 保存评分器实际使用的逐项判定、哈希和理由。
- [judgments.jsonl](judgments.jsonl) 保存评分器生成的逐题通过状态。
- [summary.json](summary.json) 保存总分和分组统计。

从仓库根目录复核已提交答卷及判分，无需调用模型。

```sh
SUB=results/submissions/lingshu-0.11.2-2026-11-30
python grading/grade.py prepare --answers "$SUB/answers.jsonl" --out packets.jsonl
python grading/grade.py score --packets packets.jsonl --reviews "$SUB/reviews.jsonl" --out judgments.jsonl --summary summary.json
```

这组分数适用于固定版本的离线记忆后端和上述作答配置。完整回放需本地评测脚本和对应模型服务。[灵枢仓库的公开测评报告](https://github.com/FuRongJun-1999/dsh-memory/blob/126556be2cedd7fc759480aea8a11039a31c1570/docs/eval/ornn8-memory-plugin-evaluation-20261130.md)
