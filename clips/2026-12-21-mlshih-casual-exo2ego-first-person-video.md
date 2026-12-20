---
title: "Casual Exo2Ego：从一段第三人称视频生成第一人称视频，代码和权重已公开"
author: "Meng-Li Shih 等 4 人（发帖 u/MLShih）"
url: https://www.reddit.com/r/StableDiffusion/comments/1yikyur/we_built_casual_exo2ego_to_generate_firstperson/
source: Reddit
published: "2026-12-11（日报侦察时记的日期）；论文 2026-12-10（arXiv 2612.16424）"
saved: 2026-12-21
why: "探索日报：Luke 想看"
related_principles: []
status: 未整理
kind: 工具
topic: 视频生成
roots: []
---

## 原文

作者的文字不转载（这个仓库是公开的），只存出处、链接和中文要点，原文看上面的链接。

- 读了多少：读了作者的帖子和论文摘要，没有读论文正文，也没有试跑。相关链接：[论文](https://arxiv.org/abs/2612.16424) · [项目页](https://casual-exo2ego.github.io/) · [代码](https://github.com/ShihMengLi/casual_exo2ego) · [权重](https://huggingface.co/MLShih/casual_exo2ego)

### 内容要点（模型概括，不是原文）

**做什么**：给一段随手拍的别人的视频，生成"从那个人眼睛里看出去"的视频，拍摄的镜头在移动也可以。

**怎么做**（摘要）：先从原视频里还原场景的立体结构、人的动作和镜头位置，用这些去引导一个现成的视频生成模型；训练数据有真实的也有合成的，包含固定镜头和移动镜头。作者在帖子里说生成用的是 MiniMax H3。

**结果**（摘要）：作者说在 Ego-Exo4D 和 Nymeria 两个数据集上，画面保真度和视频质量超过已有方法；在随手拍的视频上只给了看效果的例子。

**需要说清楚的边界**：看不见的地方是模型补出来的，不是真实画面，不能当证据用（这一句是模型的提醒）。评论里有人说自己的电脑跑不动整套流程。

## 溯源

（整理时填写，存的时候留空）
