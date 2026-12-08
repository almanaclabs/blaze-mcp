---
title: Post to Google Business Profile from Cline with Blaze
description: Schedule and publish Google Business Profile posts from Cline using Blaze's MCP server. Setup takes a minute, no API key.
slug: /mcp/cline/google-business-profile
agent: cline
platform: google-business-profile
verified: false
draft: true
---
# Post to Google Business Profile from Cline with Blaze

Connect Blaze to Cline and your assistant can write, schedule and publish Google Business Profile posts for your business, in your
brand voice. Updates and offers on the business's Google listing: one photo, up to 1,500 characters, with a Learn more or Call button.

## 1. Connect your Google Business Profile account in Blaze

Sign in at [dfy.blaze.ai](https://dfy.blaze.ai/signup) and connect Google Business Profile under Integrations, or ask Cline to "connect my Google Business Profile
account with Blaze": it will give you a link to approve on Google Business Profile's own screen.

## 2. Add Blaze to Cline

1. Open Cline, click the **MCP Servers** icon and choose **Remote Servers**.
2. Name it `blaze`, paste `https://dfy.blaze.ai/mcp`, choose **Streamable HTTP** and click **Add Server**.
3. Sign in to Blaze in the browser window that opens and approve.

Or add Blaze to `cline_mcp_settings.json` by hand:

```json
{
  "mcpServers": {
    "blaze": { "type": "streamableHttp", "url": "https://dfy.blaze.ai/mcp" }
  }
}
```

## 3. Ask Cline

> Add an offer to our Google listing for 20% off this weekend, with a Call button.

Cline drafts the post with Blaze, shows it to you, and schedules or publishes it to Google Business Profile once you say yes. You
can also see and edit it on Blaze's calendar.

## FAQ

**Can Cline post to Google Business Profile through Blaze?**

Yes, once your Google Business Profile account is connected in Blaze. Updates and offers on the business's Google listing: one photo, up to 1,500 characters, with a Learn more or Call button.

**Is Blaze free to use with Cline?**

Connecting is free. You need a Blaze account; new accounts start with a free trial at https://dfy.blaze.ai/signup.

**Do I need an API key?**

No. Blaze uses OAuth: Cline opens a Blaze sign-in window and you approve access. You can disconnect it any time in Blaze under Integrations > AI assistants.

**Will Cline post without asking me?**

No. New posts are drafts unless you ask for one to be published or scheduled, and your assistant should show you the post and get your yes before it goes out.

---
[Set up Blaze in Cline](/mcp/cline) · [All setup guides](/mcp)
