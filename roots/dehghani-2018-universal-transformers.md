---
name_zh: "通用 Transformer（各层共用一套权重、反复跑）"
name_en: "Universal Transformers"
proposer: "Mostafa Dehghani、Stephan Gouws、Oriol Vinyals、Jakob Uszkoreit、Łukasz Kaiser"
year: "2018"
type: 论文
verified: true
---

# 通用 Transformer（各层共用一套权重、反复跑）（Universal Transformers）

## 一句话

不堆很多不同的层，而是让同一层反复跑，每跑一遍就把每个词的表示再精修一次，还能按难度决定跑几遍；等于把循环网络“反复想”的特点加进 Transformer。

## 原始出处

- Universal Transformers，Dehghani 等，arXiv:1807.03819（2018-07-10），ICLR 2019，https://arxiv.org/abs/1807.03819
- Looped Transformers as Programmable Computers，Giannou 等，2023（“looped transformer”这个叫法较早的出处之一），https://arxiv.org/abs/2301.13196
- Recurrent Stacking of Layers for Compact Neural Machine Translation Models，Dabre、Fujita，2018-07-14（几乎同时，各层共用参数做翻译），https://arxiv.org/abs/1807.05353
- Bridging the Gaps Between Residual Learning, Recurrent Neural Networks and Visual Cortex，Liao、Poggio，2016（残差网络共享各层权重就等于循环网络），https://arxiv.org/abs/1604.03640
- Learning representations by back-propagating errors，Rumelhart、Hinton、Williams，Nature，1986（图 5：循环网络跑几步，等于几层共用同一套权重的多层网络），https://doi.org/10.1038/323533a0
- 争议：不是凭空第一个：论文第 4 节自己说和 Gulcehre 等 2018 年 5 月的 Recursive Transformer（arXiv 1805.09786，只共享注意力层）部分相似；Dabre 与 Fujita 晚 4 天独立提出翻译模型各层共用参数；更早在残差网络上有 Liao 与 Poggio 2016。“跑几遍由难度决定”来自 Graves 2016 的自适应计算时间（arXiv 1603.08983）。按维基百科，Rosenblatt 1961 年就指出全互连的循环感知机等于无限深的前馈网络。

## 更底层的源头

- [反向传播（用误差反传学习表示）](rumelhart-1986-backpropagation.md) · 关系：相近

## 指向它的新知识

| 新知识 | 关系 | 强弱 |
|---|---|---|
| [循环 Transformer：不加参数也能加深推理，GLM 和 Inkling 2 Mini 都在用](../clips/2026-11-24-omarsar0-loop-transformers-glm-inkling.md) | 换了说法 | 强 |
| [MiMiMo：把循环语言模型扩到 700B，参数只多 0.74%，效果和多 38% 参数的加深做法打平](../clips/2026-12-10-luofuli-mimimo-looped-language-model-700b.md) | 直接源自 | 强 |
