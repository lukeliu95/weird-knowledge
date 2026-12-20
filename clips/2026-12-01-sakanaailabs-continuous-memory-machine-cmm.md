---
title: "Sakana AI 从连续思考到连续记忆：CMM 与 Plastic CTM"
author: "Sakana AI (@SakanaAILabs)"
url: https://x.com/SakanaAILabs/status/2127383746383130663
source: X
published: 2026-11-30 12:46 UTC
saved: 2026-12-01
why: "X 点赞（批量导入）"
related_principles: []
status: 已整理
kind: 观点
topic: 学习与研究
roots: [regan-2026-continuous-memory-machines, darlow-2025-continuous-thought-machines, complementary-learning-systems, graves-2014-neural-turing-machines, schmidhuber-1992-fast-weights]
---

## 原文

From Continuous Thought to Continuous Memory

New Blog: https://t.co/PPMURerA9A

Memory is central to how humans learn. Last year, we introduced the CTM, an architecture that leverages neuron synchronization for computation. Here we push these ideas further, improving the CTM’s memory and ability to learn from experience.

The Continuous Memory Machine (CMM) maintains two memory stores. Short-term memory feeds Neuron-Level Models, small networks that learn how to activate based on recent activity. Long-term memory stores information needed for later. A Transformer updates both, acting as an expressive read-write and self-organization mechanism.

The CMM excels on tasks that require memory and adaptation, outperforming a suite of baselines from the Gated DeltaNet to the Differentiable Neural Computer, while maintaining the emergent reasoning patterns of the CTM.

The CMM emits interpretable memory strategies. Observing the CMM’s attention reveals when the model is storing to or pulling from long-term memory.

Alongside the CMM, we introduce the Plastic CTM, a CTM variant that uses neural synchronization to drive fast weight changes. The Plastic CTM demonstrates strong performance on in-context learning tasks and displays fundamentally different adaptation strategies when compared to existing fast weight architectures.

More broadly, we conduct the most comprehensive study of plastic RNNs to date, comparing 15 models across 5 different benchmarks. Analysis reveals that commonly used benchmarks are saturated and that some models fail to utilize plasticity. 

Across both projects, we want to better understand how recurrent networks use memory and develop new ways for them to retain and draw on past experience. We’re releasing the code and benchmarks from both studies so others can build on this work.

CMM Paper: https://t.co/k84uDC13a0
Plastic CTM Paper: https://t.co/lPhzO7N1gY 🐟

> 媒体：
> - https://video.twimg.com/amplify_video/2127383640158109696/vid/avc1/1080x1080/gdEoLOJd-eQXBktW.mp4?tag=29

## 溯源

- 核心主张：给循环网络配两个分开的记忆（短期的负责当下计算，长期的负责留存），由一个 Transformer 同时读写两边，需要记忆和适应的任务就做得更好；另一条路是让权重在使用时跟着神经元的同步活动即时变化
- 源知识：
  - [连续记忆机（CMM）](../roots/regan-2026-continuous-memory-machines.md) · 关系：直接源自 · 强弱：强。推文就是官方介绍这篇论文（和 Plastic CTM 论文）的帖子。论文表 1、表 2：迷宫整题正确率 61.6%（CTM 37.4%，但 3 次训练的波动达 ±35），20 个样本的回归 30.63%，只比 RMT 的 30.46% 高一点点
  - [连续思考机（CTM）](../roots/darlow-2025-continuous-thought-machines.md) · 关系：直接源自 · 强弱：强。推文明说是去年 CTM 的延伸；论文第 3.1 节说 CTM 只有短窗口、没有长期留存，CMM 就是补这一块
  - [互补学习系统理论（海马快记、皮层慢学）](../roots/complementary-learning-systems.md) · 关系：直接源自 · 强弱：强。博客和论文第 2.2 节明说受它启发：单一记忆没法既快速记新东西又稳定保住旧东西，所以要分成两套
  - [神经图灵机（给神经网络配外部记忆）](../roots/graves-2014-neural-turing-machines.md) · 关系：直接源自 · 强弱：强。论文第 2.1、3 节说 CMM 借用了“神经网络加外部记忆”这一支的长期记忆机制；推文拿来比的 Differentiable Neural Computer 就是它的后续版本
  - [快速权重（用一个网络即时改写另一个网络的权重）](../roots/schmidhuber-1992-fast-weights.md) · 关系：直接源自 · 强弱：强。对应推文后半段的 Plastic CTM：用神经元同步来驱动“快速权重”变化，博客把快速权重这一支追到 Schmidhuber 1992 和 Hinton、Plaut 1987
- 本质：这条新知识本质上是互补学习系统理论（大脑分快慢两套记忆）在循环神经网络结构设计上的应用
- 整理于：2026-12-20（第 13 轮）
