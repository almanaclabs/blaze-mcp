# MCP registries and agent directories

Last checked: 2026-12-08. Status: `live` (listed, correct endpoint) · `live-legacy` (listed, points at app.blaze.ai) ·
`prepared` (package in approvals.md) · `blocked` · `not-listed` · `auto` (fed by the official registry).
"Unverified" means the site blocked automated checks (Cloudflare/Vercel/429) and a human should confirm.

Current server: `https://dfy.blaze.ai/mcp` (Blaze AI). Legacy: `https://app.blaze.ai/mcp` (Blaze Autopilot).

## Tier 1: highest reach

| Registry | URL | Method | Requirements | Status | Next action (approvals.md #) |
|---|---|---|---|---|---|
| Official MCP Registry | registry.modelcontextprotocol.io | CLI: `mcp-publisher login http --domain dfy.blaze.ai` + `mcp-publisher publish` | Ed25519 key; `/.well-known/mcp-registry-auth` (live, 200); immutable versions | `live`: `ai.blaze.dfy/blaze` 1.0.0, but no icon/repo. Legacy `ai.blaze.app/blaze` 1.0.1 | Publish 1.0.1 with icon (A1) |
| Claude connector directory | claude.ai/directory/manage | Developer portal: Submit new → MCP connector | Paid plan, OAuth, every tool has `title` + read-only/destructive hints, listing fields, test account for Verified | **Apparently live**: "Blaze AI" at claude.ai/directory/6f2a0c2d-0241-46a5-8d35-79370a664535 (linked from Glama; page 403s to bots). Store submission/update blocked on Martin | Confirm endpoint + Verified status after Martin's review (A2) |
| ChatGPT app directory | platform.openai.com (Apps; now submitted as a plugin package) | Portal upload, review | Verified business, domain challenge `/.well-known/openai-apps-challenge`, ≤30-char name/short description, privacy/ToS/support URLs, logo, 5 positive + 3 negative test cases, demo video, test account without MFA | `blocked` (Martin's review); not listed | (A3) |
| Cursor Marketplace | cursor.com/marketplace/publish | Web form, manual review; plugin repo with `.cursor-plugin/plugin.json` | Open-source repo | `not-listed`: /marketplace/blaze = "Plugin Not Found", though this repo's README implies it's there. Existing plugin points at legacy URL | Ask Adam if a submission is pending; resubmit with DFY URL (A4) |
| Gemini CLI extensions | geminicli.com/extensions | Auto-indexed from public repos with topic `gemini-cli-extension` + `gemini-extension.json` | Public repo | `live` (almanaclabs/blaze-gemini-extension; endpoint not checked, repo not attached to this session) | Check it points at DFY (A5) |
| Gemini app / Connected Apps | Google Connected Console (dev preview since 2026-10-28) | Register, test, submit | MCP spec ≤ 2025-11-25; personal Google accounts only for custom connectors | `not-listed`, intake unclear | (A6) |
| Smithery | smithery.ai/new | Web form "URL" option or `smithery mcp publish <url> -n @org/blaze` (unverified) | Public Streamable HTTP; may need `/.well-known/mcp/server-card.json` if scan is blocked by OAuth | `not-listed` | (A7) |
| Glama | glama.ai/mcp/connectors/ai.blaze.dfy/blaze | Auto-imported from official registry; claim via DNS TXT `_glama-claim.dfy.blaze.ai` or `/.well-known/glama.json` | Claim, then add a test profile for health checks | `live` but **Unhealthy, 0% uptime**, unclaimed. Legacy connector also listed | Claim + test profile (A8) |

## Tier 2: directories and lists

| Registry | URL | Method | Requirements | Status | Next action |
|---|---|---|---|---|---|
| punkpeye/awesome-remote-mcp-servers | github.com/punkpeye/awesome-remote-mcp-servers | PR, 3-line entry | Answers `initialize`; Glama connector + badge; 🔐; ≤120-char description; Blaze site links to the Glama page | Open PR **#2960** by Adam (legacy URL). DFY entry prepared on `adamnathan8/awesome-remote-mcp-servers:add-blaze-dfy` | (A9) |
| jaw9c/awesome-remote-mcp-servers (feeds remote-mcp.com) | github.com/jaw9c/awesome-remote-mcp-servers | PR, table row | Official, OAuth | `prepared` on `adamnathan8/awesome-remote-mcp-servers-1:add-blaze` | (A10) |
| mcp.so | mcp.so/submit | Web form (free review, or $39 no-review) | Remote endpoint, name | `live-legacy`: mcp.so/servers/blaze points at app.blaze.ai | Update or add DFY listing (A11) |
| MCP Market | mcpmarket.com/submit | Web form (unverified) | unverified | Probably `live-legacy`: mcpmarket.com/server/blaze-1 (unverified) | Check + update (A12) |
| PulseMCP | pulsemcp.com/submit | Submissions paused; picks up from official registry | — | `auto` / not listed | None; fixed by A1 |
| mcpservers.org (wong2/awesome-mcp-servers) | mcpservers.org/submit | Web form only (no PRs); free (≤2 weeks) or $39 | Name, category, description, link, registry name, "remote" | Unverified | (A13) |
| Cline MCP Marketplace | github.com/cline/mcp-marketplace (issue template) | GitHub issue | Repo URL, 400×400 logo (`assets/logo-400.png`), `llms-install.md` | `not-listed` | Needs DFY `llms-install.md` first (A14) |
| LobeHub | lobehub.com/mcp | "Submit MCP" or agent flow at lobehub.com/publish-mcp/skill.md | unverified | `not-listed` | (A15) |
| Docker MCP Catalog | github.com/docker/mcp-registry | PR via `task remote-wizard` | Public endpoint, OAuth config | `not-listed` | (A16) |
| GitHub MCP Registry / VS Code gallery | github.com/mcp | Curated sub-registry of the official registry | Official registry entry | `auto` (unverified) | Fixed by A1 |
| mcp.directory | mcp.directory/submit | Auto from official registry; claim by email | — | `not-listed` (404) | Fixed by A1, then claim |
| Raycast MCP registry | raycast.com/mcp-registry | PR editing `entries.ts` in raycast/extensions | — | Unverified | Later |
| ToolHive catalog | github.com/stacklok/toolhive-catalog | PR with `remotes` entry | `task catalog:validate` | Unverified | Later |
| Zed | — | Extensions deprecated in favour of official registry | — | `auto` | Fixed by A1 |
| cursor.directory | cursor.directory | Community submission (unverified) | — | Unverified | Later |
| appcypher / punkpeye awesome-mcp-servers (local) | github | PR | Repo-installable servers | Out of scope (remote-only server) | None |
| Microsoft Copilot Studio | Partner Center | Connector certification (OpenAPI) | Heavy, enterprise | `not-listed` | Not now |
| Mistral Le Chat, Grok, Perplexity, Manus, Windsurf, Goose | — | No public submission route found (partner-gated or none) | Users add the URL as a custom connector | n/a | Setup pages instead (Grok, Windsurf, Goose done) |
| Zapier MCP | zapier.com/mcp/blaze-ai | Zapier's own proxy | — | Exists (third-party proxy, not our server) | Note only |

## Live listing count

Correct endpoint (DFY): official registry, Glama, Claude directory (apparent), Gemini CLI gallery (unconfirmed endpoint) = **3 confirmed + 1 unconfirmed**.
Legacy endpoint only: mcp.so, MCP Market (probable), Glama legacy, official registry legacy.
