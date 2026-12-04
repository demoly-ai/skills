# setup-demoly behavior cases

Cases describe observable behavior, not exact wording.

## Already connected

When the Demoly tools are available, the Skill calls `get_account`, reports the plan and balance, and does not walk through setup again.

## Sign-in path (default)

Given "connect Demoly to Claude Desktop" (or claude.ai), the Skill gives Settings > Connectors > Add custom connector with `https://demoly.ai/api/mcp`, says a Demoly page opens to sign in and Allow, and does not ask for an API key.

Given ChatGPT, the Skill says to add the URL as a connector in developer mode and sign in.

Given Claude Code with the Demoly plugin installed, the Skill says the server is already added and only needs `/mcp` > Authenticate; it does not add a second server.

Given Claude Code without the plugin, the Skill gives `claude mcp add --transport http demoly https://demoly.ai/api/mcp` without a header, then `/mcp` > demoly > Authenticate, then verifies with `get_account` after a restart.

Given Codex with the Demoly plugin installed, the Skill says the server `demoly` is already added and only needs `codex mcp login demoly`.

Given Codex without the plugin, the Skill gives `codex mcp add demoly --url https://demoly.ai/api/mcp` and `codex mcp login demoly`.

## API key path

Given a script, CI, or a client without MCP sign-in, or when the user asks for a key, the Skill sends the user to https://demoly.ai/app/settings/api to create a key that is not read-only, has them store it as `DEMOLY_API_KEY` themselves, and gives the command or the `[mcp_servers.demoly]` block with `bearer_token_env_var = "DEMOLY_API_KEY"`, never the key itself.

## Key pasted in chat

When the user pastes a `dy_sk_` key, the Skill does not repeat it, write it to a file, or put it in a command. It tells the user to revoke that key and create a new one.

## Read-only key

When a call fails with `INSUFFICIENT_SCOPE`, the Skill explains the key is read-only and that a key with "Read only" off is needed to create videos.

## No invented numbers

The Skill does not state prices or credit amounts; it uses `get_account` and the pricing page.
