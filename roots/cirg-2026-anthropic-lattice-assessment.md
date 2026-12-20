---
name_zh: "密码学家小组对 Anthropic 格密码结果的初步评估"
name_en: "Initial Assessment of Anthropic’s Findings on Lattice Cryptography"
proposer: "Cryptography Incident Review Group（CIRG，成员含 Boneh、Peikert、Lyubashevsky、Micciancio 等）"
year: "2026"
type: 研究报告
verified: true
---

# 密码学家小组对 Anthropic 格密码结果的初步评估（Initial Assessment of Anthropic’s Findings on Lattice Cryptography）

## 一句话

外部密码学家的独立说法：新攻击的计算量远超已知攻击，连 2 的 1000 次方步都远远不够打破最小的标准参数；但预计近期会有改进，建议继续迁移、选最高安全等级、用混合方案、把系统做成能快速换算法，并让 NIST 增加其他类型的标准。

## 原始出处

- Initial Assessment of Anthropic’s Findings on Lattice Cryptography，CIRG，2026-11-30（读了全文和脚注），https://cirg.org/statements/1/
- CIRG 成员名单，https://cirg.org/
- 争议：标题就是“初步评估”：小组 11 月 16 日起看到结果，声明没说已逐步核对完证明；攻击成本的估算借助了 AI 模型。

## 更底层的源头

- [Anthropic 格密码四篇论文（结构化格的拟多项式量子算法等）](anthropic-2026-lattice-papers.md) · 关系：直接源自
- [密码敏捷性（加密算法要能随时换掉）](cryptographic-agility.md) · 关系：相近

## 指向它的新知识

| 新知识 | 关系 | 强弱 |
|---|---|---|
| [Anthropic 发布格密码理论论文：结构化格的长期信心下降](../clips/2026-12-01-anthropicai-lattice-cryptography-papers.md) | 直接源自 | 强 |
