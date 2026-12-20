---
title: "Grok Build 的云端 agent 能开 macOS 虚拟机和 Android 模拟器：一句话同时做 iOS 和安卓，带截图交回"
author: "xAI（Grok 官方）"
url: https://grok.com/news/grok-build-adds-mac-vms
source: 网页
published: "2026-12-17"
saved: 2026-12-21
why: "探索日报：Luke 想看"
related_principles: []
status: 未整理
kind: 工具
topic: 编程智能体
roots: []
---

## 原文

作者的文字不转载（这个仓库是公开的），只存出处、链接和中文要点，原文看上面的链接。

- 读了多少：读了公告全文，没有试用。

### 内容要点（模型概括，不是原文）

**新增了什么**

- **macOS 虚拟机（测试版）**：自带 Xcode 和 iOS 模拟器，在模拟器里跑不要苹果账号，也不要签名。agent 自己编译、在模拟器里测，交回截图和录像
- **Linux 上能开安卓模拟器**：靠"虚拟机里再开虚拟机"的支持，agent 可以在模拟器里重现问题、验证修复，再提 PR。别的需要虚拟机的工具也能用

**合起来的用法**：从手机或 Slack 里说一句，一个负责协调的 agent 把活分给 macOS、Linux、Windows 上的多个云端 agent 并行做，人回来看 PR。

**需要说清楚的边界**：官方公告，没有成功率和价格；移动开发功能整体还是测试版，限制写在它的开发指南里，没有点开看。

## 溯源

（整理时填写，存的时候留空）
