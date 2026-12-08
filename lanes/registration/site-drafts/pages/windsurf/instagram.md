---
title: Post to Instagram from Windsurf with Blaze
description: Schedule and publish Instagram posts from Windsurf using Blaze's MCP server. Setup takes a minute, no API key.
slug: /mcp/windsurf/instagram
agent: windsurf
platform: instagram
verified: false
draft: true
---
# Post to Instagram from Windsurf with Blaze

Connect Blaze to Windsurf and your assistant can write, schedule and publish Instagram posts for your business, in your
brand voice. Posts with 1 to 10 images and Stories. Instagram connects through Facebook (a Business or Creator account linked to a Facebook Page).

## 1. Connect your Instagram account in Blaze

Sign in at [dfy.blaze.ai](https://dfy.blaze.ai/signup) and connect Instagram under Integrations, or ask Windsurf to "connect my Instagram
account with Blaze": it will give you a link to approve on Instagram's own screen.

## 2. Add Blaze to Windsurf

1. Open **Windsurf Settings > Cascade > MCP Servers** and click **View raw config** (or **Add custom server**).
2. Add the config below and save. Windsurf opens a browser for you to sign in to Blaze and approve.

Or add Blaze to `~/.codeium/windsurf/mcp_config.json` by hand:

```json
{
  "mcpServers": {
    "blaze": { "serverUrl": "https://dfy.blaze.ai/mcp" }
  }
}
```

## 3. Ask Windsurf

> Post this photo to Instagram tomorrow at 9am with a caption in our brand voice.

Windsurf drafts the post with Blaze, shows it to you, and schedules or publishes it to Instagram once you say yes. You
can also see and edit it on Blaze's calendar.

## FAQ

**Can Windsurf post to Instagram through Blaze?**

Yes, once your Instagram account is connected in Blaze. Posts with 1 to 10 images and Stories. Instagram connects through Facebook (a Business or Creator account linked to a Facebook Page).

**Is Blaze free to use with Windsurf?**

Connecting is free. You need a Blaze account; new accounts start with a free trial at https://dfy.blaze.ai/signup.

**Do I need an API key?**

No. Blaze uses OAuth: Windsurf opens a Blaze sign-in window and you approve access. You can disconnect it any time in Blaze under Integrations > AI assistants.

**Will Windsurf post without asking me?**

No. New posts are drafts unless you ask for one to be published or scheduled, and your assistant should show you the post and get your yes before it goes out.

---
[Set up Blaze in Windsurf](/mcp/windsurf) · [All setup guides](/mcp)
