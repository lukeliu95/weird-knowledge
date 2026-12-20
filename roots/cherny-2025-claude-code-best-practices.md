---
name_zh: "Claude Code 最佳实践（给 Claude 一个验证自己工作的办法）"
name_en: "Claude Code: Best practices for agentic coding"
proposer: "Boris Cherny（Anthropic）"
year: "2025"
type: 方法论
verified: true
---

# Claude Code 最佳实践（给 Claude 一个验证自己工作的办法）（Claude Code: Best practices for agentic coding）

## 一句话

用 Claude Code 做事，最关键的是给它一个能自己运行的检查（测试、构建、截图对比），让它做完、跑检查、看结果、再改，直到通过；配合“先探索、再规划、后写代码”（计划模式）和多个 Claude 互相审查。

## 原始出处

- Claude Code: Best practices for agentic coding, Boris Cherny, Anthropic Engineering, 2025-04-18（互联网档案馆存档），http://web.archive.org/web/20250502205533/https://www.anthropic.com/engineering/claude-code-best-practices
- Best practices for Claude Code, Claude Code 官方文档（原文章网址现在跳转到这里，持续更新），https://code.claude.com/docs/en/best-practices
- 争议：2025 年原文的说法是“Claude 有明确的迭代目标（视觉稿、测试用例）时表现最好”，并推荐测试驱动开发；“Give Claude a way to verify its work”“the loop closes on its own”这些原话出自后来更新、不再署名的官方文档。

## 更底层的源头

- [测试驱动开发](test-driven-development.md) · 关系：直接源自
- [反馈](feedback.md) · 关系：相近

## 指向它的新知识

| 新知识 | 关系 | 强弱 |
|---|---|---|
| [Anthropic：让模型验证自己的输出](../clips/2026-10-18-0xcodez-anthropic-agent-loop-self-verify.md) | 直接源自 | 强 |
| [Claude Code之父的三条心得](../clips/2026-10-18-ayi-ainotes-boris-cherny-workflow-three-rules.md) | 直接源自 | 强 |
| [Astra 电脑操作让验收成闭环](../clips/2026-10-18-dotey-astra-computer-use-acceptance-loop.md) | 相近 | 弱（模型复核通过） |
| [yetone 用 3 个 /loop 循环让 Claude Code 自己维护 Magpie](../clips/2026-10-18-dotey-yetone-magpie-three-loops-workflow.md) | 相近 | 弱（模型复核通过） |
| [把 Claude Code 分成"司令官"和"部下"自主跑开发：主会话 Opus 只管计划、分工、验证、记录，实现、审查、调研交给 Sonnet / Haiku 的 subagent，用定义文件的工具栏和模型栏硬性限权](../clips/2026-10-25-xin-tech-commander-subordinate-agent-roles.md) | 直接源自 | 强 |
| [把 AI Coding 经验沉淀成给 Agent 复用的最佳实践](../clips/2026-10-29-hitw93-ai-coding-best-practice-rules.md) | 相近 | 弱（模型复核通过） |
| [Tw93 把 AI 编程习惯写成 20 条规则（英文版）](../clips/2026-10-30-hitw93-twenty-ai-coding-rules-english.md) | 相近 | 弱（模型复核通过） |
| [Magpie 三循环开发：把用户反馈、验收与复盘接在一起（转述）](../clips/2026-11-10-xulijian1994-magpie-three-loops-auto-dev-workflow.md) | 相近 | 弱（模型复核通过） |
| [MiniMax Code 研发负责人推荐 Claude Code 团队文章：最佳实践的重点从写提示词移到搭环境](../clips/2026-12-20-ronny-minimax-rethinking-claude-code-best-practices.md) | 直接源自 | 强 |
