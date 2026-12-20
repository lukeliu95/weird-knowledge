---
name_zh: "LLM Wiki（让大模型替你维护一份维基）"
name_en: "LLM Wiki"
proposer: "Andrej Karpathy"
year: "2026"
type: 方法论
verified: true
---

# LLM Wiki（让大模型替你维护一份维基）（LLM Wiki）

## 一句话

别让大模型每次提问都从原文重新找，而是让它把每份新资料读进一份互相链接的 Markdown 维基，更新旧页、标出矛盾；知识编译一次、持续更新，越攒越厚。

## 原始出处

- LLM Wiki（llm-wiki.md），Andrej Karpathy，GitHub Gist，2026-04-04，https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
- 争议：这是一份想法说明，没有测试数据。文中说约 100 份资料、几百页的规模下，靠目录页就够用，不需要向量检索，这是他自己的使用感受。

## 更底层的源头

- [Memex（私人资料的联想索引机）](bush-1945-memex.md) · 关系：直接源自
- [检索增强生成（RAG）](retrieval-augmented-generation.md) · 关系：相近
- [知识编译（重活离线做完，提问时就快）](darwiche-2002-knowledge-compilation-map.md) · 关系：相近

## 指向它的新知识

| 新知识 | 关系 | 强弱 |
|---|---|---|
| [Anthropic 开源 Knowledge Wiki：先让 agent 读一遍文档建知识库，再让便宜模型回答](../clips/2026-11-30-aibuilderclub-anthropic-knowledge-wiki-cheap-model-answers.md) | 相近 | 弱（模型复核通过） |
