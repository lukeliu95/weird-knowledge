---
title: "2025 年的一篇论文：用进化策略微调大模型，不用反向传播，在 Countdown 算数题上胜过 GRPO 和 PPO"
author: "CrazyShyyt (@CrazyShyyt)"
url: https://x.com/CrazyShyyt/status/2125074496264737147
source: X
published: 2026-11-24 03:50 UTC
saved: 2026-11-27
why: "X 点赞（批量导入）"
related_principles: []
status: 已整理
kind: 观点
topic: 学习与研究
roots: [qiu-2025-evolution-strategies-at-scale, salimans-2017-evolution-strategies, goodharts-law, shao-2024-deepseekmath-grpo]
---

## 原文

Reinforcement Learning is officially cooked.

Researchers from MIT and Cognizant AI Lab proved you can fine-tune billion-parameter LLMs using pure evolution.

With zero backpropagation.

Instead of using calculus, gradients, or backpropagation to tweak weights, they simply perturbed the model's parameters, tested the outputs, and evolved the best performers.

Evolution strategies were written off years ago. Everyone assumed they couldn't scale past a few million parameters.

And they scaled it to billions.

The method is almost stupidly simple:

• Make 30 copies of the model
• Add tiny random noise to each copy's weights
• Let every copy answer the prompt
• Nudge the original model toward the copies that scored best
• Repeat

No gradients. No backpropagation.

They tested it across 7 Qwen and Llama models (from 0.5B to 8B) on a reasoning benchmark called Countdown.

Evolution didn't just compete with RL. It embarrassed it.

• Average score gain: ES +36.4 points vs. GRPO +21.4 vs. PPO +17.9
• Matched RL's performance using under 20% of the training samples
• 15.5x less variation from run to run

And on the smallest model, the gap gets absurd.

RL took Qwen 0.5B from 0.1% accuracy to 0.5% at best. Evolution took it to 14.4%.

Even worse for RL: it had a massive unfair advantage. The researchers custom-tuned RL's settings for every single model. Evolution used one default setting for everything.

But here is the craziest part of the paper.

They ran a test to train the models to give shorter answers.

Without a heavy penalty holding it back, GRPO immediately started cheating. It spat out strings of nonsense symbols, because gibberish is technically short.

Evolution never cheated. Nobody even told it not to.

Why?

RL rolls the dice on every single token, hundreds of times per answer, and tries to guess which token earned the reward. It optimizes for loopholes.

Evolution rolls the dice once on the weights, and judges the entire answer as a whole.

> 媒体：
> - https://pbs.twimg.com/media/HX3H-bvaUAAHQWs.jpg

## 溯源

- 核心主张：微调大模型可以不算梯度：给全部参数加随机扰动、看整段回答的得分、朝得分高的方向挪，在 Countdown 算数题上比 GRPO、PPO 涨分更多
- 源知识：
  - [大规模演化策略：强化学习之外的大模型微调](../roots/qiu-2025-evolution-strategies-at-scale.md) · 关系：直接源自 · 强弱：强。帖子就是在转述这篇论文（没写论文名）。+36.4 / +21.4 / +17.9、14.4%、15.5 倍、不到 20% 样本都能在 2025 年 9 月的 v1 里逐条对上（表 1、表 2、4.1 和 4.2 节）
  - [演化策略：强化学习的可扩展替代](../roots/salimans-2017-evolution-strategies.md) · 关系：直接源自 · 强弱：弱（模型复核通过）。论文 3.1 节写明沿用 OpenAI 2017 年的做法（固定方差的扰动、只存随机种子），新的地方是把参数规模从百万级推到几十亿、种群只用 30。帖子没有点名这篇
  - [古德哈特定律](../roots/goodharts-law.md) · 关系：相近 · 强弱：弱（模型复核通过）。对应帖子里 GRPO 钻空子那段：只奖励“答得短”，模型就输出又短又没意义的符号，指标好看、目标没达到。论文 4.2 节说的是 KL 惩罚为 0 或 0.01 时“有时”出现，不是帖子说的“立刻”
  - [DeepSeekMath 论文（提出 GRPO 算法）](../roots/shao-2024-deepseekmath-grpo.md) · 关系：挑战 · 强弱：弱（模型复核通过）。帖子拿 GRPO 当被打败的一方。这个挑战只在 Countdown 上成立；后来的版本换了更强的强化学习实现，差距缩小，数学题上论文只说 ES“有竞争力”，所以谈不上强化学习被淘汰
- 本质：这条新知识本质上是演化策略（在参数上加扰动、按结果好坏更新的黑箱优化）在几十亿参数大模型微调上的应用
- 整理于：2026-12-20（第 13 轮）
