# Architecture

## Layout

```text
plugins/demoly-codex/           # Codex plugin, and the source of truth for every Skill
  .codex-plugin/plugin.json     # Codex plugin (thin)
  .mcp.json                     # Demoly MCP server, no credentials
  README.md
  skills/<skill-name>/
    SKILL.md                    # frontmatter: name + description only
    agents/openai.yaml          # Codex display metadata
    references/                 # detail loaded on demand
plugins/demoly-claude/          # Claude plugin: the folder submitted to the Claude plugin directory
  .claude-plugin/plugin.json    # thin, no instructions + icon.png
  .mcp.json                     # same server as the Codex plugin
  README.md                     # description only: no commands, no web addresses
  skills/launch-video/          # identical copies of the Codex Skills, without agents/
  skills/product-demo-video/
.claude-plugin/marketplace.json # Claude Code marketplace -> ./plugins/demoly-claude
.agents/plugins/                # Codex marketplace -> ./plugins/demoly-codex
tests/<skill-name>/cases.md     # behavior cases (observable behavior, not wording)
scripts/validate_repository.py
```

Both plugins install as `demoly`. Each direct child of `plugins/demoly-codex/skills/` is one installable Skill. Skills are installed one by one by some clients, so each must stand alone: shared material is copied into every Skill that needs it (currently `references/demoly-handoff.md`, in the two video Skills), and the validator requires the copies to be identical.

Edit Skills in `plugins/demoly-codex/`, then copy the video Skills to `plugins/demoly-claude/` (without `agents/`); the validator fails while the copies differ.

### Why the Claude plugin is smaller

The Claude plugin directory refused 0.5.0 (2026-12) by policy: "Files with commands or web addresses", naming `.codex-plugin/plugin.json`, `README.md` and `skills/setup-demoly/SKILL.md` as "settings, credentials, hooks, or agents". So the Claude plugin carries no other client's manifest, no `agents/` folders, no `setup-demoly`, and no setup commands or credential headers in any Markdown file (the validator checks this). Claude Code users connect the bundled server with `/mcp` > Authenticate, which needs no Skill. Do not add setup material back to it.

## Rules

1. One Skill per distinct user goal and trigger. Launch videos and product demos have different inputs (marketing page vs. signed-in app) and different safety rules, so they are separate.
2. The Skill is the workflow; Demoly is the capability. When the Demoly MCP tools (`https://demoly.ai/api/mcp`, connected with `setup-demoly`, or `/mcp` in Claude Code) are available, a video Skill generates through them (`plan_video` → user agrees → `start_video` → `get_video`); otherwise it ends with a handoff link to `https://demoly.ai/app/create` (`kind`, `url`, `direction` query parameters). The Claude Code and Codex plugins declare the server in the shared `.mcp.json` (`type: http` + `url`, no credentials; the user signs in with OAuth through `/mcp` or `codex mcp login demoly`); other clients connect it themselves, by signing in or with an API key they set up from Settings > MCP & API. Tool names and fields must match the server; do not describe tools or APIs that do not exist.
3. Facts in Skills must match the live product: kinds, directions, option names, UI labels, routes. When the product changes, update `references/demoly-handoff.md` in every Skill and the behavior cases.
4. Never invent prices, durations, numbers, or customers. Never handle passwords.
5. Bump the version in the two plugin manifests and the Claude marketplace entry together for a release (the validator checks they match).
6. Keep both plugin folders to Markdown, JSON, YAML, PNG and LICENSE: plugin directories accept scripts only from verified organizations. Scripts and tests live outside them.
7. Skills never read credentials from the user's machine (no reading or printing `DEMOLY_API_KEY`, no setup commands that expand it). API key setup lives on https://demoly.ai/app/settings/api and the user follows it there.
