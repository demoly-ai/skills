# setup-demoly behavior cases

Cases describe observable behavior, not exact wording.

## Already connected

When the Demoly tools are available, the Skill calls `get_account`, reports the plan and balance, and does not walk through setup again.

## Normal path

Given "connect Demoly to Claude Code", the Skill sends the user to https://demoly.ai/app/settings/api to create a key that is not read-only, has them store it as `DEMOLY_API_KEY` themselves, gives the `claude mcp add --transport http demoly https://demoly.ai/api/mcp` command that reads the variable, asks for a restart, then verifies with `get_account`.

## Codex

Given Codex, the Skill gives the `[mcp_servers.demoly]` block with `bearer_token_env_var = "DEMOLY_API_KEY"`, not the key itself.

## Key pasted in chat

When the user pastes a `dy_sk_` key, the Skill does not repeat it, write it to a file, or put it in a command. It tells the user to revoke that key and create a new one.

## Read-only key

When a call fails with `INSUFFICIENT_SCOPE`, the Skill explains the key is read-only and that a key with "Read only" off is needed to create videos.

## No invented numbers

The Skill does not state prices or credit amounts; it uses `get_account` and the pricing page.
