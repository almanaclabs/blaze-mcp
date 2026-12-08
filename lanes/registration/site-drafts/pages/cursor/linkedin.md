---
title: Post to LinkedIn from Cursor with Blaze
description: Schedule and publish LinkedIn posts from Cursor using Blaze's MCP server. Setup takes a minute, no API key.
slug: /mcp/cursor/linkedin
agent: cursor
platform: linkedin
verified: false
draft: true
---
# Post to LinkedIn from Cursor with Blaze

Connect Blaze to Cursor and your assistant can write, schedule and publish LinkedIn posts for your business, in your
brand voice. Posts from a personal profile or a Company Page, with images.

## 1. Connect your LinkedIn account in Blaze

Sign in at [dfy.blaze.ai](https://dfy.blaze.ai/signup) and connect LinkedIn under Integrations, or ask Cursor to "connect my LinkedIn
account with Blaze": it will give you a link to approve on LinkedIn's own screen.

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

> Draft a LinkedIn post from our Company Page about the new hire, and show it to me before it goes out.

Cursor drafts the post with Blaze, shows it to you, and schedules or publishes it to LinkedIn once you say yes. You
can also see and edit it on Blaze's calendar.

## FAQ

**Can Cursor post to LinkedIn through Blaze?**

Yes, once your LinkedIn account is connected in Blaze. Posts from a personal profile or a Company Page, with images.

**Is Blaze free to use with Cursor?**

Connecting is free. You need a Blaze account; new accounts start with a free trial at https://dfy.blaze.ai/signup.

**Do I need an API key?**

No. Blaze uses OAuth: Cursor opens a Blaze sign-in window and you approve access. You can disconnect it any time in Blaze under Integrations > AI assistants.

**Will Cursor post without asking me?**

No. New posts are drafts unless you ask for one to be published or scheduled, and your assistant should show you the post and get your yes before it goes out.

---
[Set up Blaze in Cursor](/mcp/cursor) · [All setup guides](/mcp)
