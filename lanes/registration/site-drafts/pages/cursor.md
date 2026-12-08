---
title: 'Connect Blaze to Cursor: AI social media and marketing from Cursor'
description: Add Blaze's MCP server to Cursor in under a minute and let Cursor write, schedule and publish your social posts.
slug: /mcp/cursor
agent: cursor
verified: false
draft: true
---
# Connect Blaze to Cursor

Do your business's marketing from Cursor. Connect Blaze once and ask Cursor to write, schedule and publish posts in
your brand voice, make graphics and short videos from your own photos, draft replies to comments, and tell you
what's working on social and in Google Search.

| | |
|---|---|
| MCP server URL | `https://dfy.blaze.ai/mcp` |
| Sign-in | OAuth (no API key) |
| Works with | [Instagram](/mcp/cursor/instagram), [Facebook](/mcp/cursor/facebook), [LinkedIn](/mcp/cursor/linkedin), [X (Twitter)](/mcp/cursor/x), [Threads](/mcp/cursor/threads), [Bluesky](/mcp/cursor/bluesky), [Google Business Profile](/mcp/cursor/google-business-profile) |

## Set up Blaze in Cursor

[**Add to Cursor**](https://cursor.com/en/install-mcp?name=blaze&config=eyJ1cmwiOiJodHRwczovL2RmeS5ibGF6ZS5haS9tY3AifQ==)

1. Click **Add to Cursor** above, or open **Cursor Settings > MCP & Integrations > New MCP server** and paste the config below.
2. Cursor shows Blaze as **Needs login**. Click it, sign in to Blaze in the browser and approve.

Or add Blaze to `~/.cursor/mcp.json` by hand:

```json
{
  "mcpServers": {
    "blaze": { "url": "https://dfy.blaze.ai/mcp" }
  }
}
```

## Try it

Ask Cursor:

> Write a launch post for the feature in this branch and save it as a Blaze draft for LinkedIn and X.

## What Cursor can do with Blaze

- **Post and schedule**: draft, schedule or publish single posts and threads to Instagram, Facebook, LinkedIn, X, Threads, Bluesky and your Google Business Profile.
- **Stay on brand**: read and update your brand kit (voice, colors, fonts, logos, offers).
- **Make media**: design graphics, clean up your photos, and turn a photo into a short video for Reels, TikTok and Shorts.
- **Plan**: pull post ideas and your best posting times.
- **Learn what works**: followers and views per account, your top posts, and your Google Search results and suggestions.
- **Reply**: draft answers to comments and reviews for you to send.

## FAQ

**Is Blaze free to use with Cursor?**

Connecting is free. You need a Blaze account; new accounts start with a free trial at https://dfy.blaze.ai/signup.

**Do I need an API key?**

No. Blaze uses OAuth: Cursor opens a Blaze sign-in window and you approve access. You can disconnect it any time in Blaze under Integrations > AI assistants.

**Will Cursor post without asking me?**

No. New posts are drafts unless you ask for one to be published or scheduled, and your assistant should show you the post and get your yes before it goes out.

---
New to Blaze? [Start a free trial](https://dfy.blaze.ai/signup). Using another assistant? See [all setup guides](/mcp).
