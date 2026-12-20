---
name_zh: "雷曼软件演化定律"
name_en: "Lehman's laws of software evolution"
proposer: "Meir M. Lehman、László Belady"
year: "1974 起（1980 年系统论述）"
type: 定律
verified: true
---

# 雷曼软件演化定律（Lehman's laws of software evolution）

## 一句话

真实世界里使用的软件必须不断修改才能保持有用（持续变化），而它每演化一次复杂度就上升，除非专门投入工作去维持或降低复杂度（复杂度递增）；整个演化过程是多层反馈系统。

## 原始出处

- Lehman's laws of software evolution，英文维基百科，https://en.wikipedia.org/wiki/Lehman%27s_laws_of_software_evolution
- Programs, life cycles, and laws of software evolution, M. M. Lehman, Proceedings of the IEEE 68(9): 1060–1076, 1980，https://doi.org/10.1109/PROC.1980.11805
- 争议：维基百科说定律由 Lehman 与 Belady 自 1974 年起提出，但 1980 年的系统论述只署 Lehman 一人；八条定律分别在 1974、1978、1991、1996 年陆续加入。

## 更底层的源头

- [反馈](feedback.md) · 关系：相近

## 指向它的新知识

| 新知识 | 关系 | 强弱 |
|---|---|---|
| [DeepSeek 仓库开发数据拆解](../clips/2026-10-18-crazyaiagent-deepseek-harness-repo-stats.md) | 相近 | 弱（模型复核通过） |
| [Opus 4.5 的跃升可能来自 Claude Code 收集的数据；它能压住自身的发散，有合适的 harness 就能自己跑](../clips/2026-10-25-mizchi-opus-45-harness-data.md) | 相近 | 弱（模型复核通过） |
| [RRSI：agent 自己改 harness 会"背题"，Google Cloud AI Research 等把机器学习的正则化搬进来：每轮少改、记住试错、先筛泄题、涨分要超过噪声、多花的 token 要用涨分换、没用的就删；换考卷后也能涨分，比不加正则化的自我改进省约 30% token（比原始 harness 还是更贵）](../clips/2026-10-25-xia-rrsi-regularized-harness-self-improvement.md) | 相近 | 弱（模型复核通过） |
| [默认熵增：重要的东西都要持续投入维护](../clips/2026-11-25-jawestenberg-assume-entropy.md) | 相近 | 弱（模型复核通过） |
