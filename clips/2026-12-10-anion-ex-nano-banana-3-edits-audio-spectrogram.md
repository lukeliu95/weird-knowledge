---
title: "个人试用：把录音画成频谱图，生图模型 Nano Banana 3 能照文字要求去噪、加鸟鸣、删掉一个词"
author: "anionex (@anion_ex)"
url: https://x.com/anion_ex/status/2130544415945216059
source: X
published: 2026-12-09 06:05 UTC
saved: 2026-12-10
why: "X 点赞（批量导入）"
related_principles: []
status: 已整理
kind: 观点
topic: 图像生成
roots: [gabeur-2026-image-generators-vision-learners, forsgren-2022-riffusion]
---

## 原文

什么叫 Nano Banana 3 可以直接编辑音频？？

我刚用 Nano Banana 3 这个生图模型试了一下，给它一张人声的频谱图，让它完成下面三个任务：

1. 去除录音中的白噪音
2. 加入鸟鸣
3. 删除一个词，前后自然衔接

居然全部完成了，还完成得很好🤯

全部用自然语言提的要求。没有任何额外训练。没有专用音频编辑模型。

我昨晚还提到，这个模型非常强大，"延续了 Vision Banana 工作的思路，拥有零样本做各种各样的视觉任务，例如分割、检测这类cv任务的能力"。现在看来，还是大大低估了它。

这是不仅仅要干掉整个视觉任务领域，还准备顺手干掉所有能把数据转换成图片来处理的领域🤯。如果声音的频谱图能编辑，那脑电图、地震波图、雷达信号图……等等呢

难道，只要能画成图，以后就能直接用图像生成模型来理解和编辑了？我觉得这真的太疯狂了

source: https://t.co/4YtwiRd5wu

https://t.co/qUIC2rWhSi

> 媒体：
> - https://video.twimg.com/amplify_video/2130543085709111296/vid/avc1/1920x1080/fFPH8FgxBK6vG-ki.mp4?tag=29

## 溯源

- 核心主张：把声音画成频谱图，通用生图模型不经专门训练，就能照文字要求去噪、加鸟鸣、删掉一个词；作者由此猜想，凡是能画成图的数据都可能这样处理
- 源知识：
  - [图像生成模型是通用视觉学习者（Vision Banana）](../roots/gabeur-2026-image-generators-vision-learners.md) · 关系：直接源自 · 强弱：强。作者点名说 Nano Banana 3 延续了 Vision Banana 的思路，就是这篇论文：把分割、深度估计等任务都改成“生成一张图”。论文只测了视觉任务，没有测声音；用到声音上是作者这边的延伸
  - [Riffusion：用生图模型画频谱图来生成音乐](../roots/forsgren-2022-riffusion.md) · 关系：相近 · 强弱：弱（模型复核通过）。同一个做法的前例：2022 年就有人把声音画成频谱图，交给生图模型处理，再转回声音。差别是 Riffusion 专门拿频谱图微调过 Stable Diffusion、用来生成音乐，这里直接用现成的通用模型来编辑
- 本质：这条新知识本质上是“换一种表示（声音画成图），就能借用别的领域练好的模型”在音频编辑上的应用
- 整理于：2026-12-20（第 13 轮）
