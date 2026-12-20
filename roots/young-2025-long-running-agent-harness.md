---
name_zh: "长时间运行 agent 的有效 harness"
name_en: "Effective harnesses for long-running agents"
proposer: "Justin Young（Anthropic）"
year: "2025"
type: 方法论
verified: true
---

# 长时间运行 agent 的有效 harness（Effective harnesses for long-running agents）

## 一句话

先用初始化 agent 搭好功能清单、启动脚本、进度日志和第一个 git 提交；之后每个会话只做一个功能，留下干净代码和进度记录交给下一个会话，用浏览器端到端测试通过才标记完成。

## 原始出处

- Effective harnesses for long-running agents, Justin Young, Anthropic Engineering, 2025-11-26，https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents

## 更底层的源头

- 已追到基础层，或暂未找到更底层的源头

## 指向它的新知识

| 新知识 | 关系 | 强弱 |
|---|---|---|
| [外层harness让智能体连跑数小时](../clips/2026-10-18-baoweiheihei-harness-unattended-long-running.md) | 直接源自 | 强 |
| [Anthropic：长任务智能体交接机制](../clips/2026-10-18-dotey-long-running-agent-harness.md) | 直接源自 | 强 |
| [Agent 循环工程晚宴讨论要点](../clips/2026-10-18-jerryjliu0-agent-loop-engineering-dinner.md) | 相近 | 弱（模型复核通过） |
| [编排 Claude Code 的"幕僚长"模式：一个会话只协调和验收、别的会话干活，状态放外部看板，每份汇报当证据重跑再信](../clips/2026-10-25-jalangan-chief-of-staff-agent-orchestration.md) | 相近 | 弱（模型复核通过） |
| [Harrison Chase：工单系统能帮智能体解决规格与验收、等人批准、长任务记状态三类难题](../clips/2026-12-07-hwchase17-hwchase17-ticketing-systems-for-agent-engineering.md) | 相近 | 弱（模型复核通过） |
