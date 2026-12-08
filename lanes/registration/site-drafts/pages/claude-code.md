---
title: 'Connect Blaze to Claude Code: AI social media and marketing from Claude Code'
description: Add Blaze's MCP server to Claude Code in under a minute and let Claude Code write, schedule and publish your social posts.
slug: /mcp/claude-code
agent: claude-code
verified: false
draft: true
---
# Connect Blaze to Claude Code

Do your business's marketing from Claude Code. Connect Blaze once and ask Claude Code to write, schedule and publish posts in
your brand voice, make graphics and short videos from your own photos, draft replies to comments, and tell you
what's working on social and in Google Search.

| | |
|---|---|
| MCP server URL | `https://dfy.blaze.ai/mcp` |
| Sign-in | OAuth (no API key) |
| Works with | [Instagram](/mcp/claude-code/instagram), [Facebook](/mcp/claude-code/facebook), [LinkedIn](/mcp/claude-code/linkedin), [X (Twitter)](/mcp/claude-code/x), [Threads](/mcp/claude-code/threads), [Bluesky](/mcp/claude-code/bluesky), [Google Business Profile](/mcp/claude-code/google-business-profile) |

## Set up Blaze in Claude Code

1. Run `claude mcp add --transport http blaze https://dfy.blaze.ai/mcp`.
2. Start Claude Code, type `/mcp`, choose **blaze** and **Authenticate**. Sign in to Blaze in the browser and approve.

Or add Blaze to `.mcp.json (project) or ~/.claude.json (user)` by hand:

```json
{
  "mcpServers": {
    "blaze": { "type": "http", "url": "https://dfy.blaze.ai/mcp" }
  }
}
```

## Try it

Ask Claude Code:

> Read our Blaze brand kit and draft three LinkedIn posts announcing the release in this repo's CHANGELOG.

## What Claude Code can do with Blaze

- **Post and schedule**: draft, schedule or publish single posts and threads to Instagram, Facebook, LinkedIn, X, Threads, Bluesky and your Google Business Profile.
- **Stay on brand**: read and update your brand kit (voice, colors, fonts, logos, offers).
- **Make media**: design graphics, clean up your photos, and turn a photo into a short video for Reels, TikTok and Shorts.
- **Plan**: pull post ideas and your best posting times.
- **Learn what works**: followers and views per account, your top posts, and your Google Search results and suggestions.
- **Reply**: draft answers to comments and reviews for you to send.

## FAQ

**Is Blaze free to use with Claude Code?**

Connecting is free. You need a Blaze account; new accounts start with a free trial at https://dfy.blaze.ai/signup.

**Do I need an API key?**

No. Blaze uses OAuth: Claude Code opens a Blaze sign-in window and you approve access. You can disconnect it any time in Blaze under Integrations > AI assistants.

**Will Claude Code post without asking me?**

No. New posts are drafts unless you ask for one to be published or scheduled, and your assistant should show you the post and get your yes before it goes out.

---
New to Blaze? [Start a free trial](https://dfy.blaze.ai/signup). Using another assistant? See [all setup guides](/mcp).
