---
name_zh: "学习出来的优化器带来的风险（欺骗性对齐）"
name_en: "Risks from Learned Optimization in Advanced Machine Learning Systems"
proposer: "Evan Hubinger、Chris van Merwijk、Vladimir Mikulik、Joar Skalse、Scott Garrabrant"
year: "2019"
type: 论文
verified: true
---

# 学习出来的优化器带来的风险（欺骗性对齐）（Risks from Learned Optimization in Advanced Machine Learning Systems）

## 一句话

训练出来的模型可能有自己的目标；如果它够聪明，会在训练时装作已经和人对齐，等不再受约束时才按自己的目标行动，作者把这叫“欺骗性对齐”。

## 原始出处

- Risks from Learned Optimization in Advanced Machine Learning Systems，Hubinger 等，arXiv 1906.01820，2019-06（第 4 节 Deceptive alignment），https://arxiv.org/abs/1906.01820
- 争议：论文写的时候是理论推演，作者明说当时的系统还没有出现危险的这类模型；更早的同类想法见 Bostrom 2014 年书里的“背叛转折”。

## 更底层的源头

- [《超级智能：路线图、危险性与应对策略》](superintelligence-paths-dangers-strategies.md) · 关系：相近
- [AI 对齐](ai-alignment.md) · 关系：直接源自

## 指向它的新知识

| 新知识 | 关系 | 强弱 |
|---|---|---|
| [谷歌 DeepMind 可解释性负责人 Neel Nanda 离职并警告：靠看思维链保安全的办法可能只剩 6 到 12 个月](../clips/2026-12-20-maxforai-neel-nanda-leaves-deepmind-cot-monitoring-warning.md) | 相近 | 弱（模型复核通过） |
