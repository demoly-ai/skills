# Demoly Skills

Official Agent Skills from [Demoly](https://demoly.ai/). Give your AI agent a product URL and get a launch video or a product demo video planned with you, then generated on demoly.ai.

## What the Skills do

| Skill | Use it for |
| --- | --- |
| [`launch-video`](plugins/demoly-codex/skills/launch-video/SKILL.md) | A narrated launch or promo video built from your product's website: launches, landing pages, social posts. |
| [`product-demo-video`](plugins/demoly-codex/skills/product-demo-video/SKILL.md) | A narrated walkthrough recorded in your real web app, optionally signed in: feature tours, onboarding, sales demos. |
| [`setup-demoly`](plugins/demoly-codex/skills/setup-demoly/SKILL.md) | Connect your agent to Demoly by signing in with your Demoly account (or with an API key), so it can generate videos and check their progress from the chat. |

Your agent reads your product page and drafts the brief with you (audience, what to lead with, which flow to show). Then:

- If your agent is connected to Demoly (run `setup-demoly` once), it shows you the plan and the credit estimate, starts the video when you agree, and gives you the download link when it is ready.
- If not, it gives you a Demoly link with the product URL and video type already filled in. You paste the brief, pick options, and Demoly makes the video.

Either way the video is made under your own Demoly account and appears in your Library.

## Install

### Claude Code

```text
/plugin marketplace add demoly-ai/skills
/plugin install demoly@demoly-ai
```

### Codex

```bash
codex plugin marketplace add demoly-ai/skills
codex plugin add demoly@demoly-ai
```

If you installed an earlier version as `demoly-skills`, remove it and install `demoly` instead.

### DeepSeek Harness

DeepSeek Harness loads Skills from `~/.agents/skills` (all your projects) or `.agents/skills` in a project, so no plugin is needed. Copy the folders under `plugins/demoly-codex/skills/` into one of them:

```bash
git clone https://github.com/demoly-ai/skills.git demoly-skills
mkdir -p ~/.agents/skills && cp -R demoly-skills/plugins/demoly-codex/skills/* ~/.agents/skills/
```

### Other agents (Cursor, Gemini CLI, Copilot, Windsurf and more)

With the [Skills CLI](https://github.com/vercel-labs/skills):

```bash
npx skills add demoly-ai/skills
```

Or copy the folders under `plugins/demoly-codex/skills/` into your agent's Skills directory, for example `~/.claude/skills/` or `~/.agents/skills/`.

## Just ask

```text
Make a launch video for https://example.com
```

```text
Plan a demo video that shows how a new user sets up their first project in our app.
```

```text
Write the brief for a feature walkthrough of our reporting page.
```

```text
Set up Demoly so you can make the video for me.
```

## Privacy and safety

- The plugin contains Skills (instructions for your agent) and the address of the Demoly MCP server (`https://demoly.ai/api/mcp`), for Claude Code and Codex. It has no hooks or scripts. The server does nothing until you sign in to it with your Demoly account (`/mcp` > Authenticate in Claude Code, `codex mcp login demoly` in Codex, or `setup-demoly`), so your agent calls Demoly only after you connect it.
- To draft the brief, your agent may open the product URL you give it with its own web tools.
- With the Demoly tools connected, your agent asks before starting a video, because a video spends credits. Connecting by sign-in shows you on demoly.ai what the app may do, and you can disconnect it any time in Settings > MCP & API. If you use an API key instead (set up on Settings > MCP & API), it stays in an environment variable on your machine and your agent does not read it; never paste it into the chat. Create a read-only key if you only want your agent to list videos.
- The Skills never ask for passwords, and the Demoly tools film public pages only. When a demo needs a signed-in view, you record it yourself in your own browser with the [Demoly browser extension](https://demoly.ai/demoly-extension); Demoly never receives your product's password.
- Without the Demoly tools, nothing is sent to Demoly until you submit it on the site. See the [privacy policy](https://demoly.ai/privacy) and [terms](https://demoly.ai/terms).

## Repository

- Two plugin folders, both named `demoly` when installed: [`plugins/demoly-codex/`](plugins/demoly-codex/) holds every Skill and is the source of truth; [`plugins/demoly-claude/`](plugins/demoly-claude/) is what the Claude plugin directory receives: the two video Skills (identical copies), the MCP server and no setup material, because the directory refuses plugin files that pair commands or web addresses with settings or credentials. In Claude Code, sign in through `/mcp` instead of `setup-demoly`. Validation scripts and behavior cases stay outside both folders.
- [Architecture](docs/ARCHITECTURE.md): layout and rules for adding Skills.
- [Roadmap](ROADMAP.md).
- Validate before committing: `python3 scripts/validate_repository.py`.

Licensed under the [MIT License](LICENSE).
