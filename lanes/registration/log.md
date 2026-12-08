# Registration lane log

## 2026-12-08 (run 1)

- Found the current MCP: **Blaze AI at `dfy.blaze.ai/mcp`, code in `almanaclabs/blaze`**. It's live (401 with OAuth metadata), with public signup at dfy.blaze.ai/signup and 31 member tools. `almanaclabs/blaze-mcp` (this repo) documents the legacy app.blaze.ai server ("Blaze Autopilot", 39 tools).
- The official registry already has `ai.blaze.dfy/blaze` 1.0.0, without an icon. Glama has both servers, but marks DFY "Unhealthy". Claude's directory apparently lists "Blaze AI". mcp.so has only the legacy server.
- Adding `blaze-marketing` was refused, so the lane folder is in this repo. Wrote spec, rules, state, approvals (19 items plus 3 decisions), `registries.md` (30 registries), `skill.md`, the Claude/ChatGPT package (blocked on Martin) and `server.json` 1.0.1.
- Setup pages: `agents.yaml` plus `generate.py` produce 89 drafts (11 agents and 77 agent × platform pages, plus the index).
- Fork branches: `awesome-remote-mcp-servers:add-blaze-dfy` (punkpeye; Adam's PR #2960 lists the legacy URL) and `awesome-remote-mcp-servers-1:add-blaze` (jaw9c). No upstream PRs opened.
