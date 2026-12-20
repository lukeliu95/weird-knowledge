---
title: "开源全天候 AI 同事 Pots（pi-durable-bot）"
author: "meow (@meow2149)"
url: https://x.com/meow2149/status/2128047917089095933
source: X
published: 2026-12-02 08:45 UTC
saved: 2026-12-04
why: "X 点赞（批量导入）"
related_principles: []
status: 已归档
kind: 工具
topic: Agent 与 Skill
roots: []
---

## 原文

发现了一个基于 Pi 构建的开源 Agent 项目，Pots（pi-durable-bot）

它的定位是一个能够全天候自主工作的 AI 同事，直接对标 xAI 的 Grok Bot 和 OpenAI 的 dots

其中有几个比较有意思的设计：

▸ 主动感知

接入 Slack、Discord、Telegram 等平台后，可以持续感知所在频道的消息，自主判断哪些事情与自己有关，主动参与讨论和执行任务，不需要每次都 @ 它。同时支持定时唤醒和周期性任务

▸ 多 Agent 协作

主 Agent 负责沟通和任务调度，复杂任务交给后台子 Agent 并行执行。每个子 Agent 可以独立配置模型和思考强度，默认并发上限为 50

▸ 持久化执行

基于 pi-durable 构建，执行过程持久化记录，即使进程崩溃或服务重启，也能恢复未完成的任务。通过 SQLite 保存消息记录，使用 Markdown 文件维护跨频道的长期记忆

▸ Computer Use

可以自主操作浏览器、桌面应用、文件系统和终端，根据任务需要编写并执行脚本，同时支持复用 Pi 生态中的 Skills 和 MCP

▸ 交互式交付

除了在聊天窗口回复消息，还可以生成交互式网页、数据看板、表单和审批界面，通过链接与用户进行交互和协作

▸ 模型自由与自托管

项目主体采用 MIT 开源协议，支持 macOS、Linux 和 Windows，兼容 ChatGPT、Claude、Grok、Google AI 等订阅登录，也支持 API Key 和 Ollama 等本地模型

需要注意的是，Pots 默认拥有运行环境的完整操作权限，没有操作级人工审批机制，建议部署在独立设备或虚拟机中

相比传统 Agent 被动等待任务，Pots 更有意思的地方在于它能够尝试让 Agent 主动发现任务、持续执行任务，并真正融入团队的日常工作流

> 媒体：
> - https://video.twimg.com/amplify_video/2128046940957106176/vid/avc1/1920x1080/rHbJ5W-JTYmI-ukI.mp4?tag=29

## 溯源

