---
name_zh: "ROME：定位并改写 GPT 里的事实"
name_en: "Locating and Editing Factual Associations in GPT"
proposer: "Kevin Meng、David Bau、Alex Andonian、Yonatan Belinkov"
year: "2022"
type: 论文
verified: true
---

# ROME：定位并改写 GPT 里的事实（Locating and Editing Factual Associations in GPT）

## 一句话

先找出模型是在中间层的前馈网络里想起某个事实的，再对那一层权重做一次很小的改动，就能把这个事实换掉。

## 原始出处

- Locating and Editing Factual Associations in GPT，Meng 等，arXiv:2202.05262（2022），NeurIPS 2022，https://arxiv.org/abs/2202.05262
- 争议：直接改权重来改知识不是它首创，MEMIT 论文引言列了更早的约束微调（Zhu 等 2020）和用超网络编辑（De Cao 等 2021）。

## 更底层的源头

- [Transformer 前馈层是键值记忆](geva-2021-ffn-key-value-memories.md) · 关系：直接源自
- [预训练 Transformer 里的知识神经元](dai-2022-knowledge-neurons.md) · 关系：相近

## 指向它的新知识

| 新知识 | 关系 | 强弱 |
|---|---|---|
