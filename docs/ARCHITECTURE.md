# Architecture

## Layout

```text
plugins/demoly/                 # the plugin: the only folder submitted to plugin directories
  .claude-plugin/plugin.json    # Claude Code plugin (thin, no instructions) + icon.png
  .codex-plugin/plugin.json     # Codex plugin (thin)
  .mcp.json                     # Demoly MCP server, no credentials
  skills/<skill-name>/
    SKILL.md                    # frontmatter: name + description only
    agents/openai.yaml          # Codex display metadata
    references/                 # detail loaded on demand
.claude-plugin/marketplace.json # Claude Code marketplace -> ./plugins/demoly
.agents/plugins/                # Codex marketplace -> ./plugins/demoly
tests/<skill-name>/cases.md     # behavior cases (observable behavior, not wording)
scripts/validate_repository.py
```

Each direct child of `plugins/demoly/skills/` is one installable Skill. Skills are installed one by one by some clients, so each must stand alone: shared material is copied into every Skill that needs it (currently `references/demoly-handoff.md`, in the two video Skills), and the validator requires the copies to be identical.

## Rules

1. One Skill per distinct user goal and trigger. Launch videos and product demos have different inputs (marketing page vs. signed-in app) and different safety rules, so they are separate.
2. The Skill is the workflow; Demoly is the capability. When the Demoly MCP tools (`https://demoly.ai/api/mcp`, connected with `setup-demoly`) are available, a video Skill generates through them (`plan_video` → user agrees → `start_video` → `get_video`); otherwise it ends with a handoff link to `https://demoly.ai/app/create` (`kind`, `url`, `direction` query parameters). The Claude Code and Codex plugins declare the server in the shared `.mcp.json` (`type: http` + `url`, no credentials; the user signs in with OAuth through `/mcp` or `codex mcp login demoly`); other clients connect it themselves, by signing in or with an API key they set up from Settings > MCP & API. Tool names and fields must match the server; do not describe tools or APIs that do not exist.
3. Facts in Skills must match the live product: kinds, directions, option names, UI labels, routes. When the product changes, update `references/demoly-handoff.md` in every Skill and the behavior cases.
4. Never invent prices, durations, numbers, or customers. Never handle passwords.
5. Bump the version in all three manifests together for a release (the validator checks they match).
6. Keep `plugins/demoly/` to Markdown, JSON, YAML, PNG and LICENSE: plugin directories accept scripts only from verified organizations. Scripts and tests live outside it.
7. Skills never read credentials from the user's machine (no reading or printing `DEMOLY_API_KEY`, no setup commands that expand it). API key setup lives on https://demoly.ai/app/settings/api and the user follows it there.
