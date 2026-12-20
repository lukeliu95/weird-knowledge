---
title: "No Slop UI：把反复对 agent 唠叨的界面修改意见写成一个 skill，并放出盲测对比"
author: "Leo Stehlik"
url: https://no-slop-ui.dev/
source: 网页
published: "未知（Show HN 2026-12-12）"
saved: 2026-12-21
why: "探索日报：Luke 想看"
related_principles: []
status: 未整理
kind: 工具
topic: 设计与前端
roots: []
---

## 原文

作者的文字不转载（这个仓库是公开的），只存出处、链接和中文要点，原文看上面的链接。

- 读了多少：读了首页全文，没有读 GitHub 上的 skill 正文，也没有做那个盲测。代码：[LeoStehlik/no-slop-ui](https://github.com/LeoStehlik/no-slop-ui)（作者名取自仓库地址，网站没署名）

### 内容要点（模型概括，不是原文）

**是什么**：给 Claude Code、Codex 等用的前端设计 skill。作者发现自己总在对 agent 提同样的修改意见，就把它们写成了 skill。

**它管什么**（从首页例子看）

- 先问用户要在这一屏找到什么。例子是"哪个发布被卡住、谁负责、卡在哪"，原来的卡片版一屏只放得下 3 个，要找的排在第 5；改成表格，8 个都放得下
- 保留好用的部分（比如筛选），只做最小的改动
- 桌面和手机都要看，用同样的数据对比前后
- "请求失败"和"列表是空的"要给不同的提示

**盲测**：同一个排班页面，让两个 skill（它和 Taste Skill）各做一遍，访客先试着找到缺人的班次，再揭晓是谁做的。

**需要说清楚的边界**：首页的前后对比包含作者自己动手改的部分，只有盲测那组是 skill 一次做出来的；首页没给盲测的统计结果。

## 溯源

（整理时填写，存的时候留空）
