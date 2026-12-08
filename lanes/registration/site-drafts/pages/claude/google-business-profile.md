---
title: Post to Google Business Profile from Claude with Blaze
description: Schedule and publish Google Business Profile posts from Claude using Blaze's MCP server. Setup takes a minute, no API key.
slug: /mcp/claude/google-business-profile
agent: claude
platform: google-business-profile
verified: false
draft: true
---
# Post to Google Business Profile from Claude with Blaze

Connect Blaze to Claude and your assistant can write, schedule and publish Google Business Profile posts for your business, in your
brand voice. Updates and offers on the business's Google listing: one photo, up to 1,500 characters, with a Learn more or Call button.

## 1. Connect your Google Business Profile account in Blaze

Sign in at [dfy.blaze.ai](https://dfy.blaze.ai/signup) and connect Google Business Profile under Integrations, or ask Claude to "connect my Google Business Profile
account with Blaze": it will give you a link to approve on Google Business Profile's own screen.

## 2. Add Blaze to Claude

> Blaze is being submitted to Claude's connector directory. Once it is listed, search for Blaze under Connectors and click Connect instead of the steps below.

1. Open Claude and go to **Settings > Connectors**.
2. Click **Add custom connector**.
3. Name it `Blaze` and paste `https://dfy.blaze.ai/mcp` as the URL. Leave the OAuth fields empty.
4. Click **Add**, then **Connect**. Sign in to Blaze in the window that opens and approve access.
5. In a new chat, open the tools menu and make sure Blaze is switched on.

- On Team and Enterprise plans an owner may have to add the connector for the organization first.

## 3. Ask Claude

> Add an offer to our Google listing for 20% off this weekend, with a Call button.

Claude drafts the post with Blaze, shows it to you, and schedules or publishes it to Google Business Profile once you say yes. You
can also see and edit it on Blaze's calendar.

## FAQ

**Can Claude post to Google Business Profile through Blaze?**

Yes, once your Google Business Profile account is connected in Blaze. Updates and offers on the business's Google listing: one photo, up to 1,500 characters, with a Learn more or Call button.

**Is Blaze free to use with Claude?**

Connecting is free. You need a Blaze account; new accounts start with a free trial at https://dfy.blaze.ai/signup.

**Do I need an API key?**

No. Blaze uses OAuth: Claude opens a Blaze sign-in window and you approve access. You can disconnect it any time in Blaze under Integrations > AI assistants.

**Will Claude post without asking me?**

No. New posts are drafts unless you ask for one to be published or scheduled, and your assistant should show you the post and get your yes before it goes out.

---
[Set up Blaze in Claude](/mcp/claude) · [All setup guides](/mcp)
