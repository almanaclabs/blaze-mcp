---
title: 'Connect Blaze to Codex: AI social media and marketing from Codex'
description: Add Blaze's MCP server to Codex in under a minute and let Codex write, schedule and publish your social posts.
slug: /mcp/codex
agent: codex
verified: false
draft: true
---
# Connect Blaze to Codex

Do your business's marketing from Codex. Connect Blaze once and ask Codex to write, schedule and publish posts in
your brand voice, make graphics and short videos from your own photos, draft replies to comments, and tell you
what's working on social and in Google Search.

| | |
|---|---|
| MCP server URL | `https://dfy.blaze.ai/mcp` |
| Sign-in | OAuth (no API key) |
| Works with | [Instagram](/mcp/codex/instagram), [Facebook](/mcp/codex/facebook), [LinkedIn](/mcp/codex/linkedin), [X (Twitter)](/mcp/codex/x), [Threads](/mcp/codex/threads), [Bluesky](/mcp/codex/bluesky), [Google Business Profile](/mcp/codex/google-business-profile) |

## Set up Blaze in Codex

1. Run `codex mcp add blaze --url https://dfy.blaze.ai/mcp`.
2. Run `codex mcp login blaze`, sign in to Blaze in the browser and approve.
3. Start Codex; `/mcp` lists Blaze and its tools.

Or add Blaze to `~/.codex/config.toml` by hand:

```toml
[mcp_servers.blaze]
url = "https://dfy.blaze.ai/mcp"
```

- The Codex IDE extension and app read the same config.toml.

## Try it

Ask Codex:

> Use Blaze to draft an X thread about what changed in this repo this week.

## What Codex can do with Blaze

- **Post and schedule**: draft, schedule or publish single posts and threads to Instagram, Facebook, LinkedIn, X, Threads, Bluesky and your Google Business Profile.
- **Stay on brand**: read and update your brand kit (voice, colors, fonts, logos, offers).
- **Make media**: design graphics, clean up your photos, and turn a photo into a short video for Reels, TikTok and Shorts.
- **Plan**: pull post ideas and your best posting times.
- **Learn what works**: followers and views per account, your top posts, and your Google Search results and suggestions.
- **Reply**: draft answers to comments and reviews for you to send.

## FAQ

**Is Blaze free to use with Codex?**

Connecting is free. You need a Blaze account; new accounts start with a free trial at https://dfy.blaze.ai/signup.

**Do I need an API key?**

No. Blaze uses OAuth: Codex opens a Blaze sign-in window and you approve access. You can disconnect it any time in Blaze under Integrations > AI assistants.

**Will Codex post without asking me?**

No. New posts are drafts unless you ask for one to be published or scheduled, and your assistant should show you the post and get your yes before it goes out.

---
New to Blaze? [Start a free trial](https://dfy.blaze.ai/signup). Using another assistant? See [all setup guides](/mcp).
