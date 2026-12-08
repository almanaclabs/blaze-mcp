---
title: Post to Instagram from Gemini CLI with Blaze
description: Schedule and publish Instagram posts from Gemini CLI using Blaze's MCP server. Setup takes a minute, no API key.
slug: /mcp/gemini/instagram
agent: gemini
platform: instagram
verified: false
draft: true
---
# Post to Instagram from Gemini CLI with Blaze

Connect Blaze to Gemini CLI and your assistant can write, schedule and publish Instagram posts for your business, in your
brand voice. Posts with 1 to 10 images and Stories. Instagram connects through Facebook (a Business or Creator account linked to a Facebook Page).

## 1. Connect your Instagram account in Blaze

Sign in at [dfy.blaze.ai](https://dfy.blaze.ai/signup) and connect Instagram under Integrations, or ask Gemini CLI to "connect my Instagram
account with Blaze": it will give you a link to approve on Instagram's own screen.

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

> Post this photo to Instagram tomorrow at 9am with a caption in our brand voice.

Gemini CLI drafts the post with Blaze, shows it to you, and schedules or publishes it to Instagram once you say yes. You
can also see and edit it on Blaze's calendar.

## FAQ

**Can Gemini CLI post to Instagram through Blaze?**

Yes, once your Instagram account is connected in Blaze. Posts with 1 to 10 images and Stories. Instagram connects through Facebook (a Business or Creator account linked to a Facebook Page).

**Is Blaze free to use with Gemini CLI?**

Connecting is free. You need a Blaze account; new accounts start with a free trial at https://dfy.blaze.ai/signup.

**Do I need an API key?**

No. Blaze uses OAuth: Gemini CLI opens a Blaze sign-in window and you approve access. You can disconnect it any time in Blaze under Integrations > AI assistants.

**Will Gemini CLI post without asking me?**

No. New posts are drafts unless you ask for one to be published or scheduled, and your assistant should show you the post and get your yes before it goes out.

---
[Set up Blaze in Gemini CLI](/mcp/gemini) · [All setup guides](/mcp)
