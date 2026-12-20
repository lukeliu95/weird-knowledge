---
name_zh: "Anthropic 格密码四篇论文（结构化格的拟多项式量子算法等）"
name_en: "Galactic quasi-polynomial quantum algorithms for integral and module lattices (and three companion papers)"
proposer: "Anthropic（结果由内部研究版 Claude 找到）"
year: "2026"
type: 论文
verified: true
---

# Anthropic 格密码四篇论文（结构化格的拟多项式量子算法等）（Galactic quasi-polynomial quantum algorithms for integral and module lattices (and three companion papers)）

## 一句话

第一篇给出一个量子算法，在理论上比以前快得多地解开一类结构化格难题，但慢到对现行标准毫无实际威胁；另外三篇反过来加固了非结构化格密码的理论依据。

## 原始出处

- 论文 1：Galactic quasi-polynomial quantum algorithms for integral and module lattices，Anthropic，2026-11，283 页（读了摘要、总览和第 49 页的参数说明），https://github.com/anthropics/formal-math/blob/main/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf
- 四篇论文和 Lean 4 形式化代码的说明页，Anthropic，https://github.com/anthropics/formal-math/tree/main/lattices
- 发布推文，Anthropic，2026-11-30，https://x.com/AnthropicAI/status/2127538548119339339
- 争议：厂商自己发布，截至 2026-12-20 没查到期刊或会议的同行评审。附有 Lean 机器核验代码，但作者说明“Lean 里的陈述是不是论文说的意思，要读者自己判断”。Scott Aaronson 指出运行时间随格的秩（rank）指数增长，实际影响要看这一点能不能改进。

## 更底层的源头

- [带误差学习问题（LWE）](regev-2005-learning-with-errors.md) · 关系：直接源自
- [模格的最坏情况到平均情况归约（Module-LWE 的依据）](langlois-2015-module-lattices.md) · 关系：直接源自
- [Lean 证明助手](lean-proof-assistant.md) · 关系：直接源自

## 指向它的新知识

| 新知识 | 关系 | 强弱 |
|---|---|---|
| [Anthropic 发布格密码理论论文：结构化格的长期信心下降](../clips/2026-12-01-anthropicai-lattice-cryptography-papers.md) | 直接源自 | 强 |
