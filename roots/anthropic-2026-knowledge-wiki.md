---
name_zh: "Anthropic Knowledge Wiki（先读一遍建知识库，再让小模型回答）"
name_en: "Knowledge wiki with a dynamic workflow (claude-quickstarts)"
proposer: "Anthropic（claude-quickstarts 仓库）"
year: "2026"
type: 方法论
verified: true
---

# Anthropic Knowledge Wiki（先读一遍建知识库，再让小模型回答）（Knowledge wiki with a dynamic workflow (claude-quickstarts)）

## 一句话

让一组 agent 把文档读一遍，整理成互相链接的 Markdown 页面：每条事实带出处，文档之间说法不一就两边都留着；以后小模型只读这份知识库来回答。

## 原始出处

- Knowledge wiki with a dynamic workflow，README 和笔记本，anthropics/claude-quickstarts，2026-08-03 首发、2026-11-06 改版；已读说明和笔记本文字，https://github.com/anthropics/claude-quickstarts/tree/main/managed-agents/knowledge-wiki
- 争议：成绩是 Anthropic 自测：一桩并购案的 8 份 SEC 文件、21 道题、27 次运行，两个模型当评委；题目和答案没有放进仓库。Haiku 5.5 读 wiki 91.9±0.7 分、每答 0.0056 美元；Sonnet 5.5 搜原文 92.8±0.5 分、0.086 美元；Haiku 5.5 搜原文 88.9±0.6 分、0.0066 美元。建库平均约 19 美元，约 240 问回本。作者写明的毛病：多个 agent 同写一页，最忙的那页约 5% 的行会丢内容；有新文档要重新建库。

## 更底层的源头

- [LLM Wiki（让大模型替你维护一份维基）](karpathy-2026-llm-wiki.md) · 关系：相近
- [知识编译（重活离线做完，提问时就快）](darwiche-2002-knowledge-compilation-map.md) · 关系：相近
- [检索增强生成（RAG）](retrieval-augmented-generation.md) · 关系：相近

## 指向它的新知识

| 新知识 | 关系 | 强弱 |
|---|---|---|
| [Anthropic 开源 Knowledge Wiki：先让 agent 读一遍文档建知识库，再让便宜模型回答](../clips/2026-11-30-aibuilderclub-anthropic-knowledge-wiki-cheap-model-answers.md) | 直接源自 | 强 |
