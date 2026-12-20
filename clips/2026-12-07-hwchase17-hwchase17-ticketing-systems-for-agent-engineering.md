---
title: "Harrison Chase：工单系统能帮智能体解决规格与验收、等人批准、长任务记状态三类难题"
author: "Harrison Chase (@hwchase17)"
url: https://x.com/hwchase17/status/2129260263098679585
source: X
published: 2026-12-05 17:03 UTC
saved: 2026-12-07
why: "X 点赞（批量导入）"
related_principles: []
status: 已整理
kind: 观点
topic: Agent 与 Skill
roots: [human-in-the-loop, winograd-1987-language-action-perspective, bertram-2010-social-nature-issue-tracking, young-2025-long-running-agent-harness]
---

## 原文

Ticketing systems sound boring and legacy, but they solve some of the hardest problems in agent engineering:

1/ Human → Agent: evals and specs
2/ Agent → Human: async HITL
3/ Agent → Agent: long-horizon state https://t.co/cnQ8WjDm6R

## 溯源

- 核心主张：工单系统可以当人和智能体之间的沟通工具：人给智能体开单，写清要做什么、怎样算完成；智能体给人开单，异步等批准和帮忙；智能体给自己或子智能体开单，把长任务的进度记在上下文之外。
- 源知识：
  - [人在环中](../roots/human-in-the-loop.md) · 关系：直接源自 · 强弱：强。原文第 2 点直接写了 async HITL（异步的人在环中）：智能体一直在后台跑，遇到发邮件这类敏感动作就开一张单等人批，不用人守着。例子是 LangChain 自己的销售智能体（依据在帖子链接的长文里）。
  - [语言—行动视角（协作就是请求、承诺、完成、认可）](../roots/winograd-1987-language-action-perspective.md) · 关系：相近 · 强弱：弱（模型复核通过）。Winograd 把协作看成一串“请求、承诺、报告完成、对方认可”，每个请求都带着“满足条件”，没满足就退回去。这正好对应工单的开单、接单、关单，也解释了第 1 点：开单逼着人写清怎样算完成，这就是给智能体的规格和验收标准。作者没有引用，是推断。
  - [沟通、协作与 bug：小团队里工单系统的社会性](../roots/bertram-2010-social-nature-issue-tracking.md) · 关系：相近 · 强弱：弱（模型复核通过）。这项定性研究发现，工单系统不只是记 bug 的数据库，还是团队沟通和协调的中心，连坐在一起的小团队也靠它沟通。作者在链接的长文里说的“工单本来就是帮公司里的人沟通的，所以也适合智能体”是同一判断，把对象从人换成了智能体。作者没有引用。
  - [长时间运行 agent 的有效 harness](../roots/young-2025-long-running-agent-harness.md) · 关系：相近 · 强弱：弱（模型复核通过）。第 3 点“长任务状态”和 Anthropic 这篇的做法是同一机制：把功能清单、进度写在上下文外面的文件里，下一个会话读了接着做。这里只是换成了工单。作者没有引用。
- 本质：这条新知识本质上是“请求—承诺—完成—认可”这套人类协作流程在人机协作和多智能体协作上的应用：把约定和进度放到一个大家都看得见的地方，不放在某一方的脑子或上下文里。
- 整理于：2026-12-20（第 13 轮）
