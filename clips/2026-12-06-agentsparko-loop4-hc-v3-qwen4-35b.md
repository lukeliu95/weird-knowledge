---
title: "循环版 Qwen 4 35B 第三版：去掉 LoRA，只训循环桥，总分和编程都超原版"
author: "AgentSparko 💥 (@AgentSparko)"
url: https://x.com/AgentSparko/status/2129337849170305131
source: X
published: 2026-12-05 22:11 UTC
saved: 2026-12-06
why: "X 点赞（批量导入）"
related_principles: []
status: 已归档
kind: 工具
topic: 模型与本地部署
roots: []
---

## 原文

We now have an even better Looped Qwen 4 35B! 🚀🔥

### How this version is better than the earlier one 👇

- 🏆✨ **Wins the head-to-head overall**  
  In a fair test on the same 8 benchmarks (681 problems), this new Loop4-HC v3.0 scores 81.02% and 80.86%. The earlier looped version scored 79.6–79.9% and the original model scored 80.3%. New one takes #1 and #2!

- 💻🔥 **Much stronger on the hardest coding tests**  
  On the tough LiveCodeBench Hard set it hits 42.4% — beating the previous looped model’s 36.4% (and 27.3% in one mode). Real coding boost!

- ⚡🧠 **Smarter AND shorter answers**  
  It uses fewer thinking tokens overall (–5.9% vs original). The earlier looped version used way more tokens on some tasks (up to +40–49% longer). Less rambling, higher scores!

- 🧮📈 **Big jumps on science & math with efficiency**  
  +7.1% on GPQA Diamond (hard science), +6.7% on AIME 2024, and on AIME 2025 it scores higher while using ~26% fewer tokens. Same idea as before, cleaner results.

- 🛡️😎 **No LoRA, pure loops, works on quants**  
  They dropped LoRA adapters (which previously hurt logic and made it longer) and only trained tiny loop bridges. The 35 MB plug-in works on top of quantized versions (FP8, INT4, NVFP4, etc.) with no extra retraining.

- 📦✨ **Still tiny & fully open**  
  ~35 MB add-on (vs ~23 MB before), Apache-2.0, multiple ready-to-run versions for different GPUs. Easy drop-in upgrade.

Bottom line: This new looped Qwen4-35B is not just another version — it beats both the original and the previous looped model on overall score, especially coding, while being more efficient and concise. Stronger thinking, fewer tokens, better results! 🎉🧠🚀

## 溯源

