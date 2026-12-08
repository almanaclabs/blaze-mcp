---
title: Post to Facebook from Cursor with Blaze
description: Schedule and publish Facebook posts from Cursor using Blaze's MCP server. Setup takes a minute, no API key.
slug: /mcp/cursor/facebook
agent: cursor
platform: facebook
verified: false
draft: true
---
# Post to Facebook from Cursor with Blaze

Connect Blaze to Cursor and your assistant can write, schedule and publish Facebook posts for your business, in your
brand voice. Page posts with up to 10 images.

## 1. Connect your Facebook account in Blaze

Sign in at [dfy.blaze.ai](https://dfy.blaze.ai/signup) and connect Facebook under Integrations, or ask Cursor to "connect my Facebook
account with Blaze": it will give you a link to approve on Facebook's own screen.

## 2. Add Blaze to Cursor

[**Add to Cursor**](https://cursor.com/en/install-mcp?name=blaze&config=eyJ1cmwiOiJodHRwczovL2RmeS5ibGF6ZS5haS9tY3AifQ==)

1. Click **Add to Cursor** above, or open **Cursor Settings > MCP & Integrations > New MCP server** and paste the config below.
2. Cursor shows Blaze as **Needs login**. Click it, sign in to Blaze in the browser and approve.

Or add Blaze to `~/.cursor/mcp.json` by hand:

```json
{
  "mcpServers": {
    "blaze": { "url": "https://dfy.blaze.ai/mcp" }
  }
}
```

## 3. Ask Cursor

> Share our holiday hours on our Facebook Page this afternoon.

Cursor drafts the post with Blaze, shows it to you, and schedules or publishes it to Facebook once you say yes. You
can also see and edit it on Blaze's calendar.

## FAQ

**Can Cursor post to Facebook through Blaze?**

Yes, once your Facebook account is connected in Blaze. Page posts with up to 10 images.

**Is Blaze free to use with Cursor?**

Connecting is free. You need a Blaze account; new accounts start with a free trial at https://dfy.blaze.ai/signup.

**Do I need an API key?**

No. Blaze uses OAuth: Cursor opens a Blaze sign-in window and you approve access. You can disconnect it any time in Blaze under Integrations > AI assistants.

**Will Cursor post without asking me?**

No. New posts are drafts unless you ask for one to be published or scheduled, and your assistant should show you the post and get your yes before it goes out.

---
[Set up Blaze in Cursor](/mcp/cursor) · [All setup guides](/mcp)
