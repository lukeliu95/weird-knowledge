---
title: "Anthropic 的 AI 原生开发生命周期：构建变便宜后瓶颈移到计划、设计、测试"
author: "宝玉 (@dotey)"
url: https://x.com/dotey/status/2129327785533444505
source: X
published: 2026-12-05 21:31 UTC
saved: 2026-12-06
why: "X 点赞（批量导入）"
related_principles: []
status: 未整理
kind: 观点
topic: 编程智能体
roots: []
---

## 原文

AI 原生开发，像 Anthropic 这样没什么历史包袱，Token 无限是摸索了很多经典实践的，其中软件生命周期相关的两篇推荐阅读：
《The AI-native SDLC playbook》
《How Anthropic secures its AI-native software development lifecycle》

在软件工程中，无论你采用瀑布模型还是敏捷开发，每个软件项目或者迭代都有一个生命周期：计划、设计、构建（编码）、测试、部署和维护。

以前构建是耗时最多成本最高的，但随着 AI 编程能力突飞猛进，构建成本大幅降低，时间也急剧缩短，但是其他阶段比如计划、设计、测试的时间并没有大幅缩短。

这意味着其他阶段就成了瓶颈，需要相应的作出改变。

Anthropic 的做法就是把整个周期接成一个环，每个阶段完成后通过文档和共享代码库传递给下一个阶段，让这个环能自动运转起来。

一些规则放在 Skill 里面让 AI 遵守，同时要有 Hooks 在关键阶段让脚本去强制验证，确保 AI 严格遵守文档的约束。

人的作用则变成了：
1. 定方向：决定做什么和怎么做
2. 验收：看 AI 做的结果对不对
3. 把关（背锅）：一些敏感或重要的操作（比如生产环境的部署）要人确认
4. 盯着环转的对不对：这个环的运转还是需要人盯着，有问题卡住了要及时排除，有问题也要调整。

《The AI-native SDLC playbook》https://t.co/w5Ca9PC6rs
《How Anthropic secures its AI-native software development lifecycle》
https://t.co/QSgQMGaFBU

> 媒体：
> - https://video.twimg.com/amplify_video/2129322536924037120/vid/avc1/1920x1080/PiNfUJ5puDf31_KO.mp4?tag=29
> - https://video.twimg.com/amplify_video/2129322574639230976/vid/avc1/1920x1080/aFooEYH33mMkgHNs.mp4?tag=29

## 溯源

