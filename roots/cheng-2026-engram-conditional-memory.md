---
name_zh: "Engram：条件记忆（按词组查表取知识）"
name_en: "Conditional Memory via Scalable Lookup: A New Axis of Sparsity for Large Language Models"
proposer: "Xin Cheng、Rui Tian、Wangding Zeng、Damai Dai 等（北京大学、DeepSeek）"
year: "2026"
type: 论文
verified: true
---

# Engram：条件记忆（按词组查表取知识）（Conditional Memory via Scalable Lookup: A New Axis of Sparsity for Large Language Models）

## 一句话

给大模型加一张按相邻几个词直接查的向量表，固定搭配和人名地名这类死知识查表就行，省下层数去做推理；表可以放在普通内存里。

## 原始出处

- Conditional Memory via Scalable Lookup: A New Axis of Sparsity for Large Language Models，Cheng 等，arXiv:2601.07372（2026-01），ACL 2026，https://arxiv.org/abs/2601.07372
- On the Design of Qwen3.8-Next Architecture，Qwen Team，arXiv:2608.30320（2026-08-31，第 2.3 节用了 n-gram 嵌入并引 Engram），https://arxiv.org/abs/2608.30320
- 争议：把 n-gram 查表放进神经网络不是它首创，论文第 7 节列了 N-Grammer（2022）、OverEncoding 和 Byte Latent Transformer（2025）等；n-gram 模型本身追到 Shannon 1948。

## 更底层的源头

- [信息论](information-theory.md) · 关系：直接源自
- [混合专家](mixture-of-experts.md) · 关系：相近
- [哈希表（散列表）](hash-table.md) · 关系：相近

## 指向它的新知识

| 新知识 | 关系 | 强弱 |
|---|---|---|
| [改 Qwen4 的 n-gram 表来写入新知识：只改表能想起 92%，连后 4 层一起改才到 100%（发布方自测）](../clips/2026-12-06-rs-alonewolf-qwen4-ngram-table-knowledge-editing.md) | 直接源自 | 弱（模型复核通过） |
