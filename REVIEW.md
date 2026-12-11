# Review instructions

This repository is the public listing for the hosted Blaze MCP server: the README, install notes, Claude and Cursor plugin manifests, one command and the skills. Readers are customers and MCP directory reviewers.

## Severity

- Important: a tool name, tool count, URL, transport or auth detail that does not match the server at `https://app.blaze.ai/mcp`; invalid JSON in `mcp.json` or a plugin manifest; plugin versions or names that disagree between `.claude-plugin/` and `.cursor-plugin/`; a skill or command that publishes, deletes or sends a public reply without asking the person first; a claim about a platform or feature Blaze does not offer.
- Nit: wording and small cleanups. Report at most three Nits per review.

## Always check

- Every skill named in the README exists under `skills/`, and every skill under `skills/` is listed.
- Text that customers read stays plain and specific, without filler or sales language.

## Do not report

- Images under `assets/`.
