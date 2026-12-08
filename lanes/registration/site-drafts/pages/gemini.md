---
title: 'Connect Blaze to Gemini CLI: AI social media and marketing from Gemini CLI'
description: Add Blaze's MCP server to Gemini CLI in under a minute and let Gemini CLI write, schedule and publish your social posts.
slug: /mcp/gemini
agent: gemini
verified: false
draft: true
---
# Connect Blaze to Gemini CLI

Do your business's marketing from Gemini CLI. Connect Blaze once and ask Gemini CLI to write, schedule and publish posts in
your brand voice, make graphics and short videos from your own photos, draft replies to comments, and tell you
what's working on social and in Google Search.

| | |
|---|---|
| MCP server URL | `https://dfy.blaze.ai/mcp` |
| Sign-in | OAuth (no API key) |
| Works with | [Instagram](/mcp/gemini/instagram), [Facebook](/mcp/gemini/facebook), [LinkedIn](/mcp/gemini/linkedin), [X (Twitter)](/mcp/gemini/x), [Threads](/mcp/gemini/threads), [Bluesky](/mcp/gemini/bluesky), [Google Business Profile](/mcp/gemini/google-business-profile) |

## Set up Blaze in Gemini CLI

1. Run `gemini mcp add --transport http blaze https://dfy.blaze.ai/mcp`.
2. Start Gemini CLI and run `/mcp auth blaze`. Sign in to Blaze in the browser and approve.

Or add Blaze to `~/.gemini/settings.json` by hand:

```json
{
  "mcpServers": {
    "blaze": { "httpUrl": "https://dfy.blaze.ai/mcp" }
  }
}
```

- In the Gemini app (gemini.google.com), custom connectors are only offered on personal Google accounts, not Google Workspace accounts.

## Try it

Ask Gemini CLI:

> Use Blaze to plan next week's posts for our Google Business Profile and Instagram.

## What Gemini CLI can do with Blaze

- **Post and schedule**: draft, schedule or publish single posts and threads to Instagram, Facebook, LinkedIn, X, Threads, Bluesky and your Google Business Profile.
- **Stay on brand**: read and update your brand kit (voice, colors, fonts, logos, offers).
- **Make media**: design graphics, clean up your photos, and turn a photo into a short video for Reels, TikTok and Shorts.
- **Plan**: pull post ideas and your best posting times.
- **Learn what works**: followers and views per account, your top posts, and your Google Search results and suggestions.
- **Reply**: draft answers to comments and reviews for you to send.

## FAQ

**Is Blaze free to use with Gemini CLI?**

Connecting is free. You need a Blaze account; new accounts start with a free trial at https://dfy.blaze.ai/signup.

**Do I need an API key?**

No. Blaze uses OAuth: Gemini CLI opens a Blaze sign-in window and you approve access. You can disconnect it any time in Blaze under Integrations > AI assistants.

**Will Gemini CLI post without asking me?**

No. New posts are drafts unless you ask for one to be published or scheduled, and your assistant should show you the post and get your yes before it goes out.

---
New to Blaze? [Start a free trial](https://dfy.blaze.ai/signup). Using another assistant? See [all setup guides](/mcp).
