---
title: "MiniMax Code 研发负责人推荐 Claude Code 团队文章：最佳实践的重点从写提示词移到搭环境"
author: "RonnyHe (@Ronny_MiniMax)"
url: https://x.com/Ronny_MiniMax/status/2133925643406704652
source: X
published: 2026-12-18 14:01 UTC
saved: 2026-12-20
why: "X 点赞（批量导入）"
related_principles: []
status: 已整理
kind: 观点
topic: 编程智能体
roots: [hallie-2026-rethinking-claude-code-best-practices, cherny-2025-claude-code-best-practices, parasuraman-2000-levels-of-automation, defense-in-depth, principle-of-least-privilege]
---

## 原文

One MUST-READ article from Claude Code Team.

https://t.co/VPxwi3YqJa

## 溯源

- 核心主张：模型能自己连跑几小时以后，用好 Claude Code 的重点从“怎么写提示词”移到“怎么搭环境”：人退出的每个环节（指挥、批准、拦截、检查、开工）都要有东西接手，能反悔的交给模型，不能反悔的和必须做的检查交给不靠模型判断的硬规则。
- 源知识：
  - [重新思考 Claude Code 最佳实践（从写提示词到搭环境）](../roots/hallie-2026-rethinking-claude-code-best-practices.md) · 关系：直接源自 · 强弱：强。库里原文只有一句推荐加链接，核心主张依据的是链接的文章（Lydia Hallie，2026-12-16，已读全文），不在库里原文中。文章末尾的对照表写明：指挥交给模型，批准交给自动模式，拦截交给禁止规则和环境，检查交给测试、钩子、CI 和另一个新开的审查者。这是产品方的经验建议，没有整套做法的对照实验。
  - [Claude Code 最佳实践（给 Claude 一个验证自己工作的办法）](../roots/cherny-2025-claude-code-best-practices.md) · 关系：直接源自 · 强弱：强。依据在链接的文章里，不在库里原文：开头就说“我们的最佳实践今年变了很多”，并链接到旧版最佳实践的文档页；结尾说旧做法都还在，只是换了地方。旧版靠人写好提示词、守在旁边，新版靠环境。
  - [自动化的类型与等级模型](../roots/parasuraman-2000-levels-of-automation.md) · 关系：相近 · 强弱：弱（模型复核通过）。文章把人原来做的事拆成几项，分别决定交给谁、放到什么程度，标准是“错一次能不能撤回”。这和论文按功能分类定自动化等级、看出错代价来定级是同一思路。文章没有引用，是推断；依据在链接的文章里。
  - [纵深防御](../roots/defense-in-depth.md) · 关系：相近 · 强弱：弱（模型复核通过）。文章一层层叠防护：自动模式、禁止规则、沙箱、云端机器、钩子、CI、新开的审查者，并逐层说明会漏什么、由下一层兜住。文章没用这个词，是推断；依据在链接的文章里。
  - [最小权限原则](../roots/principle-of-least-privilege.md) · 关系：直接源自 · 强弱：弱（模型复核通过）。文章要求钥匙的权限给到最小、环境只让 Claude 碰到这次任务需要的东西，就是最小权限的做法。文章没点名这个原则；依据在链接的文章“Limit what can leave the machine”和结尾一节。
- 本质：这条新知识本质上是人从操作员变成监督者以后，把控制权分给模型、工具和环境，并用多层防护兜底，这套老思路在编程智能体上的应用。
- 整理于：2026-12-20（第 13 轮）
