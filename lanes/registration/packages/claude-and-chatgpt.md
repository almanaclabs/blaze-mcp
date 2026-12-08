# Claude connector directory and ChatGPT app directory: submission package

**Status: BLOCKED on Martin's review.** Nothing here is submitted. An org owner submits once Martin signs off.
Sources: `almanaclabs/blaze` docs/specs/chatgpt-app-listing.md and task-shaped-mcp-catalog.md ("Open before submission").

## Shared fields

| Field | Value |
|---|---|
| Name | Blaze AI |
| Server URL | `https://dfy.blaze.ai/mcp` |
| Transport | Streamable HTTP |
| Auth | OAuth 2.1, dynamic client registration, PKCE; public client (no secret) |
| Short description (≤80) | Do your small business's marketing: write, schedule and post, and see what works. |
| Category | Marketing / Productivity |
| Website | https://www.blaze.ai/mcp |
| Privacy policy | https://www.blaze.ai/privacy-policy |
| Terms | https://www.blaze.ai/terms |
| Support | support@blaze.ai |
| Icon | 256×256 PNG: `assets/logo.png` in this repo (also needs hosting at `https://dfy.blaze.ai/mcp-icon.png`, see approvals) |
| Developer | Almanac Labs, Inc. (verify legal entity name with Adam) |

### Long description

Blaze AI does a small business's marketing from your chat. Ask it to write a post in your brand voice and
schedule it to Instagram, Facebook, LinkedIn, X, Threads, Bluesky or your Google Business Profile; to design a
graphic or turn one of your photos into a short video; to pull this week's post ideas and best posting times; to
draft answers to comments and reviews; or to tell you how last week went on social and in Google Search.

New posts are drafts until you say otherwise. Blaze shows you the post and asks before anything is published,
and replies to comments are only drafted for you to send. You sign in with your Blaze account; there's no API
key, and you can disconnect at any time from Blaze's Integrations page.

### Example prompts (use the validated flows)

1. "Write a post about Friday's live music and schedule it to Instagram tomorrow at 9am." (get_workspace, add_media, create_post)
2. "Draft a LinkedIn post about our new hire. Make it warmer, then post it." (create_post draft, edit_post, edit_post publish)
3. "Make our tone warmer and add the holiday offer to our brand kit." (update_brand_kit)
4. "How did last week go?" (get_performance)
5. "What should we post this week, and when?" (list_ideas, get_posting_times)
6. "Write something back to Sam about Friday's hours." (list_replies, draft_reply)

### Tool annotations

Every customer tool states `readOnlyHint`, `destructiveHint` and `openWorldHint` (chatgpt-app-listing spec).
`create_post`, `edit_post`, `confirm_post` are destructive + open-world (they can publish); `add_media` is
open-world (fetches a URL); `update_brand_kit`, `unschedule_post`, `delete_post` are destructive; reads are
read-only.

## Claude directory only

- Submission: Anthropic's connector directory submission form (org owner, from Anthropic's Connectors docs).
- Needs: the fields above, example prompts, a test account for review, confirmation that the server works in
  Claude.ai web, desktop and mobile, and that OAuth callback `https://claude.ai/api/mcp/auth_callback` is accepted
  by dynamic registration.

## ChatGPT directory only

- Submission: OpenAI platform dashboard > Apps (org owner).
- Domain verification: set `MCP_SERVER_OPENAI_APPS_CHALLENGE` in production to the token the dashboard issues;
  Blaze serves it at `https://dfy.blaze.ai/.well-known/openai-apps-challenge`.
- Reviewer access: a test workspace with a fake connected account so a reviewer can publish and schedule
  without reaching a real social account. Credentials go in the dashboard, never in a repo.
- Screenshots: 3 to 5, of a ChatGPT conversation drafting, scheduling, and showing performance.

## Open items before submission (from the blaze repo specs)

- [ ] Martin's review.
- [ ] Icon hosted at a dfy.blaze.ai URL (currently 404 at /mcp-icon.png).
- [ ] Reviewer test workspace with a fake connected account.
- [ ] OpenAI domain challenge token configured.
- [ ] Legacy listings renamed **Blaze Autopilot** with a first line "For app.blaze.ai accounts", so members can
      tell the two apart (directory dashboard edit by an org owner).
