---
title: 'Connect Blaze to Windsurf: AI social media and marketing from Windsurf'
description: Add Blaze's MCP server to Windsurf in under a minute and let Windsurf write, schedule and publish your social posts.
slug: /mcp/windsurf
agent: windsurf
verified: false
draft: true
---
# Connect Blaze to Windsurf

Do your business's marketing from Windsurf. Connect Blaze once and ask Windsurf to write, schedule and publish posts in
your brand voice, make graphics and short videos from your own photos, draft replies to comments, and tell you
what's working on social and in Google Search.

| | |
|---|---|
| MCP server URL | `https://dfy.blaze.ai/mcp` |
| Sign-in | OAuth (no API key) |
| Works with | [Instagram](/mcp/windsurf/instagram), [Facebook](/mcp/windsurf/facebook), [LinkedIn](/mcp/windsurf/linkedin), [X (Twitter)](/mcp/windsurf/x), [Threads](/mcp/windsurf/threads), [Bluesky](/mcp/windsurf/bluesky), [Google Business Profile](/mcp/windsurf/google-business-profile) |

## Set up Blaze in Windsurf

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

## Try it

Ask Windsurf:

> Use Blaze to schedule a Threads post about our new pricing for Monday at 10am.

## What Windsurf can do with Blaze

- **Post and schedule**: draft, schedule or publish single posts and threads to Instagram, Facebook, LinkedIn, X, Threads, Bluesky and your Google Business Profile.
- **Stay on brand**: read and update your brand kit (voice, colors, fonts, logos, offers).
- **Make media**: design graphics, clean up your photos, and turn a photo into a short video for Reels, TikTok and Shorts.
- **Plan**: pull post ideas and your best posting times.
- **Learn what works**: followers and views per account, your top posts, and your Google Search results and suggestions.
- **Reply**: draft answers to comments and reviews for you to send.

## FAQ

**Is Blaze free to use with Windsurf?**

Connecting is free. You need a Blaze account; new accounts start with a free trial at https://dfy.blaze.ai/signup.

**Do I need an API key?**

No. Blaze uses OAuth: Windsurf opens a Blaze sign-in window and you approve access. You can disconnect it any time in Blaze under Integrations > AI assistants.

**Will Windsurf post without asking me?**

No. New posts are drafts unless you ask for one to be published or scheduled, and your assistant should show you the post and get your yes before it goes out.

---
New to Blaze? [Start a free trial](https://dfy.blaze.ai/signup). Using another assistant? See [all setup guides](/mcp).
