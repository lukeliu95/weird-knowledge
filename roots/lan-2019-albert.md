---
name_zh: "ALBERT：跨层共享参数的精简版 BERT"
name_en: "ALBERT: A Lite BERT for Self-supervised Learning of Language Representations"
proposer: "Zhenzhong Lan、Mingda Chen、Sebastian Goodman、Kevin Gimpel、Piyush Sharma、Radu Soricut（Google、丰田工大芝加哥分校）"
year: "2019"
type: 论文
verified: true
---

# ALBERT：跨层共享参数的精简版 BERT（ALBERT: A Lite BERT for Self-supervised Learning of Language Representations）

## 一句话

让 BERT 的每一层都用同一套参数，参数大减，代价是成绩略降；论文发现掉分主要来自共享前馈层，共享注意力层几乎不掉分。

## 原始出处

- ALBERT: A Lite BERT for Self-supervised Learning of Language Representations，Lan 等，arXiv:1909.11942（2019-09-26），ICLR 2020，https://arxiv.org/abs/1909.11942
- 争议：跨层共享不是它首创，论文第 2.2、3.1 节自己引了 Universal Transformer（2018）和 Deep Equilibrium Models（2019）。

## 更底层的源头

- [通用 Transformer（各层共用一套权重、反复跑）](dehghani-2018-universal-transformers.md) · 关系：直接源自

## 指向它的新知识

| 新知识 | 关系 | 强弱 |
|---|---|---|
| [MiMiMo：把循环语言模型扩到 700B，参数只多 0.74%，效果和多 38% 参数的加深做法打平](../clips/2026-12-10-luofuli-mimimo-looped-language-model-700b.md) | 直接源自 | 强 |
