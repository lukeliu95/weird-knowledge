---
title: "Alexandr Wang 推断：黎曼猜想被证明后，智力不再是瓶颈，超级智能正在到来"
author: "Alexandr Wang (@alexandr_wang)"
url: https://x.com/alexandr_wang/status/2124636606959345776
source: X Article
published: 2026-11-22 22:50 UTC
saved: 2026-11-23
why: "X 点赞（批量导入）"
related_principles: []
status: 已整理
kind: 观点
topic: 模型与本地部署
roots: [alpoge-2026-rh-lean-proof, recursive-self-improvement, moravecs-paradox, anthropic-2026-when-ai-builds-itself, kulveit-2025-gradual-disempowerment]
---

## 原文

# Superintelligence is Arriving

Superintelligence is arriving. How humanity acts over the next year will have great consequence on what future world we live in.

As someone who has spent much of my life in math and science, I see the proof of the Riemann Hypothesis as clearly marking the beginning of a significant change. For most who have studied math, this represents the absolute pinnacle of intellectual accomplishment—nothing humanity has ever accomplished compares to proving the Riemann Hypothesis in terms of sheer intellectual might and strength. As someone who grew up in Los Alamos, New Mexico, many physicists would agree that the discovery of the atomic bomb is a homework problem compared to the Riemann Hypothesis. It is hard to overstate the magnitude of discovery that we have just witnessed—completed with the help of an alien mind that we don’t understand.

For those who did math competitions, there was a similar moment of “oh shit everything is about to change” when the models began acing the AIME in December 2024 with o3. The hardest AIME problems are much harder in terms of sheer intellectual difficulty than the problems that even the most advanced engineers and business people need to solve on a day-to-day basis. There of course is domain-specific knowledge, context, know-how, and other tactical constraints that were needed to unlock the models across other areas, but lack of raw intelligence was not the bottleneck. And in fact, the progress across other domains over the past 2 years as we’ve mitigated these non-intelligence factors has been immense—we have seen coding be nearly solved, the emergence of extremely powerful cyber capabilities, and strong agentic capabilities which have enabled the models to become general-purpose useful aides.

Again the key insight here was simply that the hardest AIME problems are intellectually very difficult, far more difficult than most coding work, most cyber work, most business work, etc., and over the past two years we have been filling in the gaps to enable the models to accomplish those things.

To be clear, AIME is an extracurricular activity for teenagers; the Riemann Hypothesis may be the most intellectually demanding problem humanity has ever devised, which some of the most brilliant humans over the past 150 years have dedicated their lives to. At MIT, my professors would have said the hardest intellectual problems in nearly every major field of human study are “easier” than the Riemann Hypothesis, albeit with other challenges such as experimentation, data, and feedback loops. The remaining gaps for models to greatly surpass humanity in every field are no longer intelligence; they are domain-specific know-how, plumbing, and experimentation. This means it is likely that AI will become the greatest contributor of progress across nearly every field, vastly outperforming the best humans.

Notably, this is likely true of AI research. Most researchers would agree that AI research is certainly much less intellectually demanding than solving the Riemann Hypothesis. The models are clearly going to be intelligent enough to automate all of AI research and be clearly superhuman at improving themselves—along with massively accelerating biological research, weapons research, economics research, and more. The implications are enormous. In the same way that the math community has not fully digested the proof of the Riemann Hypothesis, nearly every field could be accelerated at a pace beyond what humans can understand or monitor.

It is now incredibly important for us to be thoughtful about the future we want and how we get there. It is hard to imagine a world where humanity can maintain control over fully unconstrained recursive self-improvement. It is equally hard to imagine a world where humanity maintains control with superintelligence that is 1000x smarter and more capable than humans in every field. Now that we are at a point where the scientific and technical problems on capability progress are likely solved, we must not only make progress in the extremely urgent areas of safety, alignment, and security, but we have to start thinking through how we progress thoughtfully.

I notice a particular form of lazy thinking within the AI industry, which is that ASI is inevitable and the only problem to solve is how to do it safely, but there is much more at stake. We should not be okay with a “handover” of society to AI. We should endeavor ourselves to build a technology which delivers a positive future for humanity, where all humans have greater agency and empowerment. I strongly believe this is possible, but likely involves the whole industry taking meaningfully different actions from the “default path” in front of us.

## 溯源

- 核心主张：黎曼猜想这种人类公认最难的智力题都被 AI 参与证出来了，说明智力不再是瓶颈，剩下的是领域知识、工程对接和做实验；作者据此推断 AI 研究本身也会被自动化，所以要认真安排怎么推进，不能把社会“移交”给 AI。
- 源知识：
  - [Alpöge 与 Claude 的黎曼猜想 Lean 证明（公告与代码）](../roots/alpoge-2026-rh-lean-proof.md) · 关系：直接源自 · 强弱：强。全文的出发点就是这次证明（“I see the proof of the Riemann Hypothesis as clearly marking the beginning of a significant change”）。证明已由 Lean 与 Mathlib 社区声明背书，但形式核验通过不等于数学思路已被人读懂，也不能证明作者后面的推断。
  - [递归自我改进](../roots/recursive-self-improvement.md) · 关系：直接源自 · 强弱：强。作者明说 AI 会聪明到能自动化全部 AI 研究、在改进自己这件事上超过人，并说难以想象在“fully unconstrained recursive self-improvement”下人还能保持控制。这是推断，没给数据。
  - [莫拉维克悖论](../roots/moravecs-paradox.md) · 关系：挑战 · 强弱：弱（模型复核通过）。作者的推理是“对人最难的题 AI 都会了，比它容易的 AI 研究、生物研究就更不在话下”。莫拉维克悖论正好说：对人难不难，和对机器难不难不是一个排序，所以这一步跳不过去。
  - [AI如何参与自身研发：进展、判断缺口与递归自改进边界](../roots/anthropic-2026-when-ai-builds-itself.md) · 关系：挑战 · 强弱：弱（模型复核通过）。作者说剩下的差距“不再是智力”，只是专门知识、对接和实验。这份报告（早于本文，厂商自报）说完整的递归自我改进还没实现、也不必然发生，差距在“选什么目标、信哪个结果”的判断力上，作者没把这一项列进去。
  - [人类逐步失去影响力（渐进式失权）](../roots/kulveit-2025-gradual-disempowerment.md) · 关系：相近 · 强弱：弱（模型复核通过）。文末反对“超级智能不可避免，只要安全地做就行”，说不该接受把社会移交（handover）给 AI，要让人更有自主权。这篇论文讲的就是这个担心：即使没有突然失控，人也会一步步失去对经济、文化、国家的影响力。作者没引用它。
- 本质：这条新知识本质上是递归自我改进（智能爆炸）的老推论，用“黎曼猜想被证明”当新证据再讲一遍；中间靠“对人难＝对 AI 难”这一步连起来，而这一步还没被证实
- 整理于：2026-12-20（第 13 轮）
