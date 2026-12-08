# Approvals queue: registration lane

Outward-facing actions waiting for a human. Nothing below has been done. Tick the box and add your initials and
the date when done, or write "no" with a reason. Newest items go at the bottom of their section.

Shared copy for every listing:
- **Name:** Blaze AI
- **URL:** `https://dfy.blaze.ai/mcp` (Streamable HTTP, OAuth 2.1 + DCR, no API key)
- **One-liner (≤80):** Do your small business's marketing: write, schedule and post, and see what works.
- **≤120 chars:** Small-business marketing: write, schedule and publish posts to 7 networks, make graphics and videos, see results.
- **Long description, example prompts, privacy/terms/support:** `packages/claude-and-chatgpt.md`
- **Icon:** `assets/logo.png` (256×256), `assets/logo-400.png` (400×400)
- **Website:** https://www.blaze.ai/mcp · **Support:** support@blaze.ai

## Decisions needed from Adam

- [ ] **D1. Confirm DFY is the listing everywhere.** I'm pointing every new listing at `dfy.blaze.ai/mcp` (Blaze AI), because blaze.ai/mcp now documents it and the legacy page moved to /mcp-autopilot. Legacy listings stay up and get renamed "Blaze Autopilot". Say no if any directory should keep the legacy server as the main listing.
- [ ] **D2. Attach `almanaclabs/blaze-marketing` to the lane.** Adding it to this session was refused, so the lane folder lives in `almanaclabs/blaze-mcp` for now and the setup pages are drafts in `site-drafts/`. Once it's attached, I'll move them into the site as a draft PR.
- [ ] **D3. Is a Cursor Marketplace submission pending?** This repo's README implies Blaze is listed, but cursor.com/marketplace/blaze says "Plugin Not Found".

## Blocked on Martin's review

- [ ] **A2. Claude connector directory.** Glama links a live "Blaze AI" listing (claude.ai/directory/6f2a0c2d-0241-46a5-8d35-79370a664535). After Martin's review: confirm in claude.ai/directory/manage that it uses `dfy.blaze.ai/mcp`, then apply for Verified with a test account. If there's no listing, submit with the fields in `packages/claude-and-chatgpt.md`.
- [ ] **A3. ChatGPT app directory.** After Martin's review: an org owner submits in the OpenAI platform dashboard (Apps are now submitted as a plugin package). Before that: set `MCP_SERVER_OPENAI_APPS_CHALLENGE`; host the icon; set up a test workspace with a fake connected account and no MFA; write 5 positive and 3 negative test cases; record a demo video. The display name and short description must each be 30 characters or fewer: "Blaze AI" / "Small business marketing".

## Ready to submit (no blockers)

- [ ] **A1. Official MCP registry: publish `ai.blaze.dfy/blaze` 1.0.1 with an icon.** Glama, PulseMCP, GitHub/VS Code, mcp.directory and Zed copy this entry, and it has no icon today. Steps:
  1. Host the icon at `https://dfy.blaze.ai/mcp-icon.png`, which returns 404 today. That's a change to the `blaze` repo: copy `assets/logo.png` to `public/mcp-icon.png`. As a fallback, point `src` at `https://app.blaze.ai/mcp-icon.png`, which is live.
  2. From a machine that has the registry signing key: `mcp-publisher login http --domain dfy.blaze.ai --private-key <key>`, then `mcp-publisher publish packages/server.json`.
- [ ] **A8. Glama: claim `ai.blaze.dfy/blaze` and add a test profile.** It shows **Unhealthy, 0% uptime**, so its badge looks bad on the awesome lists. Claim it with DNS TXT `_glama-claim.dfy.blaze.ai` or by serving `/.well-known/glama.json` on dfy.blaze.ai, the value Glama gives you. Then add a test account under Admin → Test Profile.
- [ ] **A9. punkpeye/awesome-remote-mcp-servers: update open PR #2960.** That PR, from `adamnathan8:add-blaze`, lists the legacy URL. Option A (recommended): reset `add-blaze` to branch `add-blaze-dfy` (commit `0084b19`) so #2960 updates in place. Option B: close #2960 and open a new PR from `adamnathan8/awesome-remote-mcp-servers:add-blaze-dfy` into `punkpeye/awesome-remote-mcp-servers:main`. Two requirements: blaze.ai/mcp must link to `https://glama.ai/mcp/connectors/ai.blaze.dfy/blaze`, with that link quoted in the PR body, and A8 should be done first. Entry:
  ```markdown
  - [Blaze AI](https://www.blaze.ai/mcp) `https://dfy.blaze.ai/mcp`
    [![Blaze AI MCP connector](https://glama.ai/mcp/connectors/ai.blaze.dfy/blaze/badges/score.svg)](https://glama.ai/mcp/connectors/ai.blaze.dfy/blaze)
    🔐 - Small-business marketing: write, schedule and publish posts to 7 networks, make graphics and videos, see results.
  ```
  Their CONTRIBUTING.md asks automated agents to add an emoji marker to PR titles to get fast-tracked. Don't add it: this PR comes from a person.
- [ ] **A10. jaw9c/awesome-remote-mcp-servers, which feeds remote-mcp.com: open the PR.** From `adamnathan8/awesome-remote-mcp-servers-1:add-blaze` into `jaw9c/awesome-remote-mcp-servers:main`. Title: "Add Blaze AI". Diff (one row, in alphabetical order after BGPT):
  ```
  | Blaze AI | Social Media | `https://dfy.blaze.ai/mcp` | OAuth2.1 | [Blaze](https://www.blaze.ai/mcp) |
  ```
  PR body: Blaze AI is the official remote MCP server for Blaze (blaze.ai), an AI marketing product for small businesses. OAuth 2.1 with dynamic client registration. Production since Dec 2026, listed in the official MCP registry as `ai.blaze.dfy/blaze`. Support: support@blaze.ai.
- [ ] **A7. Smithery.** Go to smithery.ai/new, choose URL, use namespace `blaze` and server ID `blaze`, and enter endpoint `https://dfy.blaze.ai/mcp`, with the description and icon above. If the scan fails on OAuth, serving a static `/.well-known/mcp/server-card.json` fixes it (a `blaze` repo change).
- [ ] **A11. mcp.so.** mcp.so/servers/blaze lists `app.blaze.ai/mcp`. Edit it to say Blaze Autopilot, then submit a new Remote Server at mcp.so/submit with name "Blaze AI", the DFY URL and the shared copy (the free tier is fine).
- [ ] **A12. MCP Market.** Check mcpmarket.com/server/blaze-1, which my checks couldn't load. If it shows the legacy URL, submit DFY at mcpmarket.com/submit.
- [ ] **A13. mcpservers.org.** At mcpservers.org/submit, enter name Blaze AI, category Marketing (or Social Media), the ≤120-char description, link https://www.blaze.ai/mcp, registry name `ai.blaze.dfy/blaze`, tick "remote", and use support@blaze.ai.
- [ ] **A15. LobeHub.** Use "Submit MCP" at lobehub.com/mcp with the shared copy and the DFY URL.
- [ ] **A16. Docker MCP Catalog.** Open a PR to docker/mcp-registry made with `task remote-wizard`: remote streamable-http, `https://dfy.blaze.ai/mcp`, OAuth (DCR). I'll prepare the generated files if a fork is made available.
- [ ] **A6. Gemini Connected Apps (developer preview).** Register Blaze AI in the Google Connected Console. Note that MCP support stops at spec 2025-11-25.

## Needs a code or content change outside this lane first

- [ ] **A4. Cursor Marketplace.** The plugin in this repo (`.cursor-plugin/plugin.json`, `mcp.json`) points at `app.blaze.ai/mcp`. Once D1 and D3 are settled, the `blaze-mcp` repo owner should switch it to DFY or ship a DFY plugin, then submit at cursor.com/marketplace/publish.
- [ ] **A5. Gemini CLI extension.** Check that `almanaclabs/blaze-gemini-extension`'s `gemini-extension.json` uses `"httpUrl": "https://dfy.blaze.ai/mcp"`; it isn't attached to this session. It's already in the geminicli.com gallery.
- [ ] **A14. Cline marketplace.** Needs a DFY `llms-install.md`; the current one is legacy and uses `list_workspaces`. Then open an issue at github.com/cline/mcp-marketplace with the repo URL, `assets/logo-400.png` and the reason "official Blaze server; lets Cline draft and schedule launch posts from a repo".
- [ ] **A17. blaze-mcp README.** It documents the legacy 39-tool server under the name "Blaze". Add a top note that the current server is Blaze AI at dfy.blaze.ai/mcp, with a link to blaze.ai/mcp. This is outside the lane's paths, so a repo owner needs to make the change.
- [ ] **A18. Publish `skill.md`.** Serve `lanes/registration/skill.md` at https://www.blaze.ai/skill.md (404 today), and link it from /mcp and llms.txt. This is a marketing-site change and depends on D2.
- [ ] **A19. Publish the setup pages.** There are 89 drafts in `site-drafts/pages/` (/mcp/<agent> and /mcp/<agent>/<platform>), all marked `verified: false`. Someone should run through each agent's steps once, set `verified: true`, and then publish (depends on D2).
