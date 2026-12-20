---
title: "循环 Transformer：不加参数也能加深推理，GLM 和 Inkling 2 Mini 都在用"
author: "elvis (@omarsar0)"
url: https://x.com/omarsar0/status/2124889845474476538
source: X
published: 2026-11-23 15:36 UTC
saved: 2026-11-24
why: "X 点赞（批量导入）"
related_principles: []
status: 已整理
kind: 观点
topic: 模型与本地部署
roots: [zai-2026-glm-5-4-loop-transformer, dehghani-2018-universal-transformers, geiping-2025-recurrent-depth]
---

## 原文

Don't sleep on Loop Transformers. 

Really interesting decision by GLM to move to loop transformers as well. TM's Inkling 2 Mini is also a looped transformer. 

Looped transformers offer parameter efficiency when scaling to deeper networks.

In practical terms, this means adding more reasoning depth (potentially increasing capability) without adding more weights. 

The team didn't pre-train from scratch; they adapted an already pre-trained base model into a Loop Transformer through continued training.

> 媒体：
> - https://pbs.twimg.com/media/HX0ddtjX0AECxBx.jpg

## 溯源

- 核心主张：把同一组层重复跑几遍（循环 Transformer），不加参数也能让网络变深、推理更强；GLM-5.4 和 Inkling 2 Mini 都走了这条路，而且 GLM 是拿训练好的底座接着训练改出来的，不是从零训练
- 源知识：
  - [GLM-5.4：智谱第一个循环 Transformer](../roots/zai-2026-glm-5-4-loop-transformer.md) · 关系：直接源自 · 强弱：强。这条推文引用的就是智谱的 GLM-5.4 发布帖，“不从零预训练、把训练好的底座改成循环”几乎照搬技术博客“From Pre-Trained Base to Loop Transformer”一节；配图就是 28 层跑两遍的结构图
  - [通用 Transformer（各层共用一套权重、反复跑）](../roots/dehghani-2018-universal-transformers.md) · 关系：换了说法 · 强弱：强。“循环 Transformer”就是 2018 年 Universal Transformer 的各层共用一套权重、反复跑；GLM-5.4 博客自己写明“这个想法不新”并点名它，Inkling 2 Mini 的发布文也引了它
  - [循环深度：在潜在空间里推理来扩展测试时算力](../roots/geiping-2025-recurrent-depth.md) · 关系：相近 · 强弱：弱（模型复核通过）。这篇把“多跑几遍同一组层，等于在脑子里多想几步、不用把推理写成文字”做到 35 亿参数；和推文说的“加推理深度、不加权重”是同一个机制，推文没有引用它
- 本质：这条新知识本质上是“各层共享权重、靠重复计算换深度”（Universal Transformer，2018）在 2026 年大模型上的应用：省的是参数，不省计算，每个词要多算几遍
- 整理于：2026-12-20（第 13 轮）
