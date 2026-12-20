---
name_zh: "检索还是长上下文：全面比较与混合做法"
name_en: "Retrieval Augmented Generation or Long-Context LLMs? A Comprehensive Study and Hybrid Approach"
proposer: "Zhuowan Li、Cheng Li、Mingyang Zhang、Qiaozhu Mei、Michael Bendersky"
year: "2024"
type: 论文
verified: true
---

# 检索还是长上下文：全面比较与混合做法（Retrieval Augmented Generation or Long-Context LLMs? A Comprehensive Study and Hybrid Approach）

## 一句话

资源够的时候，把全文直接给模型，平均比先检索再回答更准；但检索便宜得多。所以可以先用检索试答，模型觉得答不了再读全文。

## 原始出处

- Retrieval Augmented Generation or Long-Context LLMs? A Comprehensive Study and Hybrid Approach，Zhuowan Li 等，arXiv:2407.16833，2024（EMNLP 2024 industry track）；只读了摘要，https://arxiv.org/abs/2407.16833
- 争议：只读了摘要。测的是 Gemini-1.5、GPT-4 那一代模型。

## 更底层的源头

- [检索增强生成（RAG）](retrieval-augmented-generation.md) · 关系：直接源自

## 指向它的新知识

| 新知识 | 关系 | 强弱 |
|---|---|---|
| [Anthropic 2024 年的建议：资料在 20 万 token 以内，可以不用 RAG，全文放进提示词加缓存](../clips/2026-11-23-nasuvit-z-nasuvit-z-skip-rag-full-context-prompt-caching.md) | 相近 | 弱（模型复核通过） |
