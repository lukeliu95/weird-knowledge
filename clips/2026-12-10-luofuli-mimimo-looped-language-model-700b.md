---
title: "MiMiMo：把循环语言模型扩到 700B，参数只多 0.74% 就追平加深 38%"
author: "Fuli Luo (@_LuoFuli)"
url: https://x.com/_LuoFuli/status/2130664768520528242
source: X
published: 2026-12-09 14:04 UTC
saved: 2026-12-10
why: "X 点赞（批量导入）"
related_principles: []
status: 未整理
kind: 观点
topic: 学习与研究
roots: []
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

