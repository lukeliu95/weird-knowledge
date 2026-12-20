---
name_zh: "连续记忆机（CMM）"
name_en: "Continuous Memory Machines"
proposer: "Ciaran Regan、Kai Arulkumaran、Luke Darlow、Stefania Druga、Sebastian Risi、Llion Jones（Sakana AI、筑波大学）"
year: "2026"
type: 论文
verified: true
---

# 连续记忆机（CMM）（Continuous Memory Machines）

## 一句话

给循环网络配两个分开的矩阵记忆：短期的跟踪刚才的神经活动，长期的存以后要用的信息，由一个 Transformer 同时更新、互相读写。

## 原始出处

- Continuous Memory Machines，Regan 等，arXiv:2610.07907（2026-10-06），NeurIPS 2026 PALM 研讨会，https://arxiv.org/abs/2610.07907
- From Continuous Thought to Continuous Memory，Sakana AI 官方博客（同时介绍 Plastic CTM），https://pub.sakana.ai/cmm/
- Differentiable Plastic Recurrent Neural Networks: A Systematic Evaluation，Regan 等，TMLR 2026（Plastic CTM 论文；OpenReview 打不开，只读了官方博客的介绍），https://openreview.net/forum?id=8z0trg6tku
- 争议：作者自报，只训练 3 次取平均；迷宫成绩波动很大（61.6%±35.0），图像分类和各基线基本打平，奇偶题多数模型都能做好；论文承认计算和内存开销更大、难并行训练。

## 更底层的源头

- [连续思考机（CTM）](darlow-2025-continuous-thought-machines.md) · 关系：直接源自
- [互补学习系统理论（海马快记、皮层慢学）](complementary-learning-systems.md) · 关系：直接源自
- [神经图灵机（给神经网络配外部记忆）](graves-2014-neural-turing-machines.md) · 关系：直接源自

## 指向它的新知识

| 新知识 | 关系 | 强弱 |
|---|---|---|
| [Sakana AI 从连续思考到连续记忆：CMM 与 Plastic CTM](../clips/2026-12-01-sakanaailabs-continuous-memory-machine-cmm.md) | 直接源自 | 强 |
