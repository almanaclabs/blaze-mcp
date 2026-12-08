---
title: Post to LinkedIn from VS Code (GitHub Copilot) with Blaze
description: Schedule and publish LinkedIn posts from VS Code (GitHub Copilot) using Blaze's MCP server. Setup takes a minute, no API key.
slug: /mcp/vscode/linkedin
agent: vscode
platform: linkedin
verified: false
draft: true
---
# Post to LinkedIn from VS Code (GitHub Copilot) with Blaze

Connect Blaze to VS Code (GitHub Copilot) and your assistant can write, schedule and publish LinkedIn posts for your business, in your
brand voice. Posts from a personal profile or a Company Page, with images.

## 1. Connect your LinkedIn account in Blaze

Sign in at [dfy.blaze.ai](https://dfy.blaze.ai/signup) and connect LinkedIn under Integrations, or ask VS Code (GitHub Copilot) to "connect my LinkedIn
account with Blaze": it will give you a link to approve on LinkedIn's own screen.

## 2. Add Blaze to VS Code (GitHub Copilot)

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

## 3. Ask VS Code (GitHub Copilot)

> Draft a LinkedIn post from our Company Page about the new hire, and show it to me before it goes out.

VS Code (GitHub Copilot) drafts the post with Blaze, shows it to you, and schedules or publishes it to LinkedIn once you say yes. You
can also see and edit it on Blaze's calendar.

## FAQ

**Can VS Code (GitHub Copilot) post to LinkedIn through Blaze?**

Yes, once your LinkedIn account is connected in Blaze. Posts from a personal profile or a Company Page, with images.

**Is Blaze free to use with VS Code (GitHub Copilot)?**

Connecting is free. You need a Blaze account; new accounts start with a free trial at https://dfy.blaze.ai/signup.

**Do I need an API key?**

No. Blaze uses OAuth: VS Code (GitHub Copilot) opens a Blaze sign-in window and you approve access. You can disconnect it any time in Blaze under Integrations > AI assistants.

**Will VS Code (GitHub Copilot) post without asking me?**

No. New posts are drafts unless you ask for one to be published or scheduled, and your assistant should show you the post and get your yes before it goes out.

---
[Set up Blaze in VS Code (GitHub Copilot)](/mcp/vscode) · [All setup guides](/mcp)
