#!/usr/bin/env python3
"""Check Cursor, Copilot, and Claude Code plugin manifests and their skill paths."""

from __future__ import annotations

import json
import sys
from pathlib import Path


SCRIPT_ROOT = Path(__file__).resolve().parents[1]
ROOT = SCRIPT_ROOT
PLUGIN_NAME = "apstack"

CURSOR_PLUGIN = ROOT / ".cursor-plugin" / "plugin.json"
CURSOR_MARKETPLACE = ROOT / ".cursor-plugin" / "marketplace.json"
COPILOT_PLUGIN = ROOT / "plugin.json"
COPILOT_MARKETPLACE = ROOT / ".github" / "plugin" / "marketplace.json"
CLAUDE_PLUGIN = ROOT / ".claude-plugin" / "plugin.json"
CLAUDE_MARKETPLACE = ROOT / ".claude-plugin" / "marketplace.json"

AGENT_PLUGINS_SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"


def fail(errors: list[str], message: str) -> None:
    errors.append(message)


def load_json(path: Path, errors: list[str]) -> dict:
    if not path.is_file():
        fail(errors, f"{path.relative_to(ROOT)}: missing manifest")
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        fail(errors, f"{path.relative_to(ROOT)}: invalid JSON: {exc}")
        return {}
    if not isinstance(data, dict):
        fail(errors, f"{path.relative_to(ROOT)}: manifest must be a JSON object")
        return {}
    return data


def skill_dirs(skills_root: Path) -> set[str]:
    if not skills_root.is_dir():
        return set()
    return {
        child.name
        for child in skills_root.iterdir()
        if child.is_dir() and (child / "SKILL.md").is_file()
    }


def as_path_list(value: object, label: str, errors: list[str]) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, list) and all(isinstance(item, str) for item in value):
        return list(value)
    fail(errors, f"{label}: skills must be a string or array of strings")
    return []


def resolve_skill_path(base: Path, raw: str, label: str, errors: list[str]) -> Path | None:
    if raw.startswith("/") or ".." in Path(raw).parts:
        fail(errors, f"{label}: skill path must be relative and must not contain '..': {raw}")
        return None
    return (base / raw).resolve()


def require_name(data: dict, path: Path, errors: list[str]) -> None:
    name = data.get("name")
    if name != PLUGIN_NAME:
        fail(errors, f"{path.relative_to(ROOT)}: name must be '{PLUGIN_NAME}', got {name!r}")


def check_listed_skills(
    paths: list[str],
    base: Path,
    label: str,
    repo_skills: set[str],
    errors: list[str],
) -> None:
    found: set[str] = set()
    for raw in paths:
        target = resolve_skill_path(base, raw, label, errors)
        if target is None:
            continue
        try:
            display = target.relative_to(ROOT)
        except ValueError:
            display = target
        if not target.exists():
            fail(errors, f"{label}: skill path does not exist: {raw}")
            continue
        if target.is_file():
            if target.name != "SKILL.md":
                fail(errors, f"{label}: skill file must be SKILL.md: {raw}")
                continue
            found.add(target.parent.name)
            continue
        if not target.is_dir():
            fail(errors, f"{label}: skill path is not a file or directory: {raw}")
            continue
        children = skill_dirs(target)
        if not children:
            fail(errors, f"{label}: skill directory has no SKILL.md children: {display}")
        found.update(children)

    missing = repo_skills - found
    extra = found - repo_skills
    if missing:
        fail(
            errors,
            f"{label}: skills/ not fully covered: {', '.join(sorted(missing))}",
        )
    if extra:
        fail(errors, f"{label}: listed skills outside skills/: {', '.join(sorted(extra))}")


def validate_cursor(errors: list[str], repo_skills: set[str]) -> None:
    plugin = load_json(CURSOR_PLUGIN, errors)
    marketplace = load_json(CURSOR_MARKETPLACE, errors)
    if not plugin or not marketplace:
        return

    require_name(plugin, CURSOR_PLUGIN, errors)
    if marketplace.get("name") != PLUGIN_NAME:
        fail(
            errors,
            f"{CURSOR_MARKETPLACE.relative_to(ROOT)}: name must be '{PLUGIN_NAME}'",
        )
    owner = marketplace.get("owner")
    if not isinstance(owner, dict) or not owner.get("name"):
        fail(errors, f"{CURSOR_MARKETPLACE.relative_to(ROOT)}: owner.name is required")

    plugins = marketplace.get("plugins")
    if not isinstance(plugins, list) or not plugins:
        fail(errors, f"{CURSOR_MARKETPLACE.relative_to(ROOT)}: plugins must be a non-empty array")
        return

    entry = next((item for item in plugins if isinstance(item, dict) and item.get("name") == PLUGIN_NAME), None)
    if entry is None:
        fail(errors, f"{CURSOR_MARKETPLACE.relative_to(ROOT)}: missing plugin entry '{PLUGIN_NAME}'")
        return

    source = entry.get("source")
    if not isinstance(source, str) or not source:
        fail(errors, f"{CURSOR_MARKETPLACE.relative_to(ROOT)}: plugin source must be a path string")
        return
    if source.startswith("/") or ".." in Path(source).parts:
        fail(errors, f"{CURSOR_MARKETPLACE.relative_to(ROOT)}: plugin source must stay inside the repo")
        return

    plugin_root = (ROOT / source).resolve()
    manifest = plugin_root / ".cursor-plugin" / "plugin.json"
    if manifest.resolve() != CURSOR_PLUGIN.resolve():
        fail(
            errors,
            f"{CURSOR_MARKETPLACE.relative_to(ROOT)}: source {source!r} does not resolve to {CURSOR_PLUGIN.relative_to(ROOT)}",
        )

    paths = as_path_list(plugin.get("skills"), str(CURSOR_PLUGIN.relative_to(ROOT)), errors)
    check_listed_skills(paths, plugin_root, str(CURSOR_PLUGIN.relative_to(ROOT)), repo_skills, errors)


def validate_copilot(errors: list[str], repo_skills: set[str]) -> None:
    plugin = load_json(COPILOT_PLUGIN, errors)
    marketplace = load_json(COPILOT_MARKETPLACE, errors)
    if not plugin or not marketplace:
        return

    require_name(plugin, COPILOT_PLUGIN, errors)
    if plugin.get("$schema") != AGENT_PLUGINS_SCHEMA:
        fail(
            errors,
            f"{COPILOT_PLUGIN.relative_to(ROOT)}: $schema must be {AGENT_PLUGINS_SCHEMA}",
        )
    if "skills" in plugin:
        fail(
            errors,
            f"{COPILOT_PLUGIN.relative_to(ROOT)}: Agent Plugins 1.0 rejects a skills path field; skills load from skills/",
        )

    if marketplace.get("name") != PLUGIN_NAME:
        fail(errors, f"{COPILOT_MARKETPLACE.relative_to(ROOT)}: name must be '{PLUGIN_NAME}'")
    owner = marketplace.get("owner")
    if not isinstance(owner, dict) or not owner.get("name"):
        fail(errors, f"{COPILOT_MARKETPLACE.relative_to(ROOT)}: owner.name is required")

    plugins = marketplace.get("plugins")
    if not isinstance(plugins, list) or not plugins:
        fail(errors, f"{COPILOT_MARKETPLACE.relative_to(ROOT)}: plugins must be a non-empty array")
        return

    entry = next((item for item in plugins if isinstance(item, dict) and item.get("name") == PLUGIN_NAME), None)
    if entry is None:
        fail(errors, f"{COPILOT_MARKETPLACE.relative_to(ROOT)}: missing plugin entry '{PLUGIN_NAME}'")
        return

    source = entry.get("source")
    if not isinstance(source, str) or not source:
        fail(errors, f"{COPILOT_MARKETPLACE.relative_to(ROOT)}: plugin source must be a path string")
        return
    if source.startswith("/") or ".." in Path(source).parts:
        fail(errors, f"{COPILOT_MARKETPLACE.relative_to(ROOT)}: plugin source must stay inside the repo")
        return

    plugin_root = (ROOT / source).resolve()
    manifest = plugin_root / "plugin.json"
    if not manifest.is_file() or manifest.resolve() != COPILOT_PLUGIN.resolve():
        fail(
            errors,
            f"{COPILOT_MARKETPLACE.relative_to(ROOT)}: source {source!r} does not resolve to {COPILOT_PLUGIN.relative_to(ROOT)}",
        )

    # Agent Plugins 1.0 always loads skills/ at the plugin root. The marketplace
    # skills field is the explicit path for legacy Copilot clients.
    implicit = plugin_root / "skills"
    if not implicit.is_dir():
        fail(errors, f"{COPILOT_PLUGIN.relative_to(ROOT)}: Agent Plugins skills directory is missing: skills/")
    else:
        check_listed_skills(
            ["skills"],
            plugin_root,
            f"{COPILOT_PLUGIN.relative_to(ROOT)} (implicit skills/)",
            repo_skills,
            errors,
        )

    paths = as_path_list(
        entry.get("skills"),
        str(COPILOT_MARKETPLACE.relative_to(ROOT)),
        errors,
    )
    check_listed_skills(
        paths,
        plugin_root,
        str(COPILOT_MARKETPLACE.relative_to(ROOT)),
        repo_skills,
        errors,
    )


def bind_root(root: Path) -> None:
    global ROOT, CURSOR_PLUGIN, CURSOR_MARKETPLACE, COPILOT_PLUGIN, COPILOT_MARKETPLACE
    global CLAUDE_PLUGIN, CLAUDE_MARKETPLACE
    ROOT = root.resolve()
    CURSOR_PLUGIN = ROOT / ".cursor-plugin" / "plugin.json"
    CURSOR_MARKETPLACE = ROOT / ".cursor-plugin" / "marketplace.json"
    COPILOT_PLUGIN = ROOT / "plugin.json"
    COPILOT_MARKETPLACE = ROOT / ".github" / "plugin" / "marketplace.json"
    CLAUDE_PLUGIN = ROOT / ".claude-plugin" / "plugin.json"
    CLAUDE_MARKETPLACE = ROOT / ".claude-plugin" / "marketplace.json"


def repeats_default_skills_dir(root: Path, value: object) -> bool:
    """True when a Claude skills value names the default skills/ directory.

    Claude Code always scans skills/ and adds manifest paths on top. Listing
    that same directory registers each skill twice.
    """
    if isinstance(value, str):
        raw_paths: list[object] = [value]
    elif isinstance(value, list):
        raw_paths = list(value)
    else:
        return False
    default = (root / "skills").resolve()
    for raw in raw_paths:
        if not isinstance(raw, str) or raw.startswith("/") or ".." in Path(raw).parts:
            continue
        try:
            if (root / raw).resolve() == default:
                return True
        except OSError:
            continue
    return False


def validate_claude_hooks(errors: list[str]) -> None:
    """If hooks/hooks.json is present, require a SessionStart command hook."""
    hooks_path = ROOT / "hooks" / "hooks.json"
    if not hooks_path.is_file():
        return
    data = load_json(hooks_path, errors)
    if not data:
        return
    hooks = data.get("hooks")
    if not isinstance(hooks, dict):
        fail(errors, "hooks/hooks.json: top-level 'hooks' object is required")
        return
    session_start = hooks.get("SessionStart")
    if not isinstance(session_start, list) or not session_start:
        fail(errors, "hooks/hooks.json: hooks.SessionStart must be a non-empty array")
        return
    found = False
    for group in session_start:
        if not isinstance(group, dict):
            continue
        for hook in group.get("hooks") or []:
            if isinstance(hook, dict) and hook.get("type") == "command" and hook.get("command"):
                found = True
    if not found:
        fail(errors, "hooks/hooks.json: SessionStart must include a command hook")


def validate_claude(errors: list[str], repo_skills: set[str]) -> None:
    plugin = load_json(CLAUDE_PLUGIN, errors)
    marketplace = load_json(CLAUDE_MARKETPLACE, errors)
    if not plugin or not marketplace:
        return

    require_name(plugin, CLAUDE_PLUGIN, errors)
    cursor = load_json(CURSOR_PLUGIN, errors)
    for field in ("version", "description"):
        if cursor and plugin.get(field) != cursor.get(field):
            fail(
                errors,
                f"{CLAUDE_PLUGIN.relative_to(ROOT)}: {field} must match {CURSOR_PLUGIN.relative_to(ROOT)}",
            )

    label = str(CLAUDE_PLUGIN.relative_to(ROOT))
    if "skills" not in plugin:
        check_listed_skills(["skills"], ROOT, label, repo_skills, errors)
    elif repeats_default_skills_dir(ROOT, plugin.get("skills")):
        fail(
            errors,
            f"{label}: remove skills; Claude Code already scans skills/ and listing it registers those skills twice",
        )
    else:
        extra = as_path_list(plugin.get("skills"), label, errors)
        check_listed_skills(["skills", *extra], ROOT, label, repo_skills, errors)

    if marketplace.get("name") != PLUGIN_NAME:
        fail(errors, f"{CLAUDE_MARKETPLACE.relative_to(ROOT)}: name must be '{PLUGIN_NAME}'")
    owner = marketplace.get("owner")
    if not isinstance(owner, dict) or not owner.get("name"):
        fail(errors, f"{CLAUDE_MARKETPLACE.relative_to(ROOT)}: owner.name is required")

    plugins = marketplace.get("plugins")
    if not isinstance(plugins, list) or not plugins:
        fail(errors, f"{CLAUDE_MARKETPLACE.relative_to(ROOT)}: plugins must be a non-empty array")
        return

    entry = next((item for item in plugins if isinstance(item, dict) and item.get("name") == PLUGIN_NAME), None)
    if entry is None:
        fail(errors, f"{CLAUDE_MARKETPLACE.relative_to(ROOT)}: missing plugin entry '{PLUGIN_NAME}'")
        return

    source = entry.get("source")
    if source != "./":
        fail(
            errors,
            f"{CLAUDE_MARKETPLACE.relative_to(ROOT)}: plugin source must be './' (the marketplace root)",
        )
        return

    plugin_root = (ROOT / source).resolve()
    manifest = plugin_root / ".claude-plugin" / "plugin.json"
    if manifest.resolve() != CLAUDE_PLUGIN.resolve():
        fail(
            errors,
            f"{CLAUDE_MARKETPLACE.relative_to(ROOT)}: source {source!r} does not resolve to {CLAUDE_PLUGIN.relative_to(ROOT)}",
        )

    validate_claude_hooks(errors)


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    root = SCRIPT_ROOT
    if argv and argv[0] == "--root":
        if len(argv) != 2:
            print("usage: validate-plugin-manifests.py [--root DIR]", file=sys.stderr)
            return 2
        root = Path(argv[1])
    elif argv:
        print("usage: validate-plugin-manifests.py [--root DIR]", file=sys.stderr)
        return 2
    bind_root(root)

    errors: list[str] = []
    repo_skills = skill_dirs(ROOT / "skills")
    if not repo_skills:
        fail(errors, "skills/: no skill directories with SKILL.md")

    validate_cursor(errors, repo_skills)
    validate_copilot(errors, repo_skills)
    validate_claude(errors, repo_skills)

    if errors:
        print("Plugin manifest validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print(
        f"Plugin manifest validation passed ({len(repo_skills)} skills in Cursor, Copilot, and Claude Code manifests)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
