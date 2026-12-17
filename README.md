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

Repository: [getpickable/plugins](https://github.com/getpickable/plugins).
