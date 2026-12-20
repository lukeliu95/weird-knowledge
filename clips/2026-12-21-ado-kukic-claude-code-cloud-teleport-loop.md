---
title: "Claude Code 的本地加云端用法：本地做规划并推送，交给云端执行，再拉回本地收尾"
author: "Ado Kukic（Anthropic 开发者关系，@adocomplete）"
url: https://x.com/adocomplete/status/2134000754390171915
source: X
published: "2026-12-18 19:00 UTC"
saved: 2026-12-21
why: "探索日报：Luke 想看"
related_principles: []
status: 未整理
kind: 教程
topic: 编程智能体
roots: []
---

## 原文

作者的文字不转载（这个仓库是公开的），只存出处、链接和中文要点，原文看上面的链接。

- 读了多少：读了这串推文（同一作者连发 4 条），没有点开文档链接。

### 内容要点（模型概括，不是原文）

**两个命令**

| 命令 | 做什么 |
|---|---|
| `claude --cloud` | 从命令行在云端开一个完整的 Claude Code 会话 |
| `claude --teleport` | 把云端会话拉回自己的终端，对话和分支都跟着回来 |

**他的循环**：在本地做规划 → 把计划提交并推送 → 用 `--cloud` 交出去 → 用 `--teleport` 拉回来，自己收尾。

**要注意的**

- 每条 `--cloud` 命令都是单独的会话，从 GitHub 上的分支克隆，所以要先推送；没有远端仓库时会上传本地仓库，上限 100 MB
- 云端会话可以拉下来，正在本地跑的会话不能推上去
- 在网页、Claude 应用或任何登录过的电脑上，都能给云端会话继续发消息
- 要有带 Claude Code 的 Pro、Max、Ultra、Team 或 Enterprise 席位

**需要说清楚的边界**：作者是 Anthropic 员工，这串推文是产品介绍。

## 溯源

（整理时填写，存的时候留空）
