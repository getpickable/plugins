# Pickable plugins

Plugin marketplace for [Pickable](https://pickable.yunusardaguney.com): check whether AI agents can discover, read
and use your website or MCP server, then fix it from the evidence and check again.

This folder is the root of the public plugin repository. It holds:

| Path | What |
|---|---|
| `.claude-plugin/marketplace.json` | Claude Code marketplace |
| `.cursor-plugin/marketplace.json` | Cursor marketplace |
| `plugins/pickable/` | The plugin: local and hosted MCP servers and the `agent-ready-site` skill ([README](plugins/pickable/README.md)) |
| `registry/server.json` | Entry for the official MCP Registry |
| `clients/` | Ready-to-copy MCP configuration templates for standalone coding clients |

## Install

Claude Code:

```
/plugin marketplace add getpickable/plugins
/plugin install pickable@pickable
```

Cursor: add the repository as a plugin marketplace, or copy `plugins/pickable/mcp.json` into `.cursor/mcp.json`.

Any MCP client without plugins:

```
uvx pickable mcp
```

## Client configuration templates

Each file under `clients/` configures two MCP servers:

- **`pickable-local`:** runs `uvx pickable mcp` locally over stdio (checks `localhost` and public URLs; no account or key required).
- **`pickable`:** connects to the hosted Streamable HTTP endpoint at `https://pickable.yunusardaguney.com/mcp`. `PICKABLE_AGENT_KEY` is optional and only needed to read your workspace's tracked sites and fix packs; omit `pickable` (or the `Authorization` header) if you only want local checks.

| Template | Client | Target path | Schema notes |
|---|---|---|---|
| [clients/opencode.json](clients/opencode.json) | OpenCode | `opencode.json` or `~/.config/opencode/opencode.json` | `mcp` map (`local` + `remote`) |
| [clients/vscode.mcp.json](clients/vscode.mcp.json) | VS Code | `.vscode/mcp.json` | `servers` map (`stdio` + `http`) |
| [clients/windsurf.mcp_config.json](clients/windsurf.mcp_config.json) | Windsurf | `~/.codeium/windsurf/mcp_config.json` | `mcpServers` map (`command` + `serverUrl`) |
| [clients/antigravity.mcp_config.json](clients/antigravity.mcp_config.json) | Antigravity | `~/.gemini/antigravity/mcp_config.json` | `mcpServers` map (`command` + `serverUrl`) |
| [clients/codex.config.toml](clients/codex.config.toml) | Codex | `~/.codex/config.toml` | `[mcp_servers.pickable-local]` and `[mcp_servers.pickable]` |

Replace `${PICKABLE_AGENT_KEY}` with your `pk_...` workspace agent key (or use your client's env-var substitution syntax, such as `{env:PICKABLE_AGENT_KEY}` in OpenCode or `bearer_token_env_var = "PICKABLE_AGENT_KEY"` in Codex).

Repository: [getpickable/plugins](https://github.com/getpickable/plugins).

## Publishing to the MCP Registry

`.github/workflows/publish-mcp-registry.yml` publishes `registry/server.json` with GitHub OIDC, so no token is
stored or pasted. To release a new version, bump `version` and `packages[].version` in `registry/server.json` in a
pull request (the workflow validates it there) and merge it once that version is on PyPI: the push to `main`
publishes it. A version already in the registry is skipped. The workflow can also be run by hand from the Actions
tab ("publish" ticked).
