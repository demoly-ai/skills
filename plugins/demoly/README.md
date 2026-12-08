# Demoly plugin

Plan launch videos and product demo videos with [Demoly](https://demoly.ai/), then generate them through the Demoly MCP server or hand them off to demoly.ai.

Install in Claude Code:

```text
/plugin install demoly --marketplace demoly-ai/skills
```

- Skills: `launch-video`, `product-demo-video`, `setup-demoly` (under `skills/`).
- MCP server: `https://demoly.ai/api/mcp` (`.mcp.json`), with no credentials in the plugin. You connect it by signing in with your Demoly account: `/mcp` > Authenticate in Claude Code, `codex mcp login demoly` in Codex.
- No hooks or scripts. Your agent asks before starting a video, because a video spends credits.

Privacy policy: https://demoly.ai/privacy. Terms: https://demoly.ai/terms. Source, install steps and behavior cases: https://github.com/demoly-ai/skills.
