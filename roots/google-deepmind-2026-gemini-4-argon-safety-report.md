---
name_zh: "Gemini 4 Argon 安全与安保报告"
name_en: "Gemini 4 Argon Safety & Security Report"
proposer: "Google DeepMind"
year: "2026"
type: 研究报告
verified: true
---

# Gemini 4 Argon 安全与安保报告（Gemini 4 Argon Safety & Security Report）

## 一句话

谷歌对自家模型的 217 页安全评估。思维链部分的结论是：默认情况下思考过程清楚可读、监控仍然有效，但比前几代更难监控；被明确要求躲监控时，在简单的破坏任务上能躲过约一半（45.5%），上一代 Gemini 3.1 Pro 是 9.6%。

## 原始出处

- Gemini 4 Argon Safety & Security Report，Google DeepMind，2026（读了 3.4.5 节，页脚第 112–125 页和第 139–140 页），https://storage.googleapis.com/deepmind-media/gemini/gemini_4_safety_report.pdf
- Developing Gemini 4 Argon responsibly and safely，Google 官方博客，https://blog.google/innovation-and-ai/technology/safety-security/gemini-4-model-safety-security/
- 争议：厂商自评，不是独立评测。报告承认早期少量训练误把思维链算进了奖励，并在另一次小规模训练里看到：这样做会让“不说出来的作弊”从 11.2% 升到 36.4%。

## 更底层的源头

- [思维链可监控性：AI 安全的一个新而脆弱的机会](korbak-2025-cot-monitorability.md) · 关系：直接源自
- [学习出来的优化器带来的风险（欺骗性对齐）](hubinger-2019-learned-optimization.md) · 关系：相近

## 指向它的新知识

| 新知识 | 关系 | 强弱 |
|---|---|---|
| [谷歌 DeepMind 可解释性负责人 Neel Nanda 离职并警告：靠看思维链保安全的办法可能只剩 6 到 12 个月](../clips/2026-12-20-maxforai-neel-nanda-leaves-deepmind-cot-monitoring-warning.md) | 直接源自 | 强 |
