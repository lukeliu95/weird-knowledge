---
name_zh: "循环深度：在潜在空间里推理来扩展测试时算力"
name_en: "Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach"
proposer: "Jonas Geiping、Sean McLeish、Neel Jain、John Kirchenbauer 等"
year: "2025"
type: 论文
verified: true
---

# 循环深度：在潜在空间里推理来扩展测试时算力（Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach）

## 一句话

回答时让同一块层多跑几遍，在内部多想几步，而不是把推理写成更多文字；35 亿参数的模型在部分推理题上明显变好。

## 原始出处

- Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach，Geiping 等，arXiv:2502.05171（2025-02-07），NeurIPS 2025，https://arxiv.org/abs/2502.05171
- Scaling Latent Reasoning via Looped Language Models，Zhu 等，arXiv:2510.25741（2025-10-29，同一思路的后续），https://arxiv.org/abs/2510.25741

## 更底层的源头

- [通用 Transformer（各层共用一套权重、反复跑）](dehghani-2018-universal-transformers.md) · 关系：直接源自
- [测试时算力的最优扩展](snell-2024-test-time-compute.md) · 关系：相近

## 指向它的新知识

| 新知识 | 关系 | 强弱 |
|---|---|---|
| [循环 Transformer：不加参数也能加深推理，GLM 和 Inkling 2 Mini 都在用](../clips/2026-11-24-omarsar0-loop-transformers-glm-inkling.md) | 相近 | 弱（模型复核通过） |
| [MiMiMo：把循环语言模型扩到 700B，参数只多 0.74%，效果和多 38% 参数的加深做法打平](../clips/2026-12-10-luofuli-mimimo-looped-language-model-700b.md) | 直接源自 | 强 |
