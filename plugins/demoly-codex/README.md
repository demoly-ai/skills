# Demoly plugin for Codex

Plan launch videos and product demo videos with [Demoly](https://demoly.ai/), then generate them through the Demoly MCP server or hand them off to demoly.ai.

```bash
codex plugin marketplace add demoly-ai/skills
codex plugin add demoly@demoly-ai
```

- Skills: `launch-video`, `product-demo-video`, `setup-demoly` (under `skills/`).
- MCP server: `https://demoly.ai/api/mcp` (`.mcp.json`), with no credentials in the plugin. You connect it by signing in with your Demoly account: `codex mcp login demoly`.
- No hooks or scripts. Your agent asks before starting a video, because a video spends credits.

Privacy policy: https://demoly.ai/privacy. Terms: https://demoly.ai/terms. Source, install steps and behavior cases: https://github.com/demoly-ai/skills.
