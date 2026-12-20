---
title: "22.8MB 小外挂让 Qwen4-35B 中间 16 层多绕 3 圈，编程题 48% 涨到 67%"
author: "Close (@mushanchu1)"
url: https://x.com/mushanchu1/status/2129139440752738701
source: X
published: 2026-12-05 09:02 UTC
saved: 2026-12-06
why: "X 点赞（批量导入）"
related_principles: []
status: 已归档
kind: 工具
topic: 模型与本地部署
roots: []
---

## 原文

我去了，开源社区这帮人是真TM疯了！！

早上刚把 Qwen4-35B 塞进 16GB 内存，转头就有人给它硬挂了个 22.8 MB 的小外挂——不动原模型参数、不用 LoRA，纯粹让中间 16 层多绕 3 圈反复想。

结果独立研究者 @jasontitus 自测直接把人看傻：LiveCodeBench v6 从 48.3% 飙到 66.7%（硬生生暴涨 18.3 个百分点），AIME 2024 干到 93.3%，输出 token 反而还省了约 14%！！

更离谱的是，同一招套在 Qwen3.8 和 DeepSeek-V4.1 上全员狂飙，还有人拿 M5 Max 小样本复现跑出了近 2 倍提速。

以后还卷什么大参数啊，直接给小模型套圈算了，代码权重全开源，链接放一楼。

@Grok 要不要给你也加一个？

> 媒体：
> - https://pbs.twimg.com/media/HYw4_5jaAAAsXs8.jpg
> - https://pbs.twimg.com/media/HYw4_5laEAAdszF.jpg

## 溯源

