---
title: "Anthropic 开源 Knowledge Wiki：先让 agent 读一遍文档建知识库，再让便宜模型回答"
author: "AI Builder Club (@aibuilderclub_)"
url: https://x.com/aibuilderclub_/status/2126891549716090955
source: X
published: 2026-11-29 04:10 UTC
saved: 2026-11-30
why: "X 点赞（批量导入）"
related_principles: []
status: 已整理
kind: 观点
topic: Agent 与 Skill
roots: [anthropic-2026-knowledge-wiki, karpathy-2026-llm-wiki, darwiche-2002-knowledge-compilation-map, edge-2024-graph-rag]
---

## 原文

Anthropic open-sourced a knowledge base pattern called Knowledge Wiki.

You let an agent read your documents once. It pulls out the facts, checks them against each other, and files them into linked Markdown pages. Every fact keeps its source, and when two docs disagree, the wiki records the conflict.

After that, Haiku answers questions from the wiki and skips the raw files.

In Anthropic's benchmark, Haiku with the wiki scored within a point of Sonnet searching the raw docs, at about 1/15 the cost per answer.

If your agents field repeat questions over docs that rarely change, pay for the reading once and let a cheaper model answer.

https://t.co/uEX0Ih40cZ

> 媒体：
> - https://pbs.twimg.com/media/HYQ8lZdasAA_ys4.jpg

## 溯源

- 核心主张：资料不常变、又会被反复问时，先花一次钱让 agent 把文档读完，整理成带出处、保留矛盾的互链 Markdown 知识库，之后让便宜的小模型只读知识库来回答。
- 源知识：
  - [Anthropic Knowledge Wiki（先读一遍建知识库，再让小模型回答）](../roots/anthropic-2026-knowledge-wiki.md) · 关系：直接源自 · 强弱：强。帖子链接就是这个开源教程，数字对得上：Haiku 5.5 读 wiki 得 91.9 分、每答 0.0056 美元，Sonnet 5.5 搜原文得 92.8 分、每答 0.086 美元。测试条件是 Anthropic 自测、一桩并购案的 8 份 SEC 文件、21 道题（题和答案没放进仓库）、两个模型当评委。“1/15”不含约 19 美元建库费，约 240 个问题才回本；而且大头来自换小模型：Haiku 直接搜原文每答也只要 0.0066 美元（88.9 分），wiki 主要是补回 3 分。
  - [LLM Wiki（让大模型替你维护一份维基）](../roots/karpathy-2026-llm-wiki.md) · 关系：相近 · 强弱：弱（模型复核通过）。Karpathy 2026 年 4 月的 LLM Wiki 是同一个做法：LLM 先把资料读进互链的 Markdown 维基，标出新旧说法的矛盾，“编译一次”，不用每次提问都从原文重新推。比 Anthropic 这个教程早约四个月。教程的说明和笔记本里都没提 Karpathy，是推断。
  - [知识编译（重活离线做完，提问时就快）](../roots/darwiche-2002-knowledge-compilation-map.md) · 关系：相近 · 强弱：弱（模型复核通过）。“先付一次读的钱，之后每问都便宜”就是知识编译的思路：把重活推到离线阶段，成本摊到所有在线提问上（论文第 1 节）。教程算的“约 240 个问题回本”正是这笔摊销账。论文讲的是逻辑公式，不是文档，帖子也没引用。
  - [从局部到全局：GraphRAG](../roots/edge-2024-graph-rag.md) · 关系：相近 · 强弱：弱（模型复核通过）。GraphRAG 也是建索引时先让大模型读完文档、抽出实体和关系并写好摘要，提问时用整理好的东西回答。区别是它存成图谱，这里存成带出处的 Markdown 页面。帖子和教程没提。
- 本质：这条新知识本质上是“知识编译”在 agent 问答上的应用：把贵的阅读和对账一次做完，摊到以后每次提问上，提问时就能换成便宜模型。
- 整理于：2026-12-20（第 13 轮）
