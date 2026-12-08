---
title: 'Blaze MCP: connect your AI assistant to Blaze'
description: Setup guides for using Blaze from Claude, ChatGPT, Cursor, Codex, Gemini and more.
slug: /mcp
draft: true
---
# Use Blaze from your AI assistant

Blaze's MCP server lets Claude, ChatGPT, Cursor, Codex, Gemini and other agents do your marketing: write,
schedule and publish posts, make graphics and videos, and report what's working.

**Server URL:** `https://dfy.blaze.ai/mcp` · **Sign-in:** OAuth, no API key · **Official MCP registry:** `ai.blaze.dfy/blaze`

| Assistant | From | Kind |
|---|---|---|
| [Claude](/mcp/claude) | Anthropic | chat app (claude.ai, desktop and mobile) |
| [Claude Code](/mcp/claude-code) | Anthropic | coding agent (terminal, IDE, web) |
| [ChatGPT](/mcp/chatgpt) | OpenAI | chat app |
| [Cursor](/mcp/cursor) | Anysphere | code editor |
| [Codex](/mcp/codex) | OpenAI | coding agent (CLI, IDE extension, app) |
| [Gemini CLI](/mcp/gemini) | Google | coding agent (terminal) |
| [VS Code (GitHub Copilot)](/mcp/vscode) | Microsoft | code editor |
| [Windsurf](/mcp/windsurf) | Cognition | code editor |
| [Cline](/mcp/cline) | Cline | coding agent (VS Code extension) |
| [Goose](/mcp/goose) | Block | open-source agent (desktop and CLI) |
| [Grok](/mcp/grok) | xAI | chat app |

Using an agent that isn't listed? Add `https://dfy.blaze.ai/mcp` as a remote (Streamable HTTP) MCP server. If it only runs
local servers, use `npx -y mcp-remote https://dfy.blaze.ai/mcp`. Agents can read [blaze.ai/skill.md](/skill.md) to learn how
to use Blaze.
