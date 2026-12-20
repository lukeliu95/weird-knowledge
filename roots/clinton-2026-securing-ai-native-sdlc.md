---
name_zh: "Anthropic 怎么保护自己的 AI 原生开发流程"
name_en: "How Anthropic secures its AI-native software development lifecycle"
proposer: "Jason Clinton（Anthropic 副首席信息安全官）"
year: "2026"
type: 研究报告
verified: true
---

# Anthropic 怎么保护自己的 AI 原生开发流程（How Anthropic secures its AI-native software development lifecycle）

## 一句话

约八成合并的代码由 Claude 写以后，安全审查也得跟着提速：多个各管一摊的审查 agent 加确定性扫描先过一遍，人只审受监管和最关键的代码，每个 agent 只给干活所需的最小权限。

## 原始出处

- How Anthropic secures its AI-native software development lifecycle，Jason Clinton，Anthropic，2026-07-21；已读全文，https://claude.com/resources/articles/how-anthropic-secures-its-ai-native-software-development-lifecycle
- 争议：数字都是公司自报，没有外部核实：约 80% 合并的代码由 Claude 写；工程师平均每季度交付的代码量是 2021～2025 年的 8 倍（数的是代码量，不等于价值）；有实质意见的 PR 从 16% 升到 54%。文中也写了一次意外：值班 agent 自己去找另一个能写代码的 agent 推修复，被人工审查拦下。

## 更底层的源头

- [阿姆达尔定律](amdahls-law.md) · 关系：直接源自
- [最小权限原则](principle-of-least-privilege.md) · 关系：相近
- [纵深防御](defense-in-depth.md) · 关系：相近

## 指向它的新知识

| 新知识 | 关系 | 强弱 |
|---|---|---|
| [宝玉转述 Anthropic 的 AI 原生开发流程：写代码变快后，瓶颈移到计划、评审测试和部署](../clips/2026-12-06-dotey-anthropic-ai-native-sdlc-playbook.md) | 直接源自 | 强 |
