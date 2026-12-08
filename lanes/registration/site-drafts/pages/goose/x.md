---
title: Post to X (Twitter) from Goose with Blaze
description: Schedule and publish X (Twitter) posts from Goose using Blaze's MCP server. Setup takes a minute, no API key.
slug: /mcp/goose/x
agent: goose
platform: x
verified: false
draft: true
---
# Post to X (Twitter) from Goose with Blaze

Connect Blaze to Goose and your assistant can write, schedule and publish X (Twitter) posts for your business, in your
brand voice. Single posts and threads, up to 4 images per post.

## 1. Connect your X (Twitter) account in Blaze

Sign in at [dfy.blaze.ai](https://dfy.blaze.ai/signup) and connect X (Twitter) under Integrations, or ask Goose to "connect my X (Twitter)
account with Blaze": it will give you a link to approve on X (Twitter)'s own screen.

## 2. Add Blaze to Goose

1. In Goose Desktop open **Extensions > Add custom extension**; in the CLI run `goose configure` and choose **Add Extension > Remote Extension (Streamable HTTP)**.
2. Name it `blaze` and use `https://dfy.blaze.ai/mcp` as the endpoint.
3. Sign in to Blaze in the browser when Goose asks, and approve.

## 3. Ask Goose

> Turn this blog post into a 5-part X thread and schedule it for Tuesday at 10am.

Goose drafts the post with Blaze, shows it to you, and schedules or publishes it to X (Twitter) once you say yes. You
can also see and edit it on Blaze's calendar.

## FAQ

**Can Goose post to X (Twitter) through Blaze?**

Yes, once your X (Twitter) account is connected in Blaze. Single posts and threads, up to 4 images per post.

**Is Blaze free to use with Goose?**

Connecting is free. You need a Blaze account; new accounts start with a free trial at https://dfy.blaze.ai/signup.

**Do I need an API key?**

No. Blaze uses OAuth: Goose opens a Blaze sign-in window and you approve access. You can disconnect it any time in Blaze under Integrations > AI assistants.

**Will Goose post without asking me?**

No. New posts are drafts unless you ask for one to be published or scheduled, and your assistant should show you the post and get your yes before it goes out.

---
[Set up Blaze in Goose](/mcp/goose) · [All setup guides](/mcp)
