---
title: Post to LinkedIn from Gemini CLI with Blaze
description: Schedule and publish LinkedIn posts from Gemini CLI using Blaze's MCP server. Setup takes a minute, no API key.
slug: /mcp/gemini/linkedin
agent: gemini
platform: linkedin
verified: false
draft: true
---
# Post to LinkedIn from Gemini CLI with Blaze

Connect Blaze to Gemini CLI and your assistant can write, schedule and publish LinkedIn posts for your business, in your
brand voice. Posts from a personal profile or a Company Page, with images.

## 1. Connect your LinkedIn account in Blaze

Sign in at [dfy.blaze.ai](https://dfy.blaze.ai/signup) and connect LinkedIn under Integrations, or ask Gemini CLI to "connect my LinkedIn
account with Blaze": it will give you a link to approve on LinkedIn's own screen.

## 2. Add Blaze to Gemini CLI

1. Run `gemini mcp add --transport http blaze https://dfy.blaze.ai/mcp`.
2. Start Gemini CLI and run `/mcp auth blaze`. Sign in to Blaze in the browser and approve.

Or add Blaze to `~/.gemini/settings.json` by hand:

```json
{
  "mcpServers": {
    "blaze": { "httpUrl": "https://dfy.blaze.ai/mcp" }
  }
}
```

- In the Gemini app (gemini.google.com), custom connectors are only offered on personal Google accounts, not Google Workspace accounts.

## 3. Ask Gemini CLI

> Draft a LinkedIn post from our Company Page about the new hire, and show it to me before it goes out.

Gemini CLI drafts the post with Blaze, shows it to you, and schedules or publishes it to LinkedIn once you say yes. You
can also see and edit it on Blaze's calendar.

## FAQ

**Can Gemini CLI post to LinkedIn through Blaze?**

Yes, once your LinkedIn account is connected in Blaze. Posts from a personal profile or a Company Page, with images.

**Is Blaze free to use with Gemini CLI?**

Connecting is free. You need a Blaze account; new accounts start with a free trial at https://dfy.blaze.ai/signup.

**Do I need an API key?**

No. Blaze uses OAuth: Gemini CLI opens a Blaze sign-in window and you approve access. You can disconnect it any time in Blaze under Integrations > AI assistants.

**Will Gemini CLI post without asking me?**

No. New posts are drafts unless you ask for one to be published or scheduled, and your assistant should show you the post and get your yes before it goes out.

---
[Set up Blaze in Gemini CLI](/mcp/gemini) · [All setup guides](/mcp)
