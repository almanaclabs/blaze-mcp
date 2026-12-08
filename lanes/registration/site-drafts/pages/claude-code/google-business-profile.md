---
title: Post to Google Business Profile from Claude Code with Blaze
description: Schedule and publish Google Business Profile posts from Claude Code using Blaze's MCP server. Setup takes a minute, no API key.
slug: /mcp/claude-code/google-business-profile
agent: claude-code
platform: google-business-profile
verified: false
draft: true
---
# Post to Google Business Profile from Claude Code with Blaze

Connect Blaze to Claude Code and your assistant can write, schedule and publish Google Business Profile posts for your business, in your
brand voice. Updates and offers on the business's Google listing: one photo, up to 1,500 characters, with a Learn more or Call button.

## 1. Connect your Google Business Profile account in Blaze

Sign in at [dfy.blaze.ai](https://dfy.blaze.ai/signup) and connect Google Business Profile under Integrations, or ask Claude Code to "connect my Google Business Profile
account with Blaze": it will give you a link to approve on Google Business Profile's own screen.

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

> Add an offer to our Google listing for 20% off this weekend, with a Call button.

Claude Code drafts the post with Blaze, shows it to you, and schedules or publishes it to Google Business Profile once you say yes. You
can also see and edit it on Blaze's calendar.

## FAQ

**Can Claude Code post to Google Business Profile through Blaze?**

Yes, once your Google Business Profile account is connected in Blaze. Updates and offers on the business's Google listing: one photo, up to 1,500 characters, with a Learn more or Call button.

**Is Blaze free to use with Claude Code?**

Connecting is free. You need a Blaze account; new accounts start with a free trial at https://dfy.blaze.ai/signup.

**Do I need an API key?**

No. Blaze uses OAuth: Claude Code opens a Blaze sign-in window and you approve access. You can disconnect it any time in Blaze under Integrations > AI assistants.

**Will Claude Code post without asking me?**

No. New posts are drafts unless you ask for one to be published or scheduled, and your assistant should show you the post and get your yes before it goes out.

---
[Set up Blaze in Claude Code](/mcp/claude-code) · [All setup guides](/mcp)
