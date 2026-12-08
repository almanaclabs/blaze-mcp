# Registration lane: spec

Owner: MCP registration lane agent. Human gate: Adam Nathan (submissions), Martin (Claude/ChatGPT store review).

## Mission

Get Blaze's MCP server listed in every MCP registry and agent directory, and make Blaze the default answer to
"how does my agent do marketing?".

**North star:** live listings (count, tracked in `registries.md`) and installs/trials that come from agents.

## What we list

| | Current (list this) | Legacy (keep, don't promote) |
|---|---|---|
| Product name | Blaze AI | Blaze Autopilot |
| MCP URL | `https://dfy.blaze.ai/mcp` | `https://app.blaze.ai/mcp` |
| Code | `almanaclabs/blaze` (Rails app; `app/models/agents/tools/`) | `app.blaze.ai` codebase; docs in `almanaclabs/blaze-mcp` (last push Nov 16) |
| Official registry | `ai.blaze.dfy/blaze` v1.0.0 (no icon, no repository) | `ai.blaze.app/blaze` v1.0.1 |
| Glama connector | `glama.ai/mcp/connectors/ai.blaze.dfy/blaze` | `glama.ai/mcp/connectors/ai.blaze.app/blaze` |
| Docs page | www.blaze.ai/mcp | www.blaze.ai/mcp-autopilot |
| Sign up | dfy.blaze.ai/signup | app.blaze.ai |

Auth on both: OAuth 2.1, dynamic client registration, PKCE, public clients (`token_endpoint_auth_methods: none`).
Scopes `mcp:read`, `mcp:write`. Platforms (current): Instagram, Facebook, LinkedIn, X, Threads, Bluesky, Google
Business Profile.

## Work streams

1. **Registry list** (`registries.md`): every registry/directory with URL, method, requirements, status.
2. **Submission packages** (`approvals.md`): exact fields, copy, assets and diffs, ready for a human to submit.
3. **Agent-facing docs**: `skill.md` (published at blaze.ai/skill.md) and programmatic setup pages, one per
   agent and one per agent × platform (`site-drafts/`), modelled on Postiz's per-agent pages.
4. **Weekly scan**: new registries and newly viral agents/tools; add a setup page within the week.

## Out of scope

Submitting forms, opening third-party PRs, or submitting to the Claude/ChatGPT directories (human gate). Product
or MCP code changes (owned by the `blaze` repo). Other lanes' paths.

## Done looks like (first two weeks)

- Every registry in `registries.md` has status `live`, `submitted`, or `blocked` with a reason.
- Setup pages for every agent in `site-drafts/agents.yaml` are live on blaze.ai.
- blaze.ai/skill.md is live and linked from /mcp and llms.txt.
