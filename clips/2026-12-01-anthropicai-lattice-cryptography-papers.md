---
title: "Anthropic 发布格密码理论论文：结构化格的长期信心下降"
author: "Anthropic (@AnthropicAI)"
url: https://x.com/AnthropicAI/status/2127538548119339339
source: X
published: 2026-11-30 23:01 UTC
saved: 2026-12-01
why: "X 点赞（批量导入）"
related_principles: []
status: 已整理
kind: 观点
topic: 学习与研究
roots: [anthropic-2026-lattice-papers, cirg-2026-anthropic-lattice-assessment, nist-2024-module-lattice-standards, cryptographic-agility]
---

## 原文

Today, we released a set of theoretical papers on lattice cryptography—a method of protecting data with extremely complex encryption, using math problems thought to be unsolvable even by quantum computers. This is part of our ongoing work on evaluating our models and on making cryptographic security harder to attack.

The results do not have practical, real-world consequences for today’s security systems. The main result from one paper is an algorithm that, in theory, solves some of the math problems behind two “post-quantum” standards (ML-KEM and ML-DSA) on quantum computers asymptotically faster than previously-known methods. But it does so only for very large key sizes (much larger than are used in reality; key size is the length of the data string used when protecting or verifying information).

For real-world key sizes, the method is still dramatically slower than the methods that already exist. We tested whether it could be extended to pose a practical threat to widely-deployed security schemes—it could not. We still believe that ML-KEM and ML-DSA are two of the strongest public key algorithms available. These results do, however, lower our long-term confidence in structured lattices, on which both schemes rely; we see the results as a limited signal that weaknesses in structured lattices could be found in the future. Notably, though, the other three papers we’re releasing today raise our overall confidence in unstructured lattices.

We shared these results, which were found using unreleased Claude models, in draft form with a group of outside cryptographers and the US government. The group’s statement is available at the link below. We are now publishing the most impactful full papers and proofs so that others can test the work, find its limits, and use it to guide stronger standards. We recommend continuing the transition to post-quantum cryptography, using hybrid setups and agile systems that can be switched quickly if flaws are found in any given method.

The statement can be found here: https://t.co/dJ6eM3aZM3

All four papers are available here: https://t.co/m8GOB0kRx8

## 溯源

- 核心主张：未公开的 Claude 模型找到一个量子算法，理论上能更快解开结构化格的部分难题，但只在远大于现实的密钥长度上才有优势；现行标准没有实际危险，只是对结构化格的长期信心下降、对非结构化格的信心上升，所以继续迁移到后量子密码，同时保证算法能随时换掉。
- 源知识：
  - [Anthropic 格密码四篇论文（结构化格的拟多项式量子算法等）](../roots/anthropic-2026-lattice-papers.md) · 关系：直接源自 · 强弱：强。推文就是在发布这四篇论文。第一篇摘要自己写明算法是“galactic”的（只在理论上快），对 ML-KEM、ML-DSA 的参数不实用。
  - [密码学家小组对 Anthropic 格密码结果的初步评估](../roots/cirg-2026-anthropic-lattice-assessment.md) · 关系：直接源自 · 强弱：强。推文里“外部密码学家的声明”就是它，独立说法和推文一致，而且更谨慎：预计这个攻击近期还会被改进，建议选能承受的最高安全等级。它叫“初步评估”，不是论文的同行评审。
  - [NIST 后量子标准 ML-KEM 与 ML-DSA](../roots/nist-2024-module-lattice-standards.md) · 关系：直接源自 · 强弱：强。推文点名的 ML-KEM 和 ML-DSA 就是美国标准机构 NIST 2024 年的这两份标准，安全性都建立在模格难题上。
  - [密码敏捷性（加密算法要能随时换掉）](../roots/cryptographic-agility.md) · 关系：直接源自 · 强弱：弱（模型复核通过）。推文建议用“hybrid setups and agile systems that can be switched quickly if flaws are found”，就是 NIST 白皮书里的密码敏捷性：先假定哪天某个算法会出问题，把系统做成能换的。
- 本质：这条新知识本质上是“加了结构换来效率，也多给了攻击者可利用的东西”在后量子密码上的一次体现；应对办法是密码敏捷性，也就是把算法做成随时能换的零件
- 整理于：2026-12-20（第 13 轮）
