---
title: Post to LinkedIn from Claude with Blaze
description: Schedule and publish LinkedIn posts from Claude using Blaze's MCP server. Setup takes a minute, no API key.
slug: /mcp/claude/linkedin
agent: claude
platform: linkedin
verified: false
draft: true
---
# Post to LinkedIn from Claude with Blaze

Connect Blaze to Claude and your assistant can write, schedule and publish LinkedIn posts for your business, in your
brand voice. Posts from a personal profile or a Company Page, with images.

## 1. Connect your LinkedIn account in Blaze

Sign in at [dfy.blaze.ai](https://dfy.blaze.ai/signup) and connect LinkedIn under Integrations, or ask Claude to "connect my LinkedIn
account with Blaze": it will give you a link to approve on LinkedIn's own screen.

## 2. Add Blaze to Claude

> Blaze is being submitted to Claude's connector directory. Once it is listed, search for Blaze under Connectors and click Connect instead of the steps below.

1. Open Claude and go to **Settings > Connectors**.
2. Click **Add custom connector**.
3. Name it `Blaze` and paste `https://dfy.blaze.ai/mcp` as the URL. Leave the OAuth fields empty.
4. Click **Add**, then **Connect**. Sign in to Blaze in the window that opens and approve access.
5. In a new chat, open the tools menu and make sure Blaze is switched on.

- On Team and Enterprise plans an owner may have to add the connector for the organization first.

## 3. Ask Claude

> Draft a LinkedIn post from our Company Page about the new hire, and show it to me before it goes out.

Claude drafts the post with Blaze, shows it to you, and schedules or publishes it to LinkedIn once you say yes. You
can also see and edit it on Blaze's calendar.

## FAQ

**Can Claude post to LinkedIn through Blaze?**

Yes, once your LinkedIn account is connected in Blaze. Posts from a personal profile or a Company Page, with images.

**Is Blaze free to use with Claude?**

Connecting is free. You need a Blaze account; new accounts start with a free trial at https://dfy.blaze.ai/signup.

**Do I need an API key?**

No. Blaze uses OAuth: Claude opens a Blaze sign-in window and you approve access. You can disconnect it any time in Blaze under Integrations > AI assistants.

**Will Claude post without asking me?**

No. New posts are drafts unless you ask for one to be published or scheduled, and your assistant should show you the post and get your yes before it goes out.

---
[Set up Blaze in Claude](/mcp/claude) · [All setup guides](/mcp)
