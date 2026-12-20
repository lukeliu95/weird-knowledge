---
name_zh: "快速权重（用一个网络即时改写另一个网络的权重）"
name_en: "Learning to Control Fast-Weight Memories: An Alternative to Dynamic Recurrent Networks"
proposer: "Jürgen Schmidhuber"
year: "1992"
type: 论文
verified: true
---

# 快速权重（用一个网络即时改写另一个网络的权重）（Learning to Control Fast-Weight Memories: An Alternative to Dynamic Recurrent Networks）

## 一句话

权重不只在训练时变：慢网络学会在使用过程中随时改写快网络的权重，把刚看到的东西临时存在权重里。

## 原始出处

- Learning to Control Fast-Weight Memories: An Alternative to Dynamic Recurrent Networks，Schmidhuber，Neural Computation 4(1): 131–139，1992，https://doi.org/10.1162/neco.1992.4.1.131
- Linear Transformers Are Secretly Fast Weight Programmers，Schlag、Irie、Schmidhuber，2021（梳理了快速权重的来历），https://arxiv.org/abs/2102.11174
- 争议：“快速权重”的想法更早：von der Malsburg 1981、Feldman 1982、Hinton 与 Plaut 1987；Schmidhuber 1991～1992 年的贡献是让一个网络用梯度下降学会去改写另一个网络的快速权重（据 Schlag 等 2021 第 2 节，作者里有 Schmidhuber 本人）。

## 更底层的源头

- [赫布理论（一起放电的神经元连在一起）](hebbian-theory.md) · 关系：相近

## 指向它的新知识

| 新知识 | 关系 | 强弱 |
|---|---|---|
| [Sakana AI 从连续思考到连续记忆：CMM 与 Plastic CTM](../clips/2026-12-01-sakanaailabs-continuous-memory-machine-cmm.md) | 直接源自 | 强 |
