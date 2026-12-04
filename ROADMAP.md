# Roadmap

## Available (0.3.0)

- `launch-video`, `product-demo-video`: plan the brief in the agent, then generate with the Demoly MCP tools when they are connected, or hand off to demoly.ai with a prefilled link.
- `setup-demoly`: connect Claude Code or Codex to the Demoly MCP server (`https://demoly.ai/api/mcp`) with a per-user API key.

## Next

- Prefill the brief through the link (needs a `prompt` query parameter on `/app/create`), so the user no longer pastes it.
- Sign in to the MCP server with OAuth instead of an API key, for clients that support it.

## Candidates

- `product-video-script`: write a scene-by-scene script for a product video without generating it.
- Video variants from a finished Demoly video: social cut-downs, captions in other languages.
