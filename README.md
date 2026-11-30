# Demoly Skills

Official Agent Skills from [Demoly](https://demoly.ai/). Give your AI agent a product URL and get a launch video or a product demo video planned with you, then generated on demoly.ai.

## What the Skills do

| Skill | Use it for |
| --- | --- |
| [`launch-video`](skills/launch-video/SKILL.md) | A narrated launch or promo video built from your product's website: launches, landing pages, social posts. |
| [`product-demo-video`](skills/product-demo-video/SKILL.md) | A narrated walkthrough recorded in your real web app, optionally signed in: feature tours, onboarding, sales demos. |

Your agent reads your product page, drafts the brief with you (audience, what to lead with, which flow to show), and gives you a Demoly link with the product URL and video type already filled in. You paste the brief, pick options, and Demoly makes the video.

Demoly has no agent API yet, so videos are always generated on demoly.ai, under your own account.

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

DeepSeek Harness loads Skills from `~/.agents/skills` (all your projects) or `.agents/skills` in a project, so no plugin is needed. Copy the folders under `skills/` into one of them:

```bash
git clone https://github.com/demoly-ai/skills.git demoly-skills
mkdir -p ~/.agents/skills && cp -R demoly-skills/skills/* ~/.agents/skills/
```

### Other agents (Cursor, Gemini CLI, Copilot, Windsurf and more)

With the [Skills CLI](https://github.com/vercel-labs/skills):

```bash
npx skills add demoly-ai/skills
```

Or copy the folders under `skills/` into your agent's Skills directory, for example `~/.claude/skills/` or `~/.agents/skills/`.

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

## Privacy and safety

- The plugin contains only Skills: instructions for your agent. It has no hooks, scripts, or MCP servers, and it does not call any Demoly service.
- To draft the brief, your agent may open the product URL you give it with its own web tools. The result is a demoly.ai link that you open yourself.
- The Skills never ask for passwords. When a demo needs a signed-in view, you enter a test account on demoly.ai yourself, not in the chat.
- Nothing is sent to Demoly until you submit it on the site. See the [privacy policy](https://demoly.ai/privacy) and [terms](https://demoly.ai/terms).

## Repository

- [Architecture](docs/ARCHITECTURE.md): layout and rules for adding Skills.
- [Roadmap](ROADMAP.md).
- Validate before committing: `python3 scripts/validate_repository.py`.

Licensed under the [MIT License](LICENSE).
