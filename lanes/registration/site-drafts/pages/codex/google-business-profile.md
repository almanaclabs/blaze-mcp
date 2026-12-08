---
title: Post to Google Business Profile from Codex with Blaze
description: Schedule and publish Google Business Profile posts from Codex using Blaze's MCP server. Setup takes a minute, no API key.
slug: /mcp/codex/google-business-profile
agent: codex
platform: google-business-profile
verified: false
draft: true
---
# Post to Google Business Profile from Codex with Blaze

Connect Blaze to Codex and your assistant can write, schedule and publish Google Business Profile posts for your business, in your
brand voice. Updates and offers on the business's Google listing: one photo, up to 1,500 characters, with a Learn more or Call button.

## 1. Connect your Google Business Profile account in Blaze

Sign in at [dfy.blaze.ai](https://dfy.blaze.ai/signup) and connect Google Business Profile under Integrations, or ask Codex to "connect my Google Business Profile
account with Blaze": it will give you a link to approve on Google Business Profile's own screen.

## 2. Add Blaze to Codex

1. Run `codex mcp add blaze --url https://dfy.blaze.ai/mcp`.
2. Run `codex mcp login blaze`, sign in to Blaze in the browser and approve.
3. Start Codex; `/mcp` lists Blaze and its tools.

Or add Blaze to `~/.codex/config.toml` by hand:

```toml
[mcp_servers.blaze]
url = "https://dfy.blaze.ai/mcp"
```

- The Codex IDE extension and app read the same config.toml.

## 3. Ask Codex

> Add an offer to our Google listing for 20% off this weekend, with a Call button.

Codex drafts the post with Blaze, shows it to you, and schedules or publishes it to Google Business Profile once you say yes. You
can also see and edit it on Blaze's calendar.

## FAQ

**Can Codex post to Google Business Profile through Blaze?**

Yes, once your Google Business Profile account is connected in Blaze. Updates and offers on the business's Google listing: one photo, up to 1,500 characters, with a Learn more or Call button.

**Is Blaze free to use with Codex?**

Connecting is free. You need a Blaze account; new accounts start with a free trial at https://dfy.blaze.ai/signup.

**Do I need an API key?**

No. Blaze uses OAuth: Codex opens a Blaze sign-in window and you approve access. You can disconnect it any time in Blaze under Integrations > AI assistants.

**Will Codex post without asking me?**

No. New posts are drafts unless you ask for one to be published or scheduled, and your assistant should show you the post and get your yes before it goes out.

---
[Set up Blaze in Codex](/mcp/codex) · [All setup guides](/mcp)
