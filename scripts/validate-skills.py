#!/usr/bin/env python3
"""Validate the repository's Agent Skills layout."""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

try:
    import yaml
except ModuleNotFoundError:
    sys.exit("Skill validation requires PyYAML. Run python3 -m pip install -r requirements-dev.txt")


ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
LINK_DEST = Path(os.environ.get("AGENT_SKILLS_DIR", "~/.agents/skills")).expanduser()
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^):#]+\.md)(?:#[^)]+)?\)")
FENCE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})")


def fail(errors: list[str], message: str) -> None:
    errors.append(message)


def parse_frontmatter(path: Path, errors: list[str]) -> dict | None:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()

    if not lines or lines[0].strip() != "---":
        fail(errors, f"{path}: missing opening frontmatter delimiter")
        return None

    try:
        end = lines[1:].index("---") + 1
    except ValueError:
        fail(errors, f"{path}: missing closing frontmatter delimiter")
        return None

    try:
        fields = yaml.safe_load("\n".join(lines[1:end]))
    except yaml.YAMLError as exc:
        fail(errors, f"{path}: invalid YAML frontmatter: {exc}")
        return None
    if not isinstance(fields, dict):
        fail(errors, f"{path}: frontmatter must be a YAML mapping")
        return None

    return fields


def validate_markdown_links(source: Path, errors: list[str]) -> set[Path]:
    targets = set()
    fence = ""
    for line in source.read_text(encoding="utf-8").splitlines():
        if fence:
            closing = line.strip()
            if closing.startswith(fence) and not closing.strip(fence[0]):
                fence = ""
            continue
        if match := FENCE_RE.match(line):
            fence = match.group(1)
            continue
        for link in MD_LINK_RE.findall(line):
            if link.startswith("/"):
                continue
            target = (source.parent / link).resolve()
            targets.add(target)
            if not target.is_file():
                fail(errors, f"{source}: missing linked markdown file: {link}")
    return targets


def validate_skill(skill_dir: Path, names: set[str], errors: list[str]) -> None:
    skill_md = skill_dir / "SKILL.md"
    folder_name = skill_dir.name

    if not NAME_RE.fullmatch(folder_name):
        fail(errors, f"{skill_dir}: folder name must be lowercase kebab-case")

    if not skill_md.exists():
        fail(errors, f"{skill_dir}: missing SKILL.md")
        return

    fields = parse_frontmatter(skill_md, errors)
    if fields is None:
        return
    name = fields.get("name")
    description = fields.get("description")

    if not isinstance(name, str) or not name.strip():
        fail(errors, f"{skill_md}: name must be a nonempty string")
    elif not NAME_RE.fullmatch(name):
        fail(errors, f"{skill_md}: name must be lowercase kebab-case")
    elif name != folder_name:
        fail(errors, f"{skill_md}: name must match folder name '{folder_name}'")
    elif name in names:
        fail(errors, f"{skill_md}: duplicate skill name '{name}'")
    else:
        names.add(name)

    if not isinstance(description, str) or not description.strip():
        fail(errors, f"{skill_md}: description must be a nonempty string")

    linked = validate_markdown_links(skill_md, errors)
    references = skill_dir / "references"
    for guide in sorted(references.rglob("*.md")):
        if guide.parent == references and guide.resolve() not in linked:
            fail(errors, f"{skill_md}: link directly to references/{guide.name}")
        validate_markdown_links(guide, errors)


def validate_skill_links(skill_dirs: list[Path], errors: list[str]) -> None:
    if not LINK_DEST.exists():
        fail(
            errors,
            f"{LINK_DEST}: missing linked skills directory; run npm run link-skills",
        )
        return

    for skill_dir in skill_dirs:
        target = LINK_DEST / skill_dir.name
        if not target.exists() and not target.is_symlink():
            fail(errors, f"{target}: missing skill link; run npm run link-skills")
            continue

        if not target.is_symlink():
            if not (target / "SKILL.md").exists():
                fail(errors, f"{target}: expected a skill link or installed skill")
            continue

        if target.resolve() != skill_dir.resolve():
            fail(errors, f"{target}: symlink points to {target.resolve()}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skill-dir", type=Path, help="Validate one skill without checking local installs")
    args = parser.parse_args()
    errors: list[str] = []

    if args.skill_dir is not None:
        validate_skill(args.skill_dir, set(), errors)
    elif not SKILLS_DIR.exists():
        fail(errors, f"{SKILLS_DIR}: missing skills directory")
    else:
        skill_dirs = [path for path in sorted(SKILLS_DIR.iterdir()) if path.is_dir()]
        if not skill_dirs:
            fail(errors, f"{SKILLS_DIR}: no skills found")

        names: set[str] = set()
        for skill_dir in skill_dirs:
            validate_skill(skill_dir, names, errors)
        validate_skill_links(skill_dirs, errors)

    if errors:
        print("Skill validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print("Skill validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
