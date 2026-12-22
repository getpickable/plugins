# Pickable plugin

Check whether AI agents can discover, read and use your website or MCP server, fix the failures in your code from
the evidence, and check again. For Claude Code and Cursor.

```
/plugin install pickable --marketplace getpickable/plugins
```

For standalone setup in Claude Code, Cursor, Codex, OpenCode or Antigravity, run
`pickable install-skill` with a Pickable CLI that includes the installer. It installs the
`agent-ready-website` skill and registers `pickable-local` (`uvx pickable mcp`) and `pickable`
(`https://pickable.dev/mcp`). Use `--no-hosted` to skip configuring the hosted entry.

## What it adds

- **`pickable` MCP server (local).** The plugin runs `uvx pickable mcp` with the release pinned in its MCP config. Tools: `run_checks`,
  `run_mcp_checks`, `get_finding`, `diff_runs`, `list_rules`. It can check a dev server on `localhost`. No account
  or key. Requires [uv](https://docs.astral.sh/uv/) and Python 3.10 or newer.
- **`pickable-cloud` MCP server (hosted, optional).** `https://pickable.dev/mcp` checks public URLs without a key. With a workspace
  agent key (`pk_...`, created in your Pickable workspace under Settings, Workspace agent keys), it reads your
  tracked sites and their newest scan.
- **`agent-ready-site` skill.** The loop: baseline run, triage by severity, fix from each finding's evidence,
  run again and diff against the baseline.

Key setup: Claude Code asks for the key when you enable the plugin (leave it empty to use only the local checks).
In Cursor, set the `PICKABLE_AGENT_KEY` environment variable.

## Scope

Results cover only the listed rules. They do not show that a real agent can complete a task on your site, and they
do not predict rankings, AI referrals or revenue. `UNKNOWN`, `NA` and `UNMEASURED` mean not measured; they are not
failures and not passes.

## Privacy Policy

- **Data collection.** The local server sends requests only to the URLs you ask it to check, and sends nothing to
  Pickable: no telemetry, no account. The hosted server receives the tool calls you make to it and your workspace
  agent key, if you set one.
- **Use and storage.** The local server keeps runs in memory only, at most a fixed number, and reads no file except
  a baseline `.json` you name under the working directory. Hosted calls read your workspace's scans.
- **Third-party sharing and retention.** For the hosted server, see the
  [Pickable privacy policy](https://pickable.dev/privacy). The local server shares nothing and keeps
  nothing after it stops.
- **Contact.** The contact address in the [privacy policy](https://pickable.dev/privacy).

License: Apache-2.0.
