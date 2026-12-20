---
title: "号称解决 JEPA 的后续：1800 万参数、只靠视觉和十几条仿真轨迹就零样本迁移到真机器人"
author: "Max For AI (@MaxForAI)"
url: https://x.com/MaxForAI/status/2132461390824870013
source: X
published: 2026-12-14 13:03 UTC
saved: 2026-12-15
why: "X 点赞（批量导入）"
related_principles: []
status: 未整理
kind: 观点
topic: 学习与研究
roots: []
---

## 原文

更新：

今天推特上最火的那个宣称自己彻底解决了 JEPA 的，目前有了更多的信息。

有2段据称是作者本人在微信群里发的视频在微信群里流传。
我看完之后，觉得非常惊艳。

根据目前透露的信息，视频中使用的模型只有 18M 参数，没有语言输入，仅通过视觉完成任务，在仿真环境中只需要十几条轨迹进行学习，就可以 Zero-shot 迁移到真实机器人上。
据说他们已经在 Piper、Franka、轮式机器人，甚至人形机器人上进行过实验。

这个事情如果是真的，那这个工作确实非常牛逼。
因为过去整个具身智能行业都在尝试通过更大规模的模型、更多的机器人本体、更多的真实世界交互数据来解决泛化问题。
这也是为什么现在国内外的具身智能公司都在疯狂建设数据采集工厂。

但如果一个只有 1800 万参数的模型，能够从极少量的仿真数据中学习到具有泛化能力的物理世界表征，并直接用于真实机器人的控制，那么它可能意味着我们找到了另一条获得物理世界智能的路径。

甚至有可能从根本上改变具身智能的范式。

而且，据作者透露，机器人控制还只是这项工作的冰山一角，整个模型的表征空间都是可解释的，并且已经实现了与 LLM 和 Agent 的集成。

如果这些 Claim 都能得到验证，这项工作的意义可能远远超过具身智能本身。

虽然现在还没有看到完整的论文和代码，但看完今天流传出来的这个Case，我开始觉得：也许这哥们儿真是对的？？？

我不知道🤷

> 媒体：
> - https://pbs.twimg.com/media/HZgGT3oakAADcWi.jpg
> - https://pbs.twimg.com/media/HZgGT3sbkAA-ovO.jpg
> - https://video.twimg.com/amplify_video/2132461362035277824/vid/avc1/1280x720/phgIfM8mrNdld1B5.mp4?tag=29
> - https://video.twimg.com/amplify_video/2132461362018496512/vid/avc1/1280x720/wRAWg7cvzkUTtECE.mp4?tag=29

## 溯源

