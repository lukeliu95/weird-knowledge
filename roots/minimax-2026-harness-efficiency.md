---
name_zh: "MiniMax Code 技术报告：给智能体效率做外壳工程"
name_en: "MiniMax Code: Harness Engineering for Agent Efficiency"
proposer: "MiniMax Code 团队"
year: "2026"
type: 研究报告
verified: true
---

# MiniMax Code 技术报告：给智能体效率做外壳工程（MiniMax Code: Harness Engineering for Agent Efficiency）

## 一句话

把智能体效率定义成“验收通过的活 ÷ 消耗的稀缺资源”，分三层算：省 token、省人的注意力、攒能复用的能力；质量不能明显变差，省下来的才算数。

## 原始出处

- MiniMax Code: Harness Engineering for Agent Efficiency，arXiv:2612.13801，2026-12-08；读了第 1～3 节大部分、第 4.1～4.3 节、第 6～9 节和附录 D.2，https://arxiv.org/abs/2612.13801
- 代码仓库 MiniMax-AI/minimax-code（MIT 协议），https://github.com/MiniMax-AI/minimax-code
- 争议：厂商自测，没有独立复现。8 种外壳的对比用的是自家 M4 模型、自己从公开题库挑的 230 道题、只跑一遍、各用默认设置：MiniMax Code 57.59 分、每题 2068 万 token；Claude Code 58.18 分、4823 万；Codex 56.90 分、2131 万，和它只差 3%。前六名的分数差都在误差内，也没有事先定好“多差算差”的门槛，所以报告自己不把它算正式结论。省注意力的数字是用模拟用户的文字量换算的，不是真人计时；复用那一层没有实测回报。仓库里没找到 230 道题的清单和评测脚本。

## 更底层的源头

- [外壳工程（agent = 模型 + 外壳）](harness-engineering.md) · 关系：直接源自
- [绿色 AI（把效率和准确率一起当评价标准）](schwartz-2020-green-ai.md) · 关系：直接源自
- [阿姆达尔定律](amdahls-law.md) · 关系：直接源自
- [帕累托效率（帕累托改进）](pareto-efficiency.md) · 关系：直接源自
- [迷失在中间：语言模型如何使用长上下文](liu-2024-lost-in-the-middle.md) · 关系：直接源自

## 指向它的新知识

| 新知识 | 关系 | 强弱 |
|---|---|---|
| [MiniMax：用数学给 agent harness 建模，把效率当优化目标并开源](../clips/2026-12-10-ronny-minimax-minimax-harness-efficiency-math-model.md) | 直接源自 | 强 |
