#!/usr/bin/env python3
"""Validate repository-level Agent Skill and plugin invariants. Standard library only."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# The plugin is the only folder submitted to plugin directories; scripts and tests stay outside it.
PLUGIN = "plugins/demoly"
PLUGIN_DIR = ROOT / PLUGIN
SKILLS_DIR = PLUGIN_DIR / "skills"
PLUGIN_SUFFIXES = {".md", ".json", ".yaml", ".png"}
PLUGIN_NAMES = {"LICENSE"}
# Skills must not make the agent read credentials from the user's machine; keys are set up on the website.
CREDENTIAL_PATTERN = re.compile(r"DEMOLY_API_KEY|bearer_token_env_var|Authorization: Bearer \$")
NAME_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK_PATTERN = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
SHARED_REFERENCES = ["references/demoly-handoff.md"]
SITE_ROUTES = {"/", "/app/create", "/app/library", "/app/settings/api", "/api/mcp", "/contact-us", "/privacy",
               "/terms", "/login", "/signup", "/pricing", "/demoly-extension"}
SITE_URL = re.compile(r"https://demoly\.ai((?:/[a-z-]+)+/?)?")

errors: list[str] = []


def err(message: str) -> None:
    errors.append(message)


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


def frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        err(f"{rel(path)} must start with YAML frontmatter")
        return {}
    data: dict[str, str] = {}
    for line in match.group(1).splitlines():
        key, sep, value = line.partition(":")
        if not sep or line.startswith(" "):
            err(f"{rel(path)}: frontmatter must be single-line `key: value` pairs")
            continue
        data[key.strip()] = value.strip()
    return data


def check_links(path: Path) -> None:
    text = path.read_text(encoding="utf-8")
    for target in LINK_PATTERN.findall(text):
        if target.startswith(("http://", "https://", "#", "mailto:")):
            continue
        local = target.split("#", 1)[0].strip()
        if local and not (path.parent / local).resolve().exists():
            err(f"{rel(path)}: broken local link {target}")
    for match in SITE_URL.finditer(text):
        route = match.group(1) or "/"
        if route not in SITE_ROUTES:
            err(f"{rel(path)}: unknown demoly.ai route {route}")


def check_skill(skill: Path) -> None:
    skill_md = skill / "SKILL.md"
    if not skill_md.is_file():
        err(f"{rel(skill)} is missing SKILL.md")
        return
    meta = frontmatter(skill_md)
    if set(meta) != {"name", "description"}:
        err(f"{rel(skill_md)}: frontmatter must contain only name and description")
    if meta.get("name") != skill.name or not NAME_PATTERN.match(skill.name):
        err(f"{rel(skill_md)}: name must be kebab-case and equal the directory name")
    description = meta.get("description", "")
    if not 50 <= len(description) <= 1024:
        err(f"{rel(skill_md)}: description must be 50-1024 characters")
    if len(skill_md.read_text(encoding="utf-8").splitlines()) > 500:
        err(f"{rel(skill_md)}: keep SKILL.md under 500 lines; move detail to references/")
    agent = skill / "agents" / "openai.yaml"
    if not agent.is_file():
        err(f"{rel(skill)} is missing agents/openai.yaml")
    elif f"${skill.name}" not in agent.read_text(encoding="utf-8"):
        err(f"{rel(agent)}: default_prompt must mention ${skill.name}")
    if not (ROOT / "tests" / skill.name / "cases.md").is_file():
        err(f"tests/{skill.name}/cases.md is missing")
    for name in ("README.md", "CHANGELOG.md"):
        if (skill / name).exists():
            err(f"{rel(skill)}: do not put {name} inside a Skill")
    for md in skill.rglob("*.md"):
        check_links(md)


def check_shared(skills: list[Path]) -> None:
    for ref in SHARED_REFERENCES:
        copies = {s.name: (s / ref).read_text(encoding="utf-8") for s in skills if (s / ref).exists()}
        if len(set(copies.values())) > 1:
            err(f"{ref} differs between Skills {sorted(copies)}; keep the copies identical")


def check_manifests() -> None:
    def load(path: str) -> dict:
        try:
            return json.loads((ROOT / path).read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            err(f"{path}: {exc}")
            return {}

    claude = load(f"{PLUGIN}/.claude-plugin/plugin.json")
    codex = load(f"{PLUGIN}/.codex-plugin/plugin.json")
    market = load(".claude-plugin/marketplace.json")
    agents_market = load(".agents/plugins/marketplace.json")
    entry = next(iter(market.get("plugins", [])), {})
    agents_entry = next(iter(agents_market.get("plugins", [])), {})
    if entry.get("source") != f"./{PLUGIN}":
        err(f".claude-plugin/marketplace.json: source must be ./{PLUGIN}")
    if agents_entry.get("source", {}).get("path") != f"./{PLUGIN}":
        err(f".agents/plugins/marketplace.json: source path must be ./{PLUGIN}")
    if claude.get("privacyPolicyUrl") != "https://demoly.ai/privacy":
        err(f"{PLUGIN}/.claude-plugin/plugin.json must set privacyPolicyUrl")
    versions = {claude.get("version"), codex.get("version"), entry.get("version")}
    if len(versions) != 1:
        err(f"plugin versions differ: {sorted(map(str, versions))}")
    names = {claude.get("name"), codex.get("name"), entry.get("name"), agents_entry.get("name")}
    if len(names) != 1:
        err(f"plugin names differ: {sorted(map(str, names))}")
    if codex.get("skills") != "./skills/":
        err(f"{PLUGIN}/.codex-plugin/plugin.json must expose ./skills/")
    if codex.get("mcpServers") != "./.mcp.json":
        err(f"{PLUGIN}/.codex-plugin/plugin.json must point mcpServers at ./.mcp.json")
    mcp = load(f"{PLUGIN}/.mcp.json")
    if mcp.get("mcpServers") != {"demoly": {"type": "http", "url": "https://demoly.ai/api/mcp"}}:
        err(f"{PLUGIN}/.mcp.json must declare only the demoly http server at https://demoly.ai/api/mcp, without credentials")


def check_plugin_files() -> None:
    """Plugin directories accept scripts only from verified organizations: keep the plugin to prose and data."""
    for path in PLUGIN_DIR.rglob("*"):
        if path.is_file() and path.suffix not in PLUGIN_SUFFIXES and path.name not in PLUGIN_NAMES:
            err(f"{rel(path)}: only Markdown, JSON, YAML, PNG and LICENSE files may live in {PLUGIN}/")
    for path in PLUGIN_DIR.rglob("*.md"):
        if CREDENTIAL_PATTERN.search(path.read_text(encoding="utf-8")):
            err(f"{rel(path)}: do not tell the agent to read an API key from the user's machine")


def main() -> int:
    if not SKILLS_DIR.is_dir():
        err(f"missing {PLUGIN}/skills/")
        skills = []
    else:
        skills = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir() and not p.name.startswith("."))
    if not skills:
        err("the repository must contain at least one Skill")
    for skill in skills:
        check_skill(skill)
    check_shared(skills)
    check_manifests()
    check_plugin_files()
    for md in ROOT.glob("*.md"):
        check_links(md)
    for md in (ROOT / "docs").glob("*.md"):
        check_links(md)
    if errors:
        for message in errors:
            print(f"ERROR: {message}", file=sys.stderr)
        return 1
    print(f"OK: {len(skills)} Skills validated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
