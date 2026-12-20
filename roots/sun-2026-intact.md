---
name_zh: "INTACT：不用搜索、从意图直接出动作的世界模型"
name_en: "INTACT: Isomorphic Intent-to-Action Learning for Search-Free World Models"
proposer: "Junhan Sun、Qizhao Geng 等，通讯作者 Hao Zhao、Guofeng Zhang（浙江大学、RoboParty Lab、清华 AIR）"
year: "2026"
type: 论文
verified: true
---

# INTACT：不用搜索、从意图直接出动作的世界模型（INTACT: Isomorphic Intent-to-Action Learning for Search-Free World Models）

## 一句话

训练世界模型时顺便学会“想要什么变化就该做什么动作”，用的时候看一眼目标图就直接给动作，不用试几千种候选；只在仿真里训练，搬到真机按铃成功率 60%。

## 原始出处

- INTACT: Isomorphic Intent-to-Action Learning for Search-Free World Models，Sun 等，arXiv:2607.26056（v1 2026-07-28；v2 2026-12-03 加了真机实验），https://arxiv.org/abs/2607.26056
- 争议：作者自报的预印本。真机只测了一个任务（Piper 双臂按铃，两种铃共 40 次成 24 次），训练用 1.6 万条仿真轨迹；主干 1803 万参数，另有 291 万参数的动作模块。

## 更底层的源头

- [通往自主机器智能之路](lecun-2022-autonomous-machine-intelligence.md) · 关系：直接源自
- [模仿学习（行为克隆）](imitation-learning.md) · 关系：相近

## 指向它的新知识

| 新知识 | 关系 | 强弱 |
|---|---|---|
| [网传“彻底解决 JEPA”的演示：据说 1800 万参数、十几条仿真轨迹就能零样本上真机，论文和代码都还没有](../clips/2026-12-15-maxforai-jepa-claim-18m-robot-zero-shot.md) | 相近 | 弱（模型复核通过） |
