---
name_zh: "密码敏捷性（加密算法要能随时换掉）"
name_en: "Cryptographic agility"
proposer: "无单一提出者（NIST 白皮书 CSWP 39 作了系统整理）"
year: "2025"
type: 方法论
verified: true
---

# 密码敏捷性（加密算法要能随时换掉）（Cryptographic agility）

## 一句话

别假定哪个加密算法能用一辈子：系统从一开始就做成能替换算法的，哪天发现漏洞，不停机就能换。

## 原始出处

- CSWP 39, Considerations for Achieving Cryptographic Agility: Strategies and Practices，NIST，2025-12-19（第 13 页：实现应当模块化；3.2.4 节讲混合算法），https://csrc.nist.gov/pubs/cswp/39/considerations-for-achieving-cryptographic-agility/final
- 争议：这个说法早于 NIST 白皮书，最早是谁提的没查到；2025 是白皮书定稿的年份。

## 更底层的源头

- [模块化编程](modular-programming.md) · 关系：相近
- [纵深防御](defense-in-depth.md) · 关系：相近

## 指向它的新知识

| 新知识 | 关系 | 强弱 |
|---|---|---|
| [Anthropic 发布格密码理论论文：结构化格的长期信心下降](../clips/2026-12-01-anthropicai-lattice-cryptography-papers.md) | 直接源自 | 弱（模型复核通过） |
