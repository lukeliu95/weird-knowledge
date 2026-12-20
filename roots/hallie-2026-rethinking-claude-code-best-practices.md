---
name_zh: "重新思考 Claude Code 最佳实践（从写提示词到搭环境）"
name_en: "Rethinking Claude Code best practices"
proposer: "Lydia Hallie（Anthropic Claude Code 团队）"
year: "2026"
type: 方法论
verified: true
---

# 重新思考 Claude Code 最佳实践（从写提示词到搭环境）（Rethinking Claude Code best practices）

## 一句话

模型能自己连跑几小时后，该花心思的是环境：删掉过时的叮嘱，让自动模式批准日常命令，不能反悔的事用禁止规则拦，检查用钩子和 CI 强制跑，再让一个新开的 Claude 先审一遍。

## 原始出处

- Rethinking Claude Code best practices，Lydia Hallie，claude.dev 博客，2026-12-16；已读全文，https://claude.dev/blog/rethinking-claude-code-best-practices/
- 文中引用的自动模式对照研究，Anthropic，2026-08-07，https://claude.com/resources/articles/auto-mode-default-in-claude-code
- 争议：产品方自己写的经验建议，整套做法没有对照实验。文中唯一的对照数据来自 Anthropic 自己的研究：1053 名付费测试者只拦下约 14% 的危险命令，自动模式拦下 89%；危险命令是故意放进去的，文章也说明这不代表平时漏过多少。文章明说：沙箱不算安全边界，自动模式不能完全消除风险，云端 Project 线程不读仓库里的禁止规则和钩子。

## 更底层的源头

- [Claude Code 最佳实践（给 Claude 一个验证自己工作的办法）](cherny-2025-claude-code-best-practices.md) · 关系：直接源自
- [Claude Code 团队怎么审代码（七层检查、少量人工）](osmani-2026-claude-code-code-review.md) · 关系：直接源自
- [自动化的类型与等级模型](parasuraman-2000-levels-of-automation.md) · 关系：相近
- [纵深防御](defense-in-depth.md) · 关系：相近

## 指向它的新知识

| 新知识 | 关系 | 强弱 |
|---|---|---|
| [MiniMax Code 研发负责人推荐 Claude Code 团队文章：最佳实践的重点从写提示词移到搭环境](../clips/2026-12-20-ronny-minimax-rethinking-claude-code-best-practices.md) | 直接源自 | 强 |
