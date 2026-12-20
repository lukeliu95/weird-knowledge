---
title: "MiniMax：用数学给 agent harness 建模，把效率当优化目标并开源"
author: "RonnyHe (@Ronny_MiniMax)"
url: https://x.com/Ronny_MiniMax/status/2130482283371172325
source: X
published: 2026-12-09 01:58 UTC
saved: 2026-12-10
why: "X 点赞（批量导入）"
related_principles: []
status: 已整理
kind: 观点
topic: Agent 与 Skill
roots: [minimax-2026-harness-efficiency, harness-engineering, schwartz-2020-green-ai, amdahls-law, pareto-efficiency]
---

## 原文

An agent harness isn’t a wrapper — it’s rigorous experimental science.
That’s why we modeled the harness mathematically and made efficiency the optimization target: better token economics, less attention spent, value that compounds. Code & report are open source. Let’s chase the ultimate harness efficiency together.
https://t.co/SuubXdr6c8

> 媒体：
> - https://pbs.twimg.com/media/HZD-VxXa4AADh9o.jpg

## 溯源

- 核心主张：智能体外壳（harness）不是薄薄一层包装，可以当实验科学来做：把效率写成“验收通过的活 ÷ 消耗的稀缺资源”，在质量不明显变差的前提下，分别去省 token、省人的注意力、攒可复用的能力。
- 源知识：
  - [MiniMax Code 技术报告：给智能体效率做外壳工程](../roots/minimax-2026-harness-efficiency.md) · 关系：直接源自 · 强弱：强。帖子链接就是这份技术报告，配图是报告的图 1。公式在第 2 节：效率等于通过验收的任务量除以资源消耗，没通过的任务也算成本；并规定质量下降超过 5 个点就不算优化。有实测：同一个 M4 模型换 8 种外壳跑 230 道题，比 Claude Code 少用 57% token，低 0.59 分（差距在误差内）。但这是厂商自测、自己选题、只跑一遍，用的也是自家模型；比 Codex 只少 3%。注意力是用模拟用户换算的，没给真人计时；复用那层还没有实测。
  - [外壳工程（agent = 模型 + 外壳）](../roots/harness-engineering.md) · 关系：直接源自 · 强弱：强。“外壳不是包装”和报告标题里的 Harness Engineering 用的就是这套说法，报告也引用了 OpenAI 的 Lopopolo 2026 年同名文章。新东西是给它加了可以算的效率公式和质量门槛。
  - [绿色 AI（把效率和准确率一起当评价标准）](../roots/schwartz-2020-green-ai.md) · 关系：直接源自 · 强弱：强。报告第 1.1 节明说跟随 Schwartz 等人（2020）的主张：成本要和质量一起当成正式结果来报。报告把“成本”从算力扩大到人的注意力和可复用的能力。依据在报告里，帖子原文没写。
  - [阿姆达尔定律](../roots/amdahls-law.md) · 关系：直接源自 · 强弱：强。报告第 2.2 节式 7 明说按阿姆达尔定律给“省注意力”封了顶：任务之间来回切换的时间全省掉，提升也不会超过原来专注时间占比的倒数。依据在报告里，帖子原文没写。
  - [帕累托效率（帕累托改进）](../roots/pareto-efficiency.md) · 关系：直接源自 · 强弱：强。报告用帕累托前沿来判断好坏：没有别的外壳能用更少 token 拿到更高分。依据在帖子配图（b）和报告第 6.5 节。前沿是单次运行观察到的，pi 也在前沿上（token 更少、分数更低）。
- 本质：这条新知识本质上是“成本和质量一起算”的效率评估方法在智能体外壳上的应用：模型定能不能做成，外壳定做成一件事要花多少。
- 整理于：2026-12-20（第 13 轮）
