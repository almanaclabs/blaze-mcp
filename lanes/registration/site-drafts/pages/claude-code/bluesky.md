---
title: Post to Bluesky from Claude Code with Blaze
description: Schedule and publish Bluesky posts from Claude Code using Blaze's MCP server. Setup takes a minute, no API key.
slug: /mcp/claude-code/bluesky
agent: claude-code
platform: bluesky
verified: false
draft: true
---
# Post to Bluesky from Claude Code with Blaze

Connect Blaze to Claude Code and your assistant can write, schedule and publish Bluesky posts for your business, in your
brand voice. Single posts and threads, up to 4 images per post.

## 1. Connect your Bluesky account in Blaze

Sign in at [dfy.blaze.ai](https://dfy.blaze.ai/signup) and connect Bluesky under Integrations, or ask Claude Code to "connect my Bluesky
account with Blaze": it will give you a link to approve on Bluesky's own screen.

## 2. Add Blaze to Claude Code

1. Run `claude mcp add --transport http blaze https://dfy.blaze.ai/mcp`.
2. Start Claude Code, type `/mcp`, choose **blaze** and **Authenticate**. Sign in to Blaze in the browser and approve.

Or add Blaze to `.mcp.json (project) or ~/.claude.json (user)` by hand:

```json
{
  "mcpServers": {
    "blaze": { "type": "http", "url": "https://dfy.blaze.ai/mcp" }
  }
}
```

## 3. Ask Claude Code

> Cross-post our latest X thread to Bluesky.

Claude Code drafts the post with Blaze, shows it to you, and schedules or publishes it to Bluesky once you say yes. You
can also see and edit it on Blaze's calendar.

## FAQ

**Can Claude Code post to Bluesky through Blaze?**

Yes, once your Bluesky account is connected in Blaze. Single posts and threads, up to 4 images per post.

**Is Blaze free to use with Claude Code?**

Connecting is free. You need a Blaze account; new accounts start with a free trial at https://dfy.blaze.ai/signup.

**Do I need an API key?**

No. Blaze uses OAuth: Claude Code opens a Blaze sign-in window and you approve access. You can disconnect it any time in Blaze under Integrations > AI assistants.

**Will Claude Code post without asking me?**

No. New posts are drafts unless you ask for one to be published or scheduled, and your assistant should show you the post and get your yes before it goes out.

---
[Set up Blaze in Claude Code](/mcp/claude-code) · [All setup guides](/mcp)
