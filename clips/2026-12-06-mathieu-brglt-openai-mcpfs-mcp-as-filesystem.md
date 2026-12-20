---
title: "OpenAI 开源 mcpfs：把 MCP 服务器挂成文件系统给 agent 用"
author: "mathieu (@mathieu_brglt)"
url: https://x.com/mathieu_brglt/status/2128986533965525300
source: X
published: 2026-12-04 22:55 UTC
saved: 2026-12-06
why: "X 点赞（批量导入）"
related_principles: []
status: 已归档
kind: 工具
topic: Agent 与 Skill
roots: []
---

## 原文

OpenAI just open-sourced mcpfs, and the idea is surprisingly simple: turn MCP servers into filesystems.

Instead of exposing every tool definition to an agent upfront, mount an MCP server like a regular directory.

→ Tools become executable commands.
→ Resources become files.
→ Skills become directories.

Agents can discover capabilities with ls, read documentation with cat, execute tools and compose their outputs using Unix pipes.

Why does this matter?

• Less context overhead through on-demand discovery.
• Native composability with existing CLI tools.
• Simpler integration into sandboxed agent environments.
• No changes to the underlying MCP protocol.

Rather than reinventing how agents interact with tools, we’re giving them an interface they’ve already learned to use.

Decades of Unix abstractions are becoming building blocks for agentic AI.

Still experimental, but a very interesting direction for agent harnesses.

https://t.co/NAknpgwK1V

## 溯源

