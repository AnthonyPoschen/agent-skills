#!/usr/bin/env python3
import argparse
import json
import os
from pathlib import Path
import subprocess
import time


def git(*args, cwd=None):
    env = dict(os.environ, GIT_OPTIONAL_LOCKS="0", GIT_NO_LAZY_FETCH="1",
               GIT_ALLOW_PROTOCOL="", GIT_NO_REPLACE_OBJECTS="1")
    for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_COMMON_DIR", "GIT_INDEX_FILE"):
        env.pop(key, None)
    result = subprocess.run(
        ["git", "-c", "core.fsmonitor=false", "-c", "core.hooksPath=/dev/null", *args],
        env=env, cwd=cwd, capture_output=True,
    )
    if result.returncode or result.stderr:
        raise RuntimeError(os.fsdecode(result.stderr).strip() or "Git command failed")
    return os.fsdecode(result.stdout).removesuffix("\n")


def resolve_base(requested):
    defaults = ("refs/remotes/origin/HEAD", "refs/heads/main", "refs/heads/master")
    candidates = defaults if requested is None else (requested,)
    for ref in candidates:
        if not ref:
            continue
        try:
            return ref, git("rev-parse", "--verify", "--end-of-options", f"{ref}^{{commit}}")
        except RuntimeError:
            continue
    return requested, None


def history(head, base_head):
    age = unique = None
    if not head:
        return age, unique, "unknown HEAD"
    try:
        stamp = git("rev-list", "-1", "--timestamp", head).split()[0]
        age = int((time.time() - int(stamp)) // 86400)
        if not base_head:
            return age, unique, "unknown base"
        if git("rev-parse", "--is-shallow-repository") == "true":
            return age, unique, "shallow history"
        unique = int(git("rev-list", "--count", f"{base_head}..{head}"))
        return age, unique, "commits outside base" if unique else None
    except RuntimeError:
        return age, unique, "unreadable history"


def checkout_status(path):
    options = []
    for key in git("config", "--name-only", "--null", "--list", cwd=path).split("\0"):
        if key.startswith("filter.") and key.endswith((".clean", ".process")):
            options.extend(["-c", key + "="])
    status = git(*options, "status", "--porcelain=v1", "-z", "--no-renames", "--ignored",
                 "--untracked-files=normal", "--ignore-submodules=none", cwd=path)
    entries = status.split("\0")[:-1]
    untracked = sum(item.startswith("?? ") for item in entries)
    ignored = sum(item.startswith("!! ") for item in entries)
    return len(entries) - untracked - ignored, untracked, ignored


def audit(tree, mirror, common, base_head):
    path = Path(tree["worktree"])
    head = tree.get("HEAD")
    branch = tree.get("branch", "").removeprefix("refs/heads/") or None
    hold = [flag for flag in ("locked", "prunable") if flag in tree]
    if not branch:
        hold.append("detached")
    elif not mirror or path != mirror / branch:
        hold.append("outside mirror")
    age, unique, issue = history(head, base_head)
    if issue:
        hold.append(issue)
    tracked = untracked = ignored = size = None
    try:
        if path.resolve(strict=True) != path or not (path / ".git").is_file():
            hold.append("missing or redirected checkout")
        elif git("rev-parse", "--path-format=absolute", "--git-common-dir",
                 "--show-toplevel", "HEAD", cwd=path) != f"{common}\n{path}\n{head}":
            hold.append("checkout mismatch")
        else:
            try:
                size = int(subprocess.check_output(["du", "-sk", path], stderr=subprocess.PIPE).split()[0])
            except (OSError, subprocess.CalledProcessError):
                hold.append("unreadable size")
            tracked, untracked, ignored = checkout_status(path)
    except FileNotFoundError:
        hold.append("missing path")
    except (OSError, RuntimeError) as error:
        if "clean filter" in str(error):
            hold.append("status needs a clean filter")
        else:
            hold.append("unreadable status")
    if tracked:
        hold.append("tracked changes")
    if untracked:
        hold.append("untracked files")
    if ignored:
        hold.append("ignored files")
    return dict(path=str(path), branch=branch, head=head, commit_age_days=age, size_kib=size,
                ancestor=None if unique is None else unique == 0, unique_commits=unique,
                locked="locked" in tree, prunable="prunable" in tree,
                tracked=tracked, untracked=untracked, ignored=ignored,
                decision="hold" if hold else "review", hold=hold)


def main():
    parser = argparse.ArgumentParser(description="Print one JSON record per linked worktree. No cleanup.")
    parser.add_argument("--base", help="Local ref or commit. Defaults to origin/HEAD, main, then master.")
    args = parser.parse_args()
    try:
        common = git("rev-parse", "--path-format=absolute", "--git-common-dir")
        records = git("worktree", "list", "--porcelain", "-z").split("\0\0")
    except (OSError, RuntimeError) as error:
        parser.error(str(error))
    primary = Path(records[0].split("\0")[0].removeprefix("worktree "))
    root = Path.home() / "git"
    mirror = Path.home() / "worktree" / primary.relative_to(root) if root in primary.parents else None
    base, base_head = resolve_base(args.base)
    for record in records[1:]:
        if record:
            tree = dict(field.partition(" ")[::2] for field in record.split("\0"))
            row = audit(tree, mirror, common, base_head)
            row.update(base=base, base_head=base_head,
                       base_source="explicit" if args.base is not None else "default")
            print(json.dumps(row))


if __name__ == "__main__":
    main()
