---
title: "Hugging Face 发布为 Pi 适配的 Inkling-2-Mini：强化学习让做题更省时省 token"
author: "clem 🤗 (@ClementDelangue)"
url: https://x.com/ClementDelangue/status/2127438618348146891
source: X
published: 2026-11-30 16:24 UTC
saved: 2026-12-01
why: "X 点赞（批量导入）"
related_principles: []
status: 已归档
kind: 工具
topic: 模型与本地部署
roots: []
---

## 原文

Today, we’re releasing a new model: Inkling-2-Mini-pi-adapted (+ gguf, training recipe, eval traces & data)! 🤗

It’s @thinkymachines’ Inkling-2-Mini adapted for Pi: the same Terminal-Bench 2.1 score in 25 minutes instead of 60! With the same 1-hour budget, its score jumps from 56.2% to 70.8% (pass@3).

On tasks both models solve:
• Terminal-Bench 2.1: 38% fewer output tokens and 22% fewer tool calls.
• SWE-bench Pro hard subset: 40% fewer output tokens and 33% fewer tool calls.

We trained it with reinforcement learning, rewarding successful solutions while encouraging efficient tool use and fewer unnecessary tokens. There’s so much performance left to unlock by training models for the environments they actually work in.

An interesting finding: with a much larger time and context budget, both versions solve about as many Terminal-Bench tasks. The adapted model still cuts median time to solve from 12 to 8 minutes. Efficiency matters when you have real deadlines and compute budgets!

The release includes UltraTerminals, our new dataset of 2,597 RL environments for others to build on.

Trained with TRL AsyncGRPO + OpenEnv on B300 GPUs. Huge thanks to @yb2698 and everyone who contributed!

This is what I love about open models: you can adapt them to your tools and workflows, improve them, and share those improvements with everyone. 🤗

Model: https://t.co/iwGN5NfDUU
Training data: https://t.co/kOKLubXHse
Methodology: https://t.co/7s450udsdC

> 媒体：
> - https://pbs.twimg.com/media/HYYtYj0XYAAa9hX.jpg

## 溯源

