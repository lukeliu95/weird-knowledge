---
name_zh: "MEMIT：一次改写模型里的几千条记忆"
name_en: "Mass-Editing Memory in a Transformer"
proposer: "Kevin Meng、Arnab Sen Sharma、Alex Andonian、Yonatan Belinkov、David Bau"
year: "2022"
type: 论文
verified: true
---

# MEMIT：一次改写模型里的几千条记忆（Mass-Editing Memory in a Transformer）

## 一句话

直接改语言模型中间几层前馈网络的权重，一次写进几千条事实，用来更新过时信息或补充专门知识，不用重新训练。

## 原始出处

- Mass-Editing Memory in a Transformer，Meng 等，arXiv:2210.07229（2022），ICLR 2023，https://arxiv.org/abs/2210.07229

## 更底层的源头

- [ROME：定位并改写 GPT 里的事实](meng-2022-rome.md) · 关系：直接源自

## 指向它的新知识

| 新知识 | 关系 | 强弱 |
|---|---|---|
| [改 Qwen4 的 n-gram 表来写入新知识：只改表能想起 92%，连后 4 层一起改才到 100%（发布方自测）](../clips/2026-12-06-rs-alonewolf-qwen4-ngram-table-knowledge-editing.md) | 相近 | 弱（模型复核通过） |
