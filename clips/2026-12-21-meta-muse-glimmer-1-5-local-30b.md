---
title: "Meta 开源 30B 多模态模型 Muse Glimmer 1.5：单张消费级显卡或 Mac 就能跑，主打本地 agent 和编码"
author: "Meta AI"
url: https://research.meta.ai/blog/muse-glimmer-1-5
source: 网页
published: "2026-12-18"
saved: 2026-12-21
why: "探索日报：Luke 想看"
related_principles: []
status: 未整理
kind: 工具
topic: 模型与本地部署
roots: []
---

## 原文

作者的文字不转载（这个仓库是公开的），只存出处、链接和中文要点，原文看上面的链接。

- 读了多少：读了全文。成绩都是 Meta 自己公布的，没有第三方复核，也没有在本机试跑。

### 内容要点（模型概括，不是原文）

**是什么**：300 亿参数的模型，能看图和视频，Apache 2.0 许可，权重公开。

**官方成绩**（都开到最高思考档，1.0 版是 high 档）

| 测试 | Muse Glimmer 1.5 | Qwen4 35B | Inkling 2 Mini |
|---|---|---|---|
| DeepSWE v1.1（编码） | 74.1 | 63.0 | 48.2 |
| Terminal-Bench 4.1 | 34.9 | 21.2 | 5.6 |
| AutomationBench | 65.0 | 57.9 | 41.8 |
| AA-Omniscience v1.1 | -5.9 | 2.0 | -9.0 |

多数项目它最高，但看屏幕找位置（ScreenSpot Pro）输给 Inkling 2 Mini，AA-Omniscience 输给 Qwen4 35B。

**本地跑要多少**

- 两种 4 比特压缩版，连同一百万 token 的上下文约 22 GB，另加 2.5～3.5 GB 运行开销；官方说 32 GB 内存够用，压缩后平均掉 1.3%～2.0%
- 生成速度：RTX 5090 约 162～272 token/秒，M5 Max 约 46～56 token/秒，用了配套的加速小模型
- 自带推理工具 muse-inference，也支持 llama.cpp、vLLM 等

**和这个项目的关系**（模型的推断）：它和现在本机打分用的 Qwen4 35B 是同一级别。成绩表里没有"预测一个人的口味"这种题，要换得按「换本地模型」的规矩先对照。

## 溯源

（整理时填写，存的时候留空）
