---
name: setup-demoly
description: Connect an AI agent to Demoly (demoly.ai) so it can create launch videos and product demo videos directly, through Demoly's MCP server and a Demoly API key. Use when the user wants to connect, set up, install, or configure Demoly in Claude Code, Codex, Cursor, or another MCP client, add a Demoly API key, or fix a Demoly connection that fails with 401 or 403.
---

# Set up Demoly

Demoly's MCP server lets the agent plan a video, start it, and fetch the download links without leaving the chat. It uses the user's own Demoly account and credits, with the same plan rules as the website. This Skill connects it once; after that, `product-demo-video` and `launch-video` use the Demoly tools.

## 1. Check whether it is already connected

If tools named `get_account`, `plan_video`, `start_video`, `get_video` and `list_videos` from a server named `demoly` are available, call `get_account`. If it returns the plan and credit balance, Demoly is connected; tell the user and stop.

## 2. Create an API key

Ask the user to:

1. Sign in at https://demoly.ai and open https://demoly.ai/app/settings/api.
2. Choose "Create API key", give it a name such as the tool and computer it is for, and leave "Read only" off (a read-only key cannot create videos).
3. Copy the key. It starts with `dy_sk_` and is shown only once.

**Never ask the user to paste the key into the chat, and do not repeat, store or log it.** If they paste it anyway, tell them to revoke that key on the same page and create a new one, because the chat transcript now contains it. Do not write the key into project files or commit it.

## 3. Save the key as an environment variable

The user sets `DEMOLY_API_KEY` in their own shell profile (for example `export DEMOLY_API_KEY=...` in `~/.zshrc` or `~/.bashrc`), then opens a new terminal so the variable is loaded. Give them the line with a placeholder; let them paste the key themselves.

## 4. Add the MCP server

The server URL is `https://demoly.ai/api/mcp` (Streamable HTTP, Bearer token).

Claude Code (run in a terminal where `DEMOLY_API_KEY` is set):

```bash
claude mcp add --transport http demoly https://demoly.ai/api/mcp --header "Authorization: Bearer $DEMOLY_API_KEY"
```

Codex, in `~/.codex/config.toml`:

```toml
[mcp_servers.demoly]
url = "https://demoly.ai/api/mcp"
bearer_token_env_var = "DEMOLY_API_KEY"
```

Other MCP clients (Cursor, Gemini CLI and others): add a remote HTTP server with that URL and the header `Authorization: Bearer <key>`, using the client's own way of reading an environment variable where it has one.

You may run the Claude Code command for the user if they ask and `DEMOLY_API_KEY` is set in that shell; never put the literal key in the command.

## 5. Restart and verify

The agent picks up a new MCP server only in a new session. Ask the user to restart their agent (in Claude Code, `/mcp` shows whether `demoly` is connected), then call `get_account` and report the plan and the credit balance.

## Troubleshooting

| Symptom | Cause and fix |
| --- | --- |
| 401 `UNAUTHORIZED` | The key is wrong, revoked, or the variable was empty when the server was added. Check `echo ${DEMOLY_API_KEY:0:6}` prints `dy_sk_`, create a new key if needed, add the server again. |
| 403 `API_KEY_REQUIRED` | A website login token was used instead of an API key. Use a `dy_sk_` key. |
| 403 `INSUFFICIENT_SCOPE` | The key is read-only. Create a key with "Read only" off. |
| 402 `INSUFFICIENT_CREDITS` | Not enough credits. Point the user to https://demoly.ai/pricing. |
| Tools do not appear | The agent was not restarted, or the server was added in a different project or profile. |

Do not state prices or credit amounts yourself; `get_account` and https://demoly.ai/pricing are the sources.
