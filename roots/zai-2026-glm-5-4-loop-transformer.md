---
name_zh: "GLM-5.4：智谱第一个循环 Transformer"
name_en: "GLM-5.4: Toward Generalized Coding with Our First Loop Transformer"
proposer: "智谱（Z.ai）"
year: "2026"
type: 研究报告
verified: true
---

# GLM-5.4：智谱第一个循环 Transformer（GLM-5.4: Toward Generalized Coding with Our First Loop Transformer）

## 一句话

智谱把训练好的 GLM-5 底座里 28 层重复跑两遍，接着训练成 750B 的 GLM-5.4，不加参数就加深计算；只公布了 30B 对照：同样参数、总训练算力多约 10%，AIME25 从 19.17 升到 30.42，回答还短了 2%～15%。

## 原始出处

- GLM-5.4: Toward Generalized Coding with Our First Loop Transformer，Z.ai 技术博客，2026-11-23，https://z.ai/blog/glm-5.4
- 争议：数字是智谱自测，没公布 750B 模型本身的对照成绩，权重在核对时（2026-12-20）还没放出；“相当于 2T～3T 参数模型”没有说明怎么算的。博客也承认：从零训练的循环模型，在同样预训练算力下仍比不上不共享权重的模型。

## 更底层的源头

- [通用 Transformer（各层共用一套权重、反复跑）](dehghani-2018-universal-transformers.md) · 关系：直接源自

## 指向它的新知识

| 新知识 | 关系 | 强弱 |
|---|---|---|
| [循环 Transformer：不加参数也能加深推理，GLM 和 Inkling 2 Mini 都在用](../clips/2026-11-24-omarsar0-loop-transformers-glm-inkling.md) | 直接源自 | 强 |
