#!/usr/bin/env python3
"""Generate Blaze's per-agent and agent x platform MCP setup pages from agents.yaml.

Output is Markdown with front matter, under pages/:
  pages/index.md                      /mcp            hub: every agent and platform
  pages/<agent>.md                    /mcp/<agent>    setup for one agent
  pages/<agent>/<platform>.md         /mcp/<agent>/<platform>
The marketing site can render these as-is or read agents.yaml directly with its own templates.

Run: python3 generate.py
"""
from pathlib import Path

import yaml

HERE = Path(__file__).parent
DATA = yaml.safe_load((HERE / "agents.yaml").read_text())
OUT = HERE / "pages"
S = DATA["server"]


def front(**kw):
    lines = ["---"]
    for k, v in kw.items():
        lines.append(f"{k}: {yaml.safe_dump(v, default_flow_style=True, width=1000).strip().removesuffix('...').strip()}")
    lines.append("---\n")
    return "\n".join(lines)


def faq(agent, platform=None):
    a = agent["name"]
    items = [
        (f"Is Blaze free to use with {a}?",
         f"Connecting is free. You need a Blaze account; new accounts start with a free trial at {S['signup']}."),
        ("Do I need an API key?",
         f"No. Blaze uses OAuth: {a} opens a Blaze sign-in window and you approve access. You can disconnect it any time in Blaze under Integrations > AI assistants."),
        (f"Will {a} post without asking me?",
         "No. New posts are drafts unless you ask for one to be published or scheduled, and your assistant should show you the post and get your yes before it goes out."),
    ]
    if platform:
        items.insert(0, (f"Can {a} post to {platform['name']} through Blaze?",
                         f"Yes, once your {platform['name']} account is connected in Blaze. {platform['what']}"))
    return "\n".join(f"**{q}**\n\n{ans}\n" for q, ans in items)


def setup_block(agent):
    out = []
    if agent.get("directory_note"):
        out.append(f"> {agent['directory_note']}\n")
    if agent.get("install_link"):
        label = "Add to Cursor" if agent["slug"] == "cursor" else "Install in VS Code"
        out.append(f"[**{label}**]({agent['install_link']})\n")
    out += [f"{i}. {step}" for i, step in enumerate(agent["steps"], 1)]
    out.append("")
    if agent.get("config"):
        c = agent["config"]
        out.append(f"Or add Blaze to `{c['file']}` by hand:\n")
        out.append(f"```{c['lang']}\n{c['body'].rstrip()}\n```\n")
    for n in agent.get("notes", []):
        out.append(f"- {n}")
    if agent.get("notes"):
        out.append("")
    return "\n".join(out)


def agent_page(agent):
    a = agent["name"]
    plats = ", ".join(f"[{p['name']}](/mcp/{agent['slug']}/{p['slug']})" for p in DATA["platforms"])
    body = f"""# Connect Blaze to {a}

Do your business's marketing from {a}. Connect Blaze once and ask {a} to write, schedule and publish posts in
your brand voice, make graphics and short videos from your own photos, draft replies to comments, and tell you
what's working on social and in Google Search.

| | |
|---|---|
| MCP server URL | `{S['url']}` |
| Sign-in | OAuth (no API key) |
| Works with | {plats} |

## Set up Blaze in {a}

{setup_block(agent)}
## Try it

Ask {a}:

> {agent['try_prompt']}

## What {a} can do with Blaze

- **Post and schedule**: draft, schedule or publish single posts and threads to Instagram, Facebook, LinkedIn, X, Threads, Bluesky and your Google Business Profile.
- **Stay on brand**: read and update your brand kit (voice, colors, fonts, logos, offers).
- **Make media**: design graphics, clean up your photos, and turn a photo into a short video for Reels, TikTok and Shorts.
- **Plan**: pull post ideas and your best posting times.
- **Learn what works**: followers and views per account, your top posts, and your Google Search results and suggestions.
- **Reply**: draft answers to comments and reviews for you to send.

## FAQ

{faq(agent)}
---
New to Blaze? [Start a free trial]({S['signup']}). Using another assistant? See [all setup guides](/mcp).
"""
    fm = front(title=f"Connect Blaze to {a}: AI social media and marketing from {a}",
               description=f"Add Blaze's MCP server to {a} in under a minute and let {a} write, schedule and publish your social posts.",
               slug=f"/mcp/{agent['slug']}", agent=agent["slug"], verified=agent["verified"], draft=True)
    return fm + body


def pair_page(agent, p):
    a, n = agent["name"], p["name"]
    body = f"""# Post to {n} from {a} with Blaze

Connect Blaze to {a} and your assistant can write, schedule and publish {n} posts for your business, in your
brand voice. {p['what']}

## 1. Connect your {n} account in Blaze

Sign in at [dfy.blaze.ai]({S['signup']}) and connect {n} under Integrations, or ask {a} to "connect my {n}
account with Blaze": it will give you a link to approve on {n}'s own screen.

## 2. Add Blaze to {a}

{setup_block(agent)}
## 3. Ask {a}

> {p['example']}

{a} drafts the post with Blaze, shows it to you, and schedules or publishes it to {n} once you say yes. You
can also see and edit it on Blaze's calendar.

## FAQ

{faq(agent, p)}
---
[Set up Blaze in {a}](/mcp/{agent['slug']}) · [All setup guides](/mcp)
"""
    fm = front(title=f"Post to {n} from {a} with Blaze",
               description=f"Schedule and publish {n} posts from {a} using Blaze's MCP server. Setup takes a minute, no API key.",
               slug=f"/mcp/{agent['slug']}/{p['slug']}", agent=agent["slug"], platform=p["slug"],
               verified=agent["verified"], draft=True)
    return fm + body


def index_page():
    rows = "\n".join(
        f"| [{a['name']}](/mcp/{a['slug']}) | {a['vendor']} | {a['kind']} |" for a in DATA["agents"])
    body = f"""# Use Blaze from your AI assistant

Blaze's MCP server lets Claude, ChatGPT, Cursor, Codex, Gemini and other agents do your marketing: write,
schedule and publish posts, make graphics and videos, and report what's working.

**Server URL:** `{S['url']}` · **Sign-in:** OAuth, no API key · **Official MCP registry:** `{S['registry_name']}`

| Assistant | From | Kind |
|---|---|---|
{rows}

Using an agent that isn't listed? Add `{S['url']}` as a remote (Streamable HTTP) MCP server. If it only runs
local servers, use `npx -y mcp-remote {S['url']}`. Agents can read [blaze.ai/skill.md](/skill.md) to learn how
to use Blaze.
"""
    return front(title="Blaze MCP: connect your AI assistant to Blaze",
                 description="Setup guides for using Blaze from Claude, ChatGPT, Cursor, Codex, Gemini and more.",
                 slug="/mcp", draft=True) + body


def main():
    OUT.mkdir(exist_ok=True)
    (OUT / "index.md").write_text(index_page())
    n = 1
    for a in DATA["agents"]:
        (OUT / f"{a['slug']}.md").write_text(agent_page(a))
        (OUT / a["slug"]).mkdir(exist_ok=True)
        n += 1
        for p in DATA["platforms"]:
            (OUT / a["slug"] / f"{p['slug']}.md").write_text(pair_page(a, p))
            n += 1
    print(f"wrote {n} pages to {OUT}")


if __name__ == "__main__":
    main()
