---
title: "Diffusers.js：在浏览器里用自己的显卡生成图片、视频和音乐，不要服务器和密钥"
author: "Joshua / Xenova (Hugging Face)"
url: https://huggingface.co/blog/diffusersjs
source: 网页
published: "2026-12-15"
saved: 2026-12-21
why: "探索日报：Luke 想看"
related_principles: []
status: 未整理
kind: 工具
topic: 图像生成
roots: []
---

## 原文

作者的文字不转载（这个仓库是公开的），只存出处、链接和中文要点，原文看上面的链接。

- 读了多少：读了全文，跳过了部分代码示例，没有试跑。

### 内容要点（模型概括，不是原文）

**是什么**：Hugging Face 发布的 JavaScript 库，让扩散模型直接在浏览器里跑，提示词和结果都不离开自己的设备。现在是预览版，接口可能还会变。

**能做什么**：8 个模型系列。图片有 Qwen-Image 2.1、FLUX.3 Klein 等，视频是 Wan 2.1（最长 5 秒），音乐是 ACE-Step 1.5，另有一个放大图片的。

**多快**（M4 Max 笔记本，只算每一步去噪）：和 Python 版基本持平，1.00～1.18 倍。例如 Qwen-Image 出 1024 见方的图，一步 5.77 秒对 6.56 秒。

**需要说清楚的边界**

- 最快的速度要手动打开 Chrome 的一个实验开关；速度没算加载模型、读提示词和解码的时间
- 第一次要下载几 GB 的模型（表里是 3.6～13.1 GB），大的要高端显卡
- 只能用他们测过的模型清单；一次只出一张图、一段视频或一首歌
- 库是开源的，但模型许可各不相同，Ideogram 4.6、DreamLite 等不能商用，做产品前要逐个查

## 溯源

（整理时填写，存的时候留空）
