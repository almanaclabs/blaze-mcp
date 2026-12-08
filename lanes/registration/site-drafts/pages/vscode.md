---
title: 'Connect Blaze to VS Code (GitHub Copilot): AI social media and marketing from VS Code (GitHub Copilot)'
description: Add Blaze's MCP server to VS Code (GitHub Copilot) in under a minute and let VS Code (GitHub Copilot) write, schedule and publish your social posts.
slug: /mcp/vscode
agent: vscode
verified: false
draft: true
---
# Connect Blaze to VS Code (GitHub Copilot)

Do your business's marketing from VS Code (GitHub Copilot). Connect Blaze once and ask VS Code (GitHub Copilot) to write, schedule and publish posts in
your brand voice, make graphics and short videos from your own photos, draft replies to comments, and tell you
what's working on social and in Google Search.

| | |
|---|---|
| MCP server URL | `https://dfy.blaze.ai/mcp` |
| Sign-in | OAuth (no API key) |
| Works with | [Instagram](/mcp/vscode/instagram), [Facebook](/mcp/vscode/facebook), [LinkedIn](/mcp/vscode/linkedin), [X (Twitter)](/mcp/vscode/x), [Threads](/mcp/vscode/threads), [Bluesky](/mcp/vscode/bluesky), [Google Business Profile](/mcp/vscode/google-business-profile) |

## Set up Blaze in VS Code (GitHub Copilot)

[**Install in VS Code**](https://insiders.vscode.dev/redirect/mcp/install?name=blaze&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fdfy.blaze.ai%2Fmcp%22%7D)

1. Click **Install in VS Code** above, or run **MCP: Add Server** from the Command Palette, choose **HTTP** and paste `https://dfy.blaze.ai/mcp`.
2. When VS Code asks, allow it to sign in and approve access in Blaze.
3. Open Copilot Chat in **Agent** mode; Blaze's tools appear in the tools picker.

Or add Blaze to `.vscode/mcp.json` by hand:

```json
{
  "servers": {
    "blaze": { "type": "http", "url": "https://dfy.blaze.ai/mcp" }
  }
}
```

## Try it

Ask VS Code (GitHub Copilot):

> Using Blaze, draft a LinkedIn post about the bug fix in this pull request.

## What VS Code (GitHub Copilot) can do with Blaze

- **Post and schedule**: draft, schedule or publish single posts and threads to Instagram, Facebook, LinkedIn, X, Threads, Bluesky and your Google Business Profile.
- **Stay on brand**: read and update your brand kit (voice, colors, fonts, logos, offers).
- **Make media**: design graphics, clean up your photos, and turn a photo into a short video for Reels, TikTok and Shorts.
- **Plan**: pull post ideas and your best posting times.
- **Learn what works**: followers and views per account, your top posts, and your Google Search results and suggestions.
- **Reply**: draft answers to comments and reviews for you to send.

## FAQ

**Is Blaze free to use with VS Code (GitHub Copilot)?**

Connecting is free. You need a Blaze account; new accounts start with a free trial at https://dfy.blaze.ai/signup.

**Do I need an API key?**

No. Blaze uses OAuth: VS Code (GitHub Copilot) opens a Blaze sign-in window and you approve access. You can disconnect it any time in Blaze under Integrations > AI assistants.

**Will VS Code (GitHub Copilot) post without asking me?**

No. New posts are drafts unless you ask for one to be published or scheduled, and your assistant should show you the post and get your yes before it goes out.

---
New to Blaze? [Start a free trial](https://dfy.blaze.ai/signup). Using another assistant? See [all setup guides](/mcp).
