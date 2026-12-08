---
name: blaze
description: Use Blaze to do a small business's marketing from any AI agent. Write, schedule and publish social posts (Instagram, Facebook, LinkedIn, X, Threads, Bluesky, Google Business Profile), make graphics and short videos from the business's own photos, keep the brand kit up to date, draft replies to comments and reviews, and see what's working on social and in Google Search. Use it when the user asks their agent to "do my marketing", "post this", "schedule next week's posts", "how did last week go?" or anything about their business's social media or search presence.
homepage: https://www.blaze.ai/mcp
mcp_url: https://dfy.blaze.ai/mcp
---

# Blaze

Blaze is an AI marketing product for small businesses. Its MCP server lets you, an agent, act as the
business owner inside their Blaze workspace: read the business and its brand, write and schedule posts,
make images and videos, and read results.

## Connect

| | |
|---|---|
| MCP URL | `https://dfy.blaze.ai/mcp` |
| Transport | Streamable HTTP |
| Auth | OAuth 2.1 with dynamic client registration and PKCE (public client, no secret). No API key. |
| Official registry name | `ai.blaze.dfy/blaze` |
| Sign up | https://dfy.blaze.ai/signup (free trial) |

Add the URL as a remote MCP server in your client. On first use the client opens a browser; the owner signs
in to Blaze and approves access. Do not ask the user for an API key or password. Setup steps per client are
at https://www.blaze.ai/mcp.

If your client can only run local (stdio) servers, bridge it:
`npx -y mcp-remote https://dfy.blaze.ai/mcp`.

## First call

Call `get_workspace` first. It returns the business (name, website, location, type, time zone, the local
date and time there), the accounts it has connected, each with an `account_id`, and the providers it can
still connect. Use the local time when the owner says "tomorrow at 9".

## What to do for common asks

| The owner says | Do this |
|---|---|
| "Post this to Instagram tomorrow at 9" | `get_workspace` for the account and time zone → `add_media` with the image's https URL (or `find_photos` to pick one of theirs) → `create_post` with `platform`, `parts`, `account_id` and `publish` set to the ISO time. |
| "Draft a post about Friday's live music" | `get_brand_kit` for voice → `create_post` with no `publish` (a draft). Show it. Change it with `edit_post` (pass `based_on`, the version you last read). |
| "Make a graphic for the sale" | `get_brand_kit` for colors, fonts and logos → `make_graphic` with an HTML page you write → attach the returned `image_id` to a post. |
| "Turn this photo into a Reel" | `make_video` with the photo's `image_id`. It costs credits: the first call returns the price; ask the owner, then call again with `confirmed_credits`. Poll with `add_media job_id`. |
| "Clean up this photo" | `edit_photo`, then poll with `add_media job_id`. |
| "What should we post this week?" | `list_ideas`, then `get_posting_times` for the next open slots. Add or drop ideas with `update_ideas`. |
| "How did last week go?" | `get_performance`. |
| "Answer Sam's comment" | `list_replies` → `draft_reply`. This only fills the reply box in Blaze; the owner presses Post. |
| "Make our tone warmer and add the holiday offer" | One `update_brand_kit` call with a voice change and `add_offer`. |
| "How are we doing on Google?" | `get_search`; mark a suggestion done, paused or dismissed with `update_search_suggestion`. |
| "Connect our LinkedIn" | `connect_account` returns a link; give it to the owner to approve on LinkedIn's own screen. |
| "Bring over my scheduled posts" | `import_posts` from Typefully (with its API key) or from rows you map out of a spreadsheet. |

## Rules

- **Publishing is for good.** `create_post` or `edit_post` with `now` or a time publishes to a real account. Show the owner the exact text, images, account and time and get a clear yes first, then pass `member_approved`. Drafts are free to make.
- **Never invent an `account_id`.** Take it from `get_workspace`. If the account is missing or needs reconnecting, call `connect_account`.
- **Credits.** `make_video` and `edit_photo` cost credits. Say the price before you spend them.
- **Replies.** `draft_reply` never sends anything. Tell the owner where to find it (Social > Replies).
- **Brand.** Read `get_brand_kit` before you write or design anything, and write in its voice.
- **Refusals teach.** If a tool refuses, its message names what was wrong and which call fixes it. Follow it rather than retrying the same call.
- **One business at a time.** Everything acts on the workspace the owner approved. If they have more than one, ask which.

## Platforms

Instagram (posts and Stories), Facebook Pages, LinkedIn (profile or Company Page), X, Threads, Bluesky and
Google Business Profile. X, Threads and Bluesky take threads (several parts). Instagram needs at least one image.

## Tools

Business: `get_workspace`, `connect_account`.
Brand: `get_brand_kit`, `update_brand_kit`.
Posts: `list_posts`, `get_post`, `create_post`, `edit_post`, `unschedule_post`, `delete_post`, `confirm_post`, `import_posts`, `get_posting_times`, `update_posting_times`.
Media: `add_media`, `find_photos`, `make_graphic`, `edit_photo`, `make_video`.
Ideas and results: `list_ideas`, `update_ideas`, `get_performance`, `list_replies`, `draft_reply`, `get_growth_plan`.
Profiles: `get_profile_setup`, `update_profile_setup`.
Search: `get_search`, `update_search_suggestion`, `get_search_strategy`, `update_search_strategy`.

The server's own tool list is the source of truth; read each tool's description before you call it.
