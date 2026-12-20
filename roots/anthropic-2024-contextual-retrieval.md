---
name_zh: "Anthropic 的上下文检索（给每个片段补一句背景再建索引）"
name_en: "Contextual Retrieval in AI Systems"
proposer: "Daniel Ford 等（Anthropic）"
year: "2024"
type: 研究报告
verified: true
---

# Anthropic 的上下文检索（给每个片段补一句背景再建索引）（Contextual Retrieval in AI Systems）

## 一句话

资料切成小段后会丢掉背景，检索就容易找错；先让模型给每段补一句“这段在讲什么”再建索引，检索失败率能降 49%，再加重排降 67%。文章开头另外提醒：资料不到 20 万 token 时，直接把全文放进提示词就行，不用检索。

## 原始出处

- Contextual Retrieval in AI Systems，Anthropic（致谢写明由 Daniel Ford 研究和撰写），2024-09-19；已读正文，https://www.anthropic.com/research/contextual-retrieval
- 争议：49% 和 67% 是 Anthropic 自测的检索失败率降幅，没有独立复现。“20 万 token 以内不用 RAG”是一句经验建议，文中没给对照数据。

## 更底层的源头

- [检索增强生成（RAG）](retrieval-augmented-generation.md) · 关系：直接源自
- [Claude 提示词缓存（固定内容只算一次全价）](anthropic-2024-prompt-caching.md) · 关系：直接源自

## 指向它的新知识

| 新知识 | 关系 | 强弱 |
|---|---|---|
| [Anthropic 2024 年的建议：资料在 20 万 token 以内，可以不用 RAG，全文放进提示词加缓存](../clips/2026-11-23-nasuvit-z-nasuvit-z-skip-rag-full-context-prompt-caching.md) | 直接源自 | 强 |
