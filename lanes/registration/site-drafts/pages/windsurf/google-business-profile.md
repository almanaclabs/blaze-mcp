---
title: Post to Google Business Profile from Windsurf with Blaze
description: Schedule and publish Google Business Profile posts from Windsurf using Blaze's MCP server. Setup takes a minute, no API key.
slug: /mcp/windsurf/google-business-profile
agent: windsurf
platform: google-business-profile
verified: false
draft: true
---
# Post to Google Business Profile from Windsurf with Blaze

Connect Blaze to Windsurf and your assistant can write, schedule and publish Google Business Profile posts for your business, in your
brand voice. Updates and offers on the business's Google listing: one photo, up to 1,500 characters, with a Learn more or Call button.

## 1. Connect your Google Business Profile account in Blaze

Sign in at [dfy.blaze.ai](https://dfy.blaze.ai/signup) and connect Google Business Profile under Integrations, or ask Windsurf to "connect my Google Business Profile
account with Blaze": it will give you a link to approve on Google Business Profile's own screen.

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

> Add an offer to our Google listing for 20% off this weekend, with a Call button.

Windsurf drafts the post with Blaze, shows it to you, and schedules or publishes it to Google Business Profile once you say yes. You
can also see and edit it on Blaze's calendar.

## FAQ

**Can Windsurf post to Google Business Profile through Blaze?**

Yes, once your Google Business Profile account is connected in Blaze. Updates and offers on the business's Google listing: one photo, up to 1,500 characters, with a Learn more or Call button.

**Is Blaze free to use with Windsurf?**

Connecting is free. You need a Blaze account; new accounts start with a free trial at https://dfy.blaze.ai/signup.

**Do I need an API key?**

No. Blaze uses OAuth: Windsurf opens a Blaze sign-in window and you approve access. You can disconnect it any time in Blaze under Integrations > AI assistants.

**Will Windsurf post without asking me?**

No. New posts are drafts unless you ask for one to be published or scheduled, and your assistant should show you the post and get your yes before it goes out.

---
[Set up Blaze in Windsurf](/mcp/windsurf) · [All setup guides](/mcp)
