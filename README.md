# Pickable plugins

Plugin marketplace for [Pickable](https://pickable.dev): check whether AI agents can discover, read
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

With a Pickable CLI that includes the installer, run this from your project directory:

```sh
pickable install-skill --dry-run --json
pickable install-skill
```

The installer detects Claude Code, Cursor, Codex, OpenCode and Antigravity. Use `--client codex`
or another supported client name to select one explicitly, and `--scope user` for home-directory
configuration. It installs the `agent-ready-website` skill, `pickable-local` (`uvx pickable mcp`),
and the keyless hosted `pickable` entry (`https://pickable.dev/mcp`). Pass `--no-hosted` to skip
configuring the hosted entry.

### Marketplace and manual setup

Claude Code:

```
/plugin marketplace add getpickable/plugins
/plugin install pickable@pickable
```

Cursor: add the repository as a plugin marketplace, merge `plugins/pickable/mcp.json` into `.cursor/mcp.json`, or use the one-click link (hosted server, no key):
[Add to Cursor](https://cursor.com/en/install-mcp?name=pickable&config=eyJ1cmwiOiJodHRwczovL3BpY2thYmxlLmRldi9tY3AifQ%3D%3D).

VS Code: [Install in VS Code](https://vscode.dev/redirect/mcp/install?name=pickable&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fpickable.dev%2Fmcp%22%7D) (hosted server, no key), or merge `clients/vscode.mcp.json` into `.vscode/mcp.json`.

Codex, Gemini CLI:

```
codex mcp add pickable --url https://pickable.dev/mcp
gemini mcp add --transport http pickable https://pickable.dev/mcp
```

Any MCP client without plugins:

```
uvx pickable mcp
```

## Client configuration templates

Five templates configure both MCP servers. The seven rows marked “hosted only” configure `pickable` alone.

- **`pickable-local`:** runs `uvx pickable mcp` locally over stdio (checks `localhost` and public URLs; no account or key required).
- **`pickable`:** connects to the hosted Streamable HTTP endpoint at `https://pickable.dev/mcp`. Omit `pickable` for local-only checks. Remove the `Authorization` header, where present, for keyless hosted checks.

| Template | Client | Target path | Schema notes |
|---|---|---|---|
| [clients/opencode.json](clients/opencode.json) | OpenCode | `opencode.json` or `~/.config/opencode/opencode.json` | `mcp` map (`local` + `remote`) |
| [clients/vscode.mcp.json](clients/vscode.mcp.json) | VS Code | `.vscode/mcp.json` | `servers` map (`stdio` + `http`) |
| [clients/windsurf.mcp_config.json](clients/windsurf.mcp_config.json) | Windsurf | `~/.codeium/windsurf/mcp_config.json` | `mcpServers` map (`command` + `serverUrl`) |
| [clients/antigravity.mcp_config.json](clients/antigravity.mcp_config.json) | Antigravity | `~/.gemini/antigravity/mcp_config.json` | `mcpServers` map (`command` + `serverUrl`) |
| [clients/codex.config.toml](clients/codex.config.toml) | Codex | `~/.codex/config.toml` | `[mcp_servers.pickable-local]` and `[mcp_servers.pickable]` |
| [clients/zed.settings.json](clients/zed.settings.json) | Zed | `~/.config/zed/settings.json` | hosted only, `context_servers` |
| [clients/cline_mcp_settings.json](clients/cline_mcp_settings.json) | Cline | `cline_mcp_settings.json` | hosted only, `type: streamableHttp` |
| [clients/roo-code.mcp.json](clients/roo-code.mcp.json) | Roo Code | `.roo/mcp.json` | hosted only, `type: streamable-http` |
| [clients/continue.pickable.yaml](clients/continue.pickable.yaml) | Continue | `.continue/mcpServers/pickable.yaml` | hosted only |
| [clients/kiro.mcp.json](clients/kiro.mcp.json) | Kiro | `.kiro/settings/mcp.json` | hosted only |
| [clients/junie.mcp.json](clients/junie.mcp.json) | JetBrains Junie | `.junie/mcp/mcp.json` | hosted only, no `type` |
| [clients/copilot-agent.mcp.json](clients/copilot-agent.mcp.json) | GitHub Copilot cloud agent | repository Settings > Copilot > MCP servers | hosted only, read-only tool allowlist |

The hosted server works without a key (`run_checks`, `list_checks`, skills). To read your workspace, replace `${PICKABLE_AGENT_KEY}` with your `pk_...` workspace agent key, or use your client's env-var substitution syntax, such as `{env:PICKABLE_AGENT_KEY}` in OpenCode. In Codex, uncomment `bearer_token_env_var = "PICKABLE_AGENT_KEY"`; Codex sends `http_headers` values literally.

Repository: [getpickable/plugins](https://github.com/getpickable/plugins).
