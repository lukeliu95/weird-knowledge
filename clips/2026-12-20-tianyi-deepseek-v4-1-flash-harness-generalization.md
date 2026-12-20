---
title: "DeepSeek V4.1 Flash 为什么用 Claude Code 跑分：想展示模型在不同 Harness 上的泛化"
author: "Tianyi Cui (@tianyi)"
url: https://x.com/tianyi/status/2133951673626144982
source: X
published: 2026-12-18 15:45 UTC
saved: 2026-12-20
why: "X 点赞（批量导入）"
related_principles: []
status: 未整理
kind:
topic:
roots: []
---

## 原文

最近总有人问我：为啥 DeepSeek V4.1 Flash 1214 模型发布时报告的 benchmark 跑分是用 Claude Code 跑的而不是用 DeepSeek Harness 跑的呢？

答案很简单：其实分数没啥本质区别（可以自己测下）。但我们想要展示出模型在不同 Harness 上优异的泛化表现，我们的通用模型并不是只适配自家 Harness。

我们认为，训练模型在不同 Harness 上泛化的能力，有助于训练出更好的模型。DeepSeek 模型会不断提升泛化性，始终支持所有的主流 Agent Harness，做可良好支持所有 AI 应用的通用模型，绝对不会像某些模型一样只适配自家的 Harness 产品。

> 媒体：
> - https://pbs.twimg.com/media/HZ0_6eTaQAAcWLl.jpg

## 溯源

