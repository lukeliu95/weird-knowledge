---
name_zh: "Claude 提示词缓存（固定内容只算一次全价）"
name_en: "Prompt caching with Claude"
proposer: "Anthropic"
year: "2024"
type: 方法论
verified: true
---

# Claude 提示词缓存（固定内容只算一次全价）（Prompt caching with Claude）

## 一句话

每次提问都要重发的那段固定内容（比如整本书、长说明），第一次存起来，之后按一成价读取：成本最多省 90%，长提示词的延迟最多降 85%。

## 原始出处

- Prompt caching with Claude，Anthropic 公告，2024-08-14（互联网档案馆 2024-09-01 存档），http://web.archive.org/web/20240901085716/https://www.anthropic.com/news/prompt-caching
- Prompt caching，Claude 开发者文档（现行价格和有效期），https://platform.claude.com/docs/en/build-with-claude/prompt-caching
- 争议：“最多”是厂商给的上限：公告例子里，10 万 token 的书省 90% 成本、79% 延迟；1 万 token 的多例提示只省 31% 延迟。写入缓存比普通输入贵 25%，默认只保留 5 分钟。缓存前缀的做法不是 Anthropic 独有。公告现在的网页把日期显示成 2025-08-14，原始日期以存档为准。

## 更底层的源头

- [SGLang 与 RadixAttention（跨调用复用 KV 缓存）](zheng-2024-sglang.md) · 关系：相近
- [存储层次（缓存）](memory-hierarchy.md) · 关系：相近

## 指向它的新知识

| 新知识 | 关系 | 强弱 |
|---|---|---|
| [Anthropic 2024 年的建议：资料在 20 万 token 以内，可以不用 RAG，全文放进提示词加缓存](../clips/2026-11-23-nasuvit-z-nasuvit-z-skip-rag-full-context-prompt-caching.md) | 直接源自 | 强 |
