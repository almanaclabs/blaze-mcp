---
title: 'Connect Blaze to Cline: AI social media and marketing from Cline'
description: Add Blaze's MCP server to Cline in under a minute and let Cline write, schedule and publish your social posts.
slug: /mcp/cline
agent: cline
verified: false
draft: true
---
# Connect Blaze to Cline

Do your business's marketing from Cline. Connect Blaze once and ask Cline to write, schedule and publish posts in
your brand voice, make graphics and short videos from your own photos, draft replies to comments, and tell you
what's working on social and in Google Search.

| | |
|---|---|
| MCP server URL | `https://dfy.blaze.ai/mcp` |
| Sign-in | OAuth (no API key) |
| Works with | [Instagram](/mcp/cline/instagram), [Facebook](/mcp/cline/facebook), [LinkedIn](/mcp/cline/linkedin), [X (Twitter)](/mcp/cline/x), [Threads](/mcp/cline/threads), [Bluesky](/mcp/cline/bluesky), [Google Business Profile](/mcp/cline/google-business-profile) |

## Set up Blaze in Cline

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

## Try it

Ask Cline:

> Use Blaze to turn our README's feature list into a week of X posts, saved as drafts.

## What Cline can do with Blaze

- **Post and schedule**: draft, schedule or publish single posts and threads to Instagram, Facebook, LinkedIn, X, Threads, Bluesky and your Google Business Profile.
- **Stay on brand**: read and update your brand kit (voice, colors, fonts, logos, offers).
- **Make media**: design graphics, clean up your photos, and turn a photo into a short video for Reels, TikTok and Shorts.
- **Plan**: pull post ideas and your best posting times.
- **Learn what works**: followers and views per account, your top posts, and your Google Search results and suggestions.
- **Reply**: draft answers to comments and reviews for you to send.

## FAQ

**Is Blaze free to use with Cline?**

Connecting is free. You need a Blaze account; new accounts start with a free trial at https://dfy.blaze.ai/signup.

**Do I need an API key?**

No. Blaze uses OAuth: Cline opens a Blaze sign-in window and you approve access. You can disconnect it any time in Blaze under Integrations > AI assistants.

**Will Cline post without asking me?**

No. New posts are drafts unless you ask for one to be published or scheduled, and your assistant should show you the post and get your yes before it goes out.

---
New to Blaze? [Start a free trial](https://dfy.blaze.ai/signup). Using another assistant? See [all setup guides](/mcp).
