---
title: "Redis 之父给 DeepSeek V4.1 Flash 做适配：128GB 内存的 MacBook 能跑 467GiB 的模型"
author: "阿黄的碎碎念 (@ahuangchat)"
url: https://x.com/ahuangchat/status/2133827104198508664
source: X
published: 2026-12-18 07:30 UTC
saved: 2026-12-20
why: "X 点赞（批量导入）"
related_principles: []
status: 已归档
kind: 工具
topic: 模型与本地部署
roots: []
---

## 原文

Redis 之父又来给 DeepSeek 修高速公路了。

12月14日，DeepSeek 更新了 V4.1 Flash 1214 版本。

不到一天，Redis 之父 antirez 就完成了新模型的适配，还发现新版模型对2-bit量化的耐受能力明显增强。

12月16日，他又分享了自己的实测结果：

利用 DwarfStar 推理引擎和 SSD 流式加载，一台128GB内存的 MacBook，已经可以运行体积高达467GiB的模型文件。

用他的话说，只要你不赶时间，你的电脑里就有一个真正高级的 Coding Agent。

我觉得 DeepSeek 最厉害的地方，不仅是模型本身，而是有一群世界顶级程序员自发地围绕它建设生态。

人家模型刚更新，Redis 之父连夜修路。

这排面确实可以。😂

GitHub：https://t.co/jzPujjBqYV

## 溯源

