---
name_zh: "迷失在中间：语言模型如何使用长上下文"
name_en: "Lost in the Middle: How Language Models Use Long Contexts"
proposer: "Nelson F. Liu, Kevin Lin, John Hewitt, Ashwin Paranjape, Michele Bevilacqua, Fabio Petroni, Percy Liang"
year: "2024"
type: 论文
verified: true
---

# 迷失在中间：语言模型如何使用长上下文（Lost in the Middle: How Language Models Use Long Contexts）

## 一句话

相关信息放在长上下文的开头或结尾时模型用得最好，放在中间时表现明显下降，呈 U 形曲线；专门的长上下文模型也一样，上下文越长不等于用得越好。

## 原始出处

- Lost in the Middle: How Language Models Use Long Contexts, Nelson F. Liu 等, Transactions of the Association for Computational Linguistics 12:157–173, 2024，https://doi.org/10.1162/tacl_a_00638
- arXiv 版 2307.03172（2023-07），https://arxiv.org/abs/2307.03172

## 更底层的源头

- [系列位置效应（首因效应与近因效应）](serial-position-effect.md) · 关系：相近

## 指向它的新知识

| 新知识 | 关系 | 强弱 |
|---|---|---|
| [编程 agent 的经验记忆，难点不在找得准，而在存成什么样、什么时候给、给完就撤：修复率 24.9% 到 27.6%，成本降 17%，但对最强的模型反而有害](../clips/2026-10-22-chen-rem-experience-memory-coding-agents.md) | 直接源自 | 强 |
| [Anthropic 2024 年的建议：资料在 20 万 token 以内，可以不用 RAG，全文放进提示词加缓存](../clips/2026-11-23-nasuvit-z-nasuvit-z-skip-rag-full-context-prompt-caching.md) | 挑战 | 弱（模型复核通过） |
