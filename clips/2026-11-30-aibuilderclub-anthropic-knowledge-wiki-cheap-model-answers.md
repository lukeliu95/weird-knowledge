---
title: "Anthropic 开源 Knowledge Wiki：先让 agent 读一遍文档建知识库，再让便宜模型回答"
author: "AI Builder Club (@aibuilderclub_)"
url: https://x.com/aibuilderclub_/status/2126891549716090955
source: X
published: 2026-11-29 04:10 UTC
saved: 2026-11-30
why: "X 点赞（批量导入）"
related_principles: []
status: 未整理
kind: 观点
topic: Agent 与 Skill
roots: []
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

