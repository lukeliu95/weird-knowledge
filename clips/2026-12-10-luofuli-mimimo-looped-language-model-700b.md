---
title: "MiMiMo：把循环语言模型扩到 700B，参数只多 0.74%，效果和多 38% 参数的加深做法打平"
author: "Fuli Luo (@_LuoFuli)"
url: https://x.com/_LuoFuli/status/2130664768520528242
source: X
published: 2026-12-09 14:04 UTC
saved: 2026-12-10
why: "X 点赞（批量导入）"
related_principles: []
status: 已整理
kind: 观点
topic: 学习与研究
roots: [zeng-2026-mimimo, dehghani-2018-universal-transformers, lan-2019-albert, nowlan-1992-soft-weight-sharing, geiping-2025-recurrent-depth]
---

## 原文

Introducing MiMiMo: scaling looped language models to a 700B HySparse2 (YOCO-like + Hybrid Sparse) model. It loops the first half as a whole (self-decoder layers 2–23), sharing only the routed experts while keeping attention, routers, and norms separate per pass.

Key findings:

- Parameter efficiency: +0.74% parameters matches depth upcycling (+38%) at equal FLOPs across three agentic benchmarks, with lower validation and held-out loss.
- Token efficiency: 8.5–20.9 points higher pass rates over the unlooped baseline (23.0% → 44.0% on DeepSWE) with 11%–36% fewer tokens per rollout.
- Self-regularization: 11% lower validation loss on SFT trajectories seen up to 8×; under heavier midtrain (24B), weight sharing mitigates overfitting and outperforms depth upcycling.

More foundational research ahead of the MiMo-V3 open-source release.

Paper: https://t.co/Zd8PqQXb1X

> 媒体：
> - https://pbs.twimg.com/media/HZGkO6Gb0AAZSi9.jpg

## 溯源

- 核心主张：在 700B 的混合专家模型上，把前半段 22 层整块再跑一遍、只共用专家，参数只多 0.74%，智能体任务成绩就和“多 38% 参数的加深做法”打平，同时更不容易过拟合、每次任务生成的词更少
- 源知识：
  - [MiMiMo：把循环语言模型扩到 700B（正则化与深度效率）](../roots/zeng-2026-mimimo.md) · 关系：直接源自 · 强弱：强。推文就是这篇论文的发布帖，数字和摘要、第 3～5 节一致：700B 的 23.0%→44.0% 是和不循环的原模型比（计算量更少的一方），和同等计算量的加深做法比是 44.0% 对 45.1%
  - [通用 Transformer（各层共用一套权重、反复跑）](../roots/dehghani-2018-universal-transformers.md) · 关系：直接源自 · 强弱：强。论文第 6 节写明：跨层共享从 Universal Transformer 和 ALBERT 就有了，MiMiMo 是把它放大到 700B 并比较共享哪些部分
  - [ALBERT：跨层共享参数的精简版 BERT](../roots/lan-2019-albert.md) · 关系：直接源自 · 强弱：强。论文第 1、6 节都引了它：跨层共享参数来省参数。差别是 ALBERT 发现共享前馈层最伤成绩，MiMiMo 在训练好的混合专家模型上发现只共享专家（前馈层）反而最好
  - [软权重共享（让权重向几个中心靠拢来防过拟合）](../roots/nowlan-1992-soft-weight-sharing.md) · 关系：直接源自 · 强弱：强。“自带正则化”那一条：论文第 6 节把软权重共享列为结构性正则化的经典前身，循环靠“两遍共用同一套权重”来防止背题
  - [循环深度：在潜在空间里推理来扩展测试时算力](../roots/geiping-2025-recurrent-depth.md) · 关系：直接源自 · 强弱：强。“更省词”那一条：论文第 6 节引它说明，在深度上多算几遍可以顶替写出来的推理，并说自己的结果和这个说法一致
- 本质：这条新知识本质上是“跨层共享权重”这个老办法在 700B 混合专家模型微调阶段的应用：共享既省参数，又像正则化一样防止模型背题
- 整理于：2026-12-20（第 13 轮）
