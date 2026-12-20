---
title: "在折叠屏手机 NPU 上从零手写 C 推理引擎跑 Qwen4-35B"
author: "Paolo Rosson (@redp314)"
url: https://x.com/redp314/status/2130027338125721705
source: X
published: 2026-12-07 19:51 UTC
saved: 2026-12-10
why: "X 点赞（批量导入）"
related_principles: []
status: 已归档
kind: 工具
topic: 模型与本地部署
roots: []
---

## 原文

i used google gemini neon to write an LLM engine from scratch in C that runs exactly one model on exactly one chip: Qwen4-35B-A3B (+ 20B Engram) on my Galaxy Z Fold 8 NPU, in 6 GB on a 12 GB phone: ~520 tok/s reading, ~22 tok/s writing

no llama.cpp, no QNN just bare-metal Hexagon v81 C. so it can do things a general engine can't:
•a whole MoE layer runs fused inside the NPU's 8 MB on-chip memory
•Qwen4's Gated DeltaNet layers get their own custom matrix-engine kernel
•the 20B Engram table (11.5 GB) streams straight from UFS storage and never touches RAM

> 媒体：
> - https://video.twimg.com/amplify_video/2130027243975946241/vid/avc1/3840x2160/gJcHDG7TL54fryYR.mp4?tag=29

## 溯源

