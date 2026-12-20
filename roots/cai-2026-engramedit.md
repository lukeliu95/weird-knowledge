---
name_zh: "EngramEdit：改条件记忆来更新知识"
name_en: "EngramEdit: Decoupled Knowledge Updates in LLMs through Conditional Memory"
proposer: "Hongru Cai、Ran Wei、Wenjie Wang、Chengfa Wu、Ning Song、Yongqi Li、Wenjie Li（香港理工大学等）"
year: "2026"
type: 论文
verified: true
---

# EngramEdit：改条件记忆来更新知识（EngramEdit: Decoupled Knowledge Updates in LLMs through Conditional Memory）

## 一句话

只改大模型里的 n-gram 查找表、不动主干，就能换掉旧事实；连续改 2000 条后，原句命中 99.5%、换说法 97.0%，别的知识基本不受影响。

## 原始出处

- EngramEdit: Decoupled Knowledge Updates in LLMs through Conditional Memory，Cai 等，arXiv:2610.10533（2026-10-07），https://arxiv.org/abs/2610.10533
- Writability and the Pathway: A Controlled Study of Knowledge Injection into Addressed Memory，Gao 等，arXiv:2610.21553（2026-10-15，反面提醒：写进去了，不等于换个问法也能用上），https://arxiv.org/abs/2610.21553
- 争议：数字是作者在 LongCat-Flash-Lite 上 CounterFact 数据集的自测。更早还有 User as Engram 等改条件记忆做个性化的工作。

## 更底层的源头

- [Engram：条件记忆（按词组查表取知识）](cheng-2026-engram-conditional-memory.md) · 关系：直接源自
- [MEMIT：一次改写模型里的几千条记忆](meng-2022-memit.md) · 关系：直接源自

## 指向它的新知识

| 新知识 | 关系 | 强弱 |
|---|---|---|
| [改 Qwen4 的 n-gram 表来写入新知识：只改表能想起 92%，连后 4 层一起改才到 100%（发布方自测）](../clips/2026-12-06-rs-alonewolf-qwen4-ngram-table-knowledge-editing.md) | 相近 | 弱（模型复核通过） |
