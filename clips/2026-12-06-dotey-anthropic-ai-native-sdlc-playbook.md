---
title: "宝玉转述 Anthropic 的 AI 原生开发流程：写代码变快后，瓶颈移到计划、评审测试和部署"
author: "宝玉 (@dotey)"
url: https://x.com/dotey/status/2129327785533444505
source: X
published: 2026-12-05 21:31 UTC
saved: 2026-12-06
why: "X 点赞（批量导入）"
related_principles: []
status: 已整理
kind: 观点
topic: 编程智能体
roots: [claxton-2026-ai-native-sdlc-playbook, clinton-2026-securing-ai-native-sdlc, amdahls-law, theory-of-constraints, sheridan-1992-human-supervisory-control]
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

- 核心主张：AI 让写代码变得又快又便宜后，瓶颈移到两头仍按人的速度走的环节（计划、评审测试、部署），所以要改的是整个开发流程：各阶段靠提交到代码库的文档接力，连成一个环；软规矩写进 Skill，硬规矩用 Hook 强制；人负责定方向、验收、把关和盯着环转。
- 源知识：
  - [AI 原生软件开发流程手册（六个阶段连成一个环）](../roots/claxton-2026-ai-native-sdlc-playbook.md) · 关系：直接源自 · 强弱：强。帖子推荐的第一篇（Louis Claxton，2026-08-21，已读全文）。瓶颈移到写代码两头、每阶段提交一份文档交给下一阶段、流程变成环、Skill 是建议而 Hook 是强制，都在原文里。不同处：原文点名的瓶颈是计划、评审测试和部署；“设计”是宝玉自己加的。原文是给企业客户的做法指南，没有给出整套流程的效果数据。
  - [Anthropic 怎么保护自己的 AI 原生开发流程](../roots/clinton-2026-securing-ai-native-sdlc.md) · 关系：直接源自 · 强弱：强。帖子推荐的第二篇（Anthropic 副首席信息安全官 Jason Clinton，2026-07-21，已读全文）。它讲 Anthropic 自己：约 80% 合并的代码由 Claude 写，测试环节很快成了最痛的瓶颈，团队只能和人审代码一样快；受监管和最关键的代码仍由人审。数字都是公司自报。
  - [阿姆达尔定律](../roots/amdahls-law.md) · 关系：直接源自 · 强弱：强。第二篇开头明说：写代码快了，审查和安全流程跟不上就会成为瓶颈，括号里写的就是阿姆达尔定律。没加速的环节决定整体能快多少，和帖子“其他阶段就成了瓶颈”是同一个意思。依据在链接的文章里，帖子原文没写这个词。
  - [约束理论](../roots/theory-of-constraints.md) · 关系：相近 · 强弱：弱（模型复核通过）。约束理论说系统产出由最慢的一环决定，解决了一个瓶颈就去找下一个。帖子说的“写代码不再是瓶颈，别的阶段成了瓶颈，要跟着改”正是这一步。帖子和两篇文章都没引用 Goldratt，是推断。
  - [人类监督控制](../roots/sheridan-1992-human-supervisory-control.md) · 关系：相近 · 强弱：弱（模型复核通过）。帖子列的人的四件事（定方向、验收、把关、盯着环转并排除卡点），和监督控制里人做的计划、监控、必要时介入、从结果中学习对得上。帖子没有引用，是推断。
- 本质：这条新知识本质上是阿姆达尔定律和约束理论在软件开发流程上的应用：只加速写代码这一步，整体快不了多少，得接着改没加速的那几步。
- 整理于：2026-12-20（第 13 轮）
