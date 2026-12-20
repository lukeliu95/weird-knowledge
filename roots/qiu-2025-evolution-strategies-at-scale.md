---
name_zh: "大规模演化策略：强化学习之外的大模型微调"
name_en: "Evolution Strategies at Scale: LLM Fine-Tuning Beyond Reinforcement Learning"
proposer: "Xin Qiu、Yulu Gan、Conor F. Hayes、Qiyao Liang、Yinggan Xu、Roberto Dailey、Elliot Meyerson、Babak Hodjat、Risto Miikkulainen（Cognizant AI Lab、MIT 等）"
year: "2025"
type: 论文
verified: true
---

# 大规模演化策略：强化学习之外的大模型微调（Evolution Strategies at Scale: LLM Fine-Tuning Beyond Reinforcement Learning）

## 一句话

不用反向传播，每轮只复制 30 份模型、各加一点随机扰动、按得分加权更新，就能微调几十亿参数的大模型；在 Countdown 算数题上胜过 PPO 和 GRPO，在数学题上和强化学习差不多。

## 原始出处

- arXiv:2509.24372，v1 2025-09-29，v3 2026-07-14，https://arxiv.org/abs/2509.24372
- ICML 2026 会议版，PMLR 306，https://proceedings.mlr.press/v306/qiu26f.html
- 争议：成绩都是作者自己报的，没查到独立复现。v1 里强化学习的实现偏弱：0.5B 模型上 GRPO 只有 0.5%；v2 起加了 VERL 实现的基线，GRPO 到 13.0%、Dr.GRPO 到 13.5%，ES 是 14.4%

## 更底层的源头

- [演化策略：强化学习的可扩展替代](salimans-2017-evolution-strategies.md) · 关系：直接源自
- [演化算法](evolutionary-algorithm.md) · 关系：直接源自

## 指向它的新知识

| 新知识 | 关系 | 强弱 |
|---|---|---|
| [2025 年的一篇论文：用进化策略微调大模型，不用反向传播，在 Countdown 算数题上胜过 GRPO 和 PPO](../clips/2026-11-27-crazyshyyt-evolution-strategies-beat-rl-finetune.md) | 直接源自 | 强 |
