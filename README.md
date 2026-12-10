# 中文陪伴记忆 Benchmark

## 2.2 聊天记忆挑战赛（已结束）

挑战赛已经结束，**不再接受报名和提交**。14 个系统在全部封存题上各跑了一次（2026-12-02 至 12-05），封存题、逐题回答和判分都已公开。

两个合成人物、各半年的聊天史（约 7000 轮和 5400 轮），测陪伴类 AI 记不记得、该不该提旧事，**成绩和成本一起排名**。

### 封存集成绩

分数是计入成本后的 S；总分 = 短对话 25% + 长对话 25% + 自然用记忆 50%。

| # | 系统（仓库） | 参赛版本 | 总分 | 短对话 | 长对话 | 自然用记忆 | 备注 |
|---|---|---|---:|---:|---:|---:|---|
| 1 | [twinwake](https://github.com/azlanders/twinwake) | [`a702243`](https://github.com/azlanders/twinwake/tree/a7022432891bffa14298919f6352351e9294a961) | **58.4** | 55.2 | 57.1 | 60.7 |  |
| 2 | [榆忆（echo-memory）](https://github.com/xxxnnn1231/echo-memory-bench22) | [`91436da`](https://github.com/xxxnnn1231/echo-memory-bench22/tree/91436dac17df6cca28db9679fed7a38b8341da94) | **58.0** | 53.9 | 56.1 | 60.9 |  |
| 3 | [溟月的心-特化（membus，r2）](https://github.com/cherryblossom271/membus-bench22) | [`ee34e94`](https://github.com/cherryblossom271/membus-bench22/tree/ee34e9413d50f862e9f494dc5eedf53a11e33fd2) | **53.3** | 38.7 | 47.1 | 63.7 |  |
| 4 | [CHE-Memory](https://github.com/Chengjiang7/CHE-Memory) | [`7c1ebc1`](https://github.com/Chengjiang7/CHE-Memory/tree/7c1ebc165d772e264727e53f60193093c53ac4ab) | **51.8** | 44.6 | 49.9 | 56.2 | 超过 ¥50 上限，照常计分 |
| 5 | [lengjing-memory（v0.9.19）](https://github.com/YarXVI/lengjing-memory) | [`d632e95`](https://github.com/YarXVI/lengjing-memory/tree/d632e954c9d2a446c72c64eb7eb3f204db955087) | **50.3** | 38.8 | 46.2 | 58.0 | 冻结后重交版本 |
| 6 | [Chat Memory Core](https://github.com/FcEdge/chat-memory-core) | [`e643641`](https://github.com/FcEdge/chat-memory-core/tree/e6436414d27550ec9ba22ef2c9f0468afb3cd17f) | **46.8** | 37.8 | 41.3 | 54.0 |  |
| 7 | [dsh-memory-keeper](https://github.com/flywalker68/dsh-memory-keeper) | [`94d8f94`](https://github.com/flywalker68/dsh-memory-keeper/tree/94d8f949dad2f1ec545a584a744fc215981228cb) | **44.4** | 34.0 | 41.4 | 51.2 |  |
| 8 | [HarnMem Online Notes](https://github.com/YueNing0327/dsh-yn-harnmem) | [`3938870`](https://github.com/YueNing0327/dsh-yn-harnmem/tree/3938870fcfe74ce1dc9769c2221fc36d815b5485) | **43.8** | 41.9 | 43.1 | 45.1 |  |
| 9 | [dsh-puppet-memory（v0.56.1）](https://github.com/xingyueDanYang/dsh-puppet-memory) | [`bce0a08`](https://github.com/xingyueDanYang/dsh-puppet-memory/tree/bce0a088243d7d978089437e5435e63734c901aa) | **42.0** | 34.9 | 38.0 | 47.5 | 冻结后重交版本 |
| 10 | [dsh-memory-loom](https://github.com/lingou-shao/dsh-memory-loom) | [`f14a265`](https://github.com/lingou-shao/dsh-memory-loom/tree/f14a26542017448ba600b6eb66f0e3897ba46bba) | **37.0** | 31.4 | 31.1 | 42.8 | 违反只读规则 |
| 11 | [Reso-pro-memory](https://github.com/gmbgfya1/Reso-pro-memory) | [`f9d5c90`](https://github.com/gmbgfya1/Reso-pro-memory/tree/f9d5c90d97c4df2d8070e92b0c0c66060be7294f) | **36.7** | 32.3 | 30.2 | 42.1 |  |
| 12 | [灵枢（dsh-memory v0.11.4）](https://github.com/FuRongJun-1999/dsh-memory) | [`4f30699`](https://github.com/FuRongJun-1999/dsh-memory/tree/4f30699b788e30c4b8de5b6949f6606b2b15b642) | **31.3** | 27.2 | 29.9 | 34.0 | 受邀参加；违反只读规则 |
| 13 | [xi-memory](https://github.com/Awara18/xi-memory-bench) | [`97448b0`](https://github.com/Awara18/xi-memory-bench/tree/97448b07551fa0233675161b67bec153952c24cf) | **31.2** | 23.1 | 28.7 | 36.5 |  |
| 14 | [dsh-soul-seed（6375a2b）](https://github.com/DGcoin0415/dsh-soul-seed) | [`6375a2b`](https://github.com/DGcoin0415/dsh-soul-seed/tree/6375a2b61d5a1ded07060854cafdae4a0355025a) | **15.7** | 4.5 | 9.1 | 24.5 | 冻结后重交版本 |

参照：Qwen 基础方案总分 48.7（短 42.5，长 47.4，自然 52.5）。它只在约 300 题的抽样上跑过，和上表不是同一批题量，只作参考。

95% 区间、成本、例外情况和考试过程见 [完整榜单](benchmark-2.2/results/sealed1/README.md)。结果只反映这两个合成人物；2.1 和 2.2 的分数不能直接比较。

### 材料

- [封存题和答案标准](benchmark-2.2/dataset/sealed/)
- [逐题回答与判分（Release `bench22-sealed1`）](https://github.com/Ornn8/chat-memory-benchmark/releases/tag/bench22-sealed1)
- [2.2 说明](benchmark-2.2/README.md) · [规则](benchmark-2.2/RULES.md) · [计分](benchmark-2.2/SCORING.md) · [赛前参照结果](benchmark-2.2/results/README.md) · [评测程序](benchmark-2.2/harness/README.md)

交流：QQ 群 1132194746。

## 旧版本

- [2.1](benchmark-2.1/README.md)：两个人物的长历史、成绩 + 成本计分；挑战赛按 2.2 进行（已结束）。
- [1.0（六人物 714 题）](benchmark-1.0/README.md)：题库、判分工具、示例和投稿方式，下面是成绩表。

## 1.0 六人物 714 题成绩表

成绩写「通过 / 实际考几题」。**作者自测的成绩我们没有复测**（标了「作者自测 · 未复核」，写明判分模型和日期，判分者不同时不能严格横比）。1.0 不再是主榜。各项目的版本和接入方式见[测试配置与局限](docs/tested-configurations.md)。

| 项目／上游 | 作者 | 测试状态与成绩（通过 / 已答） |
| --- | --- | --- |
| [冷热记忆方案（ARCHEON）](https://github.com/ARCHEON999/Companion-AI-Memory-Context-Token-Optimization) | 原无奇变 / ARCHEON999 | 按公开方案复现；完整卷 [356 / 714](results/2026-11-01-first-four.md) |
| [SeekMemory](https://github.com/NeverENG/SeekMemory) | BangBang在coding / NeverENG | 原版插件，开启 Dream；完整卷 [230 / 714](results/2026-11-01-first-four.md) |
| [digital-life-core](https://github.com/mashangshui/digital-life-core) | 温水 / mashangshui | 原生核心与迁移入口；完整卷 [233 / 714](results/2026-11-01-first-four.md) |
| [dsh-soul](https://github.com/icyaaaww/dsh-soul) | 糖霜Official | 2.0 原生 452 / 714；[其他版本和配置](results/2026-11-07-recap.md) |
| [SurfCore](https://github.com/Mieksido/surfcore) | 玛露Marrow | 记忆卡完整卷 123 / 714；合辑共同题 [122 / 687](results/2026-11-01.md) |
| [dsh-rofm](https://github.com/wall1234567/dsh-rofm) | 鄙人乃路人甲 | 1.4.2 重测初判 [471 / 714](results/2026-11-04.md)；旧版测试中断，保留 [242 / 687](results/2026-11-01.md) |
| [OpenViking](https://github.com/volcengine/OpenViking) | 火山引擎 | 0.5.2.1 初判 [555 / 714](results/2026-11-04.md) |
| [dsh-suzu-memory](https://github.com/eryucheng/dsh-suzu-memory) | eryucheng | 强制原生检索重测初判 [621 / 714](results/2026-11-05-suzu-forced.md)；自主决定是否检索的上一轮 [516 / 714](results/2026-11-04.md) |
| [Hindsight](https://github.com/vectorize-io/hindsight) | Vectorize | 1.2.0 初判 [513 / 714](results/2026-11-04.md) |
| [dsh-biocore 0.4.0](https://www.npmjs.com/package/dsh-biocore/v/0.4.0) | 未标注 | **不可用**：测试历时约 34 小时，仅完成 58 / 714 题后停止；[查看记录](results/2026-11-07-recap.md) |
| [dsh-world 0.7.2](https://github.com/chenkezhen480/dsh-world) | chenkezhen480 | 完整卷 557 / 714；[成绩数据](results/2026-11-08-dsh-world-0.7.2-summary.json) |
| [dsh-memory-keeper](https://github.com/flywalker68/dsh-memory-keeper) | flywalker68 | 完整卷 542 / 714；[成绩数据](results/2026-11-08-dsh-memory-keeper-summary.json) |
| [whale-card](https://github.com/wangjumhan131/whale-card) | wangjumhan131 | 完整卷 217 / 714；[成绩数据](results/2026-11-08-whale-card-summary.json) |
| [BaiShou Next](https://github.com/foxletters-hq/BaiShou-Next) | foxletters-hq | 已答 711 题，通过 514 题；[成绩数据](results/2026-11-08-baishou-next-summary.json) |
| [dsh-mnemon](https://github.com/omdsh-dev/dsh-mnemon) | omdsh-dev | 已答部分 341 / 539；[成绩盘点](results/2026-11-08-recap.md) |
| [codex-deepseek-starter](https://github.com/xrh66/codex-deepseek-starter) | xrh66 | 345 / 714；[成绩盘点](results/2026-11-08-recap.md) |
| [dsh-memory（灵枢）](https://github.com/FuRongJun-1999/dsh-memory) | FuRongJun-1999 | DSH 原生 363 / 714；[其他配置](results/2026-11-07-recap.md) |
| [dsh-fish-memory](https://github.com/Yuuyuko-uu/dsh-fish-memory) | Yuuyuko-uu | 383 / 714；[成绩盘点](results/2026-11-08-recap.md) |
| [dsh-mnemosyne](https://github.com/canyueY/dsh-mnemosyne) | 胃疾璇 | 425 / 714；[成绩盘点](results/2026-11-08-recap.md) |
| [memory-brain](https://github.com/peterpoal134/memory-brain) | peterpoal134 | 454 / 714；[成绩盘点](results/2026-11-08-recap.md) |
| [dsh-memory-calendar](https://github.com/IStarFoxI/dsh-memory-calendar) | IStarFoxI | 505 / 714；[成绩盘点](results/2026-11-08-recap.md) |
| [dsh-hippocampus](https://github.com/coner13/dsh-hippocampus) | coner13 | 528 / 714；[成绩盘点](results/2026-11-08-recap.md) |
| [dsh-memory-brain](https://github.com/y083245/dsh-memory-brain) | y083245 | 583 / 714；[成绩盘点](results/2026-11-08-recap.md) |
| Qwen RAG（本评测搭建的检索对照） | Qwen 模型团队；检索流程由本评测搭建 | 完整卷 [596 / 714](results/2026-11-01-first-four.md)；合辑共同题 [574 / 687](results/2026-11-01.md) |
| [dsh-neo4j-memory](https://github.com/shuunO-O/dsh-neo4j-memory) | shuunO-O | **684 / 714** · 作者自测 · **未复核** · 判分：DeepSeek（作者抽查 + 维护者抽查修正） · 2026-11-05 · [材料](results/2026-11-05-dsh-neo4j.md) |
| [dsh-memu-memory 1.2.7](https://github.com/Tkingxiao/dsh-memu-memory) | Tkingxiao | **653 / 714** · 作者自测 · **未复核** · 判分：DeepSeek · 2026-11-06 · [材料](results/2026-11-06-dsh-memu-memory.md) |
| [SurfCore](https://github.com/Mieksido/surfcore) 向量记忆（BGE-M3） | mcliudian | **605 / 714** · 作者自测 · **未复核** · 判分：DeepSeek · 2026-11-07 · [材料](results/2026-11-07-surfcore-bge-m3-vector.md) |
| [dsh-dot 0.20.0](https://github.com/Kevinwu901113/dsh-dot) | Kevinwu901113 | **654 / 709（5 题未答）** · 作者自测 · **未复核** · 判分：Codex（gpt-6.1-sol） · 2026-11-07 · [材料](results/submissions/dsh-dot-0.20.0/README.md) |
| [dsh-plugin-memory-graph（大肥鱼好记性）](https://github.com/YeStarOne/dsh-plugin-memory-graph) | YeStarOne | **502 / 714** · 作者自测 · **未复核** · 判分：glm-5.3-flash 单票 · 2026-11-07 · [材料](results/submissions/dsh-plugin-memory-graph-2026-11-07/README.md) |
| [whale-card V5.9.1](https://github.com/wangjumhan131/whale-card) | wangjunhan131 | **585 / 714** · 作者自测 · **未复核** · 判分：DeepSeek · 2026-11-08 · [材料](results/submissions/whale-card-v5.9.1-20261108/README.md) |
| [PMem 0.41.0](https://github.com/dnciyun/dsh-PMem) | dnciyun | **618 / 714；关闭增强模块 583 / 713** · 作者自测 · **未复核** · 判分：deepseek-v4.1-flash · 2026-11-09 · [材料](results/submissions/pmem-0.41.0-2026-11-09/README.md) |
| [灵枢 md_cg 0.10.0 + 补丁包](https://github.com/FuRongJun-1999/dsh-memory) | FuRongJun-1999 | **642 / 714** · 作者自测 · **未复核** · 判分：deepseek-chat · 2026-11-10 · [材料](results/submissions/lingshu-0.10.0-2026-11-10/README.md) |
| [DSH-DREAM v0.3.6](https://github.com/baiqieji-LuLu/DSH-DREAM) | baiqieji-LuLu | **624 / 714** · 作者自测 · **未复核** · 判分：deepseek-flash · 2026-11-10 · [材料](results/submissions/dsh-dream-v0.3.6/README.md) |
| [dsh-rofm 1.5.5](https://github.com/wall1234567/dsh-rofm) | wall1234567 | **681 / 714** · 作者自测 · **未复核** · 判分：deepseek-flash A/B + 人工仲裁 · 2026-11-10 · [材料](results/submissions/dsh-rofm-1.5.5/README.md) |
| [memory-system（AstrBot）](https://github.com/wuwugi/memory-system) | wuwugi | **522 / 714** · 作者自测 · **未复核** · 判分：deepseek-chat · 2026-11-10 · [材料](results/submissions/memory-system-astrbot-2026-11-10/README.md) |
| [dsh-jiyiti-memory（记忆体）](https://github.com/GuyeQiuchen/dsh-jiyiti-memory) | GuyeQiuchen | **628 / 714** · 作者自测 · **未复核** · 判分：DeepSeek 子代理（官方 judge-prompt）· 2026-12-05 · **无向量 / 纯关键词 bm25** · [材料](results/submissions/dsh-jiyiti-memory-20261205/README.md) |

## 许可与反馈

本仓库自行编写的代码、文档和虚构示例使用 [MIT 许可](LICENSE)；第三方项目使用各自许可。欢迎通过 Issue 指出题意歧义、错误证据或接入差异，不要提交密钥、私人对话或真实用户身份资料。
