#!/usr/bin/env python3
"""Check that every manifest and client template in this repository parses and agrees on names, versions and URLs.

Standard library only, Python 3.11+, no network: python3 tests/validate.py
"""

from __future__ import annotations

import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "pickable"
HOSTED_URL = "https://pickable.dev/mcp"
SERVER_NAME = "io.github.getpickable/pickable"
KEY = re.compile(r"\b(?:pk_(?:live_|test_)?[A-Za-z0-9]{12,}|sk-[A-Za-z0-9_-]{12,}|gh[pousr]_[A-Za-z0-9]{20,})\b")
LINK = re.compile(r"\]\((?!https?://|#|mailto:)([^)#\s]+)")

errors: list[str] = []


def check(ok: bool, message: str) -> None:
    if not ok:
        errors.append(message)


def files() -> list[Path]:
    return sorted(p for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.relative_to(ROOT).parts)


def load(path: Path):
    text = path.read_text(encoding="utf-8")
    try:
        return tomllib.loads(text) if path.suffix == ".toml" else json.loads(text)
    except ValueError as error:
        check(False, f"{path.relative_to(ROOT)}: does not parse: {error}")
        return {}


def main() -> int:
    docs = {p.relative_to(ROOT).as_posix(): load(p) for p in files() if p.suffix in {".json", ".toml"}}

    # One version everywhere: both plugin manifests, the pinned PyPI package and the registry entry.
    server = docs.get("registry/server.json", {})
    version = server.get("version")
    check(bool(re.fullmatch(r"\d+\.\d+\.\d+", str(version))), "registry/server.json: version is not x.y.z")
    check(server.get("name") == SERVER_NAME, f"registry/server.json: name is not {SERVER_NAME}")
    check([p.get("version") for p in server.get("packages", [])] == [version],
          "registry/server.json: the package version differs from the server version")
    check([r.get("url") for r in server.get("remotes", [])] == [HOSTED_URL],
          f"registry/server.json: the remote is not {HOSTED_URL}")
    for client in ("claude", "cursor"):
        name = f"plugins/pickable/.{client}-plugin/plugin.json"
        manifest = docs.get(name, {})
        check(manifest.get("name") == "pickable", f"{name}: name is not pickable")
        check(manifest.get("version") == version, f"{name}: version differs from registry/server.json")
        market = f".{client}-plugin/marketplace.json"
        sources = [ROOT / p["source"] for p in docs.get(market, {}).get("plugins", [])]
        check([s.resolve() for s in sources] == [PLUGIN], f"{market}: does not point at plugins/pickable")
    for name in ("plugins/pickable/.mcp.json", "plugins/pickable/mcp.json"):
        local = docs.get(name, {}).get("mcpServers", {}).get("pickable", {})
        check(local.get("args") == [f"pickable=={version}", "mcp"], f"{name}: does not pin pickable=={version}")

    # Every client template reaches the hosted server.
    for path in sorted((ROOT / "clients").iterdir()):
        check(HOSTED_URL in path.read_text(encoding="utf-8"), f"clients/{path.name}: {HOSTED_URL} is missing")
        check(f"clients/{path.name}" in (ROOT / "README.md").read_text(encoding="utf-8"),
              f"clients/{path.name}: not listed in README.md")

    for skill in sorted(PLUGIN.glob("skills/*/SKILL.md")):
        front = skill.read_text(encoding="utf-8").split("---")
        check(len(front) > 2 and f"name: {skill.parent.name}\n" in front[1] and "\ndescription: " in front[1],
              f"{skill.relative_to(ROOT)}: front matter needs name (the folder name) and description")

    for path in files():
        name = path.relative_to(ROOT).as_posix()
        text = path.read_text(encoding="utf-8", errors="replace")
        check(not KEY.search(text), f"{name}: looks like it contains a real key")
        if path.suffix == ".md":
            for target in LINK.findall(text):
                check((path.parent / target).exists(), f"{name}: broken link to {target}")

    for error in errors:
        print(f"FAIL {error}")
    print(f"{len(docs)} manifests and templates, version {version}: {'FAIL' if errors else 'OK'}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
