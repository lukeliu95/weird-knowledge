---
name_zh: "MiMiMo：把循环语言模型扩到 700B（正则化与深度效率）"
name_en: "Scaling Looped Language Models: Regularization and Efficiency in Depth"
proposer: "Boyi Zeng、Jianyu Wei、Bo Yang、Zekang Li、Shijie Cao、Zhouhan Lin、Fuli Luo（小米 LLM-Core、上海交大）"
year: "2026"
type: 论文
verified: true
---

# MiMiMo：把循环语言模型扩到 700B（正则化与深度效率）（Scaling Looped Language Models: Regularization and Efficiency in Depth）

## 一句话

在约 700B 的混合专家模型上，把第 2～23 层整块跑两遍、只共用专家，参数多 0.74%，智能体任务成绩和多 38% 参数的加深做法打平；重复训练的数据上更不容易背题，每次任务少生成 11%～36% 的词。

## 原始出处

- Scaling Looped Language Models: Regularization and Efficiency in Depth，Zeng 等，arXiv:2612.13385（2026-12-08），https://arxiv.org/abs/2612.13385
- 争议：作者自报，还没有外部复现，正文没给误差范围；主要结论来自微调阶段，三个评测里有一个是内部的。省的是参数和词数，不是每个词的计算：每个词要跑 69 层而不是 47 层。从零训练时，反而是“全部共享”比“只共享专家”好（第 3 节）。相近的先行工作论文自己列了：Universal YOCO（2026-04）循环同类结构、Jaggi 2026-06 跨层共用专家。

## 更底层的源头

- [通用 Transformer（各层共用一套权重、反复跑）](dehghani-2018-universal-transformers.md) · 关系：直接源自
- [ALBERT：跨层共享参数的精简版 BERT](lan-2019-albert.md) · 关系：直接源自
- [软权重共享（让权重向几个中心靠拢来防过拟合）](nowlan-1992-soft-weight-sharing.md) · 关系：直接源自
- [混合专家](mixture-of-experts.md) · 关系：直接源自

## 指向它的新知识

| 新知识 | 关系 | 强弱 |
|---|---|---|
| [MiMiMo：把循环语言模型扩到 700B，参数只多 0.74%，效果和多 38% 参数的加深做法打平](../clips/2026-12-10-luofuli-mimimo-looped-language-model-700b.md) | 直接源自 | 强 |
