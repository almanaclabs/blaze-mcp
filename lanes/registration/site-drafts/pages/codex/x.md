---
title: Post to X (Twitter) from Codex with Blaze
description: Schedule and publish X (Twitter) posts from Codex using Blaze's MCP server. Setup takes a minute, no API key.
slug: /mcp/codex/x
agent: codex
platform: x
verified: false
draft: true
---
# Post to X (Twitter) from Codex with Blaze

Connect Blaze to Codex and your assistant can write, schedule and publish X (Twitter) posts for your business, in your
brand voice. Single posts and threads, up to 4 images per post.

## 1. Connect your X (Twitter) account in Blaze

Sign in at [dfy.blaze.ai](https://dfy.blaze.ai/signup) and connect X (Twitter) under Integrations, or ask Codex to "connect my X (Twitter)
account with Blaze": it will give you a link to approve on X (Twitter)'s own screen.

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

> Turn this blog post into a 5-part X thread and schedule it for Tuesday at 10am.

Codex drafts the post with Blaze, shows it to you, and schedules or publishes it to X (Twitter) once you say yes. You
can also see and edit it on Blaze's calendar.

## FAQ

**Can Codex post to X (Twitter) through Blaze?**

Yes, once your X (Twitter) account is connected in Blaze. Single posts and threads, up to 4 images per post.

**Is Blaze free to use with Codex?**

Connecting is free. You need a Blaze account; new accounts start with a free trial at https://dfy.blaze.ai/signup.

**Do I need an API key?**

No. Blaze uses OAuth: Codex opens a Blaze sign-in window and you approve access. You can disconnect it any time in Blaze under Integrations > AI assistants.

**Will Codex post without asking me?**

No. New posts are drafts unless you ask for one to be published or scheduled, and your assistant should show you the post and get your yes before it goes out.

---
[Set up Blaze in Codex](/mcp/codex) · [All setup guides](/mcp)
