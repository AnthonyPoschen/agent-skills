#!/bin/sh
set -eu

SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
ROOT=$(CDPATH= cd -- "$SCRIPT_DIR/.." && pwd)
DEFAULT_AGENTS_DIR="$HOME/.agents/skills"
DEFAULT_CLAUDE_DIR="$HOME/.claude/skills"
SKILLS_SRC=${AGENT_SKILLS_SRC:-"$ROOT/skills"}
SKILLS_DEST=${AGENT_SKILLS_DIR:-"$DEFAULT_AGENTS_DIR"}

if [ "${CLAUDE_SKILLS_DIR+x}" = x ]; then
  CLAUDE_DEST=$CLAUDE_SKILLS_DIR
elif [ "$SKILLS_DEST" = "$DEFAULT_AGENTS_DIR" ]; then
  CLAUDE_DEST=$DEFAULT_CLAUDE_DIR
else
  CLAUDE_DEST=
fi

if [ ! -d "$SKILLS_SRC" ]; then
  echo "Missing skills source directory: $SKILLS_SRC" >&2
  exit 1
fi

mirror_skill_links() {
  src=$1
  dest=$2
  linked=0
  skipped=0
  pruned=0

  mkdir -p "$dest"

  for target in "$dest"/*; do
    [ -L "$target" ] || continue
    current_target=$(readlink "$target")
    case "$current_target" in
      "$src"/*)
        if [ ! -e "$current_target" ]; then
          rm "$target"
          pruned=$((pruned + 1))
        fi
        ;;
    esac
  done

  for skill_dir in "$src"/*; do
    [ -d "$skill_dir" ] || continue

    skill_name=$(basename "$skill_dir")
    target="$dest/$skill_name"

    if [ -L "$target" ]; then
      current_target=$(readlink "$target")
      if [ "$current_target" != "$skill_dir" ]; then
        ln -sfn "$skill_dir" "$target"
        linked=$((linked + 1))
      fi
      continue
    fi

    if [ -e "$target" ]; then
      echo "Skipping existing non-symlink skill: $target" >&2
      skipped=$((skipped + 1))
      continue
    fi

    ln -s "$skill_dir" "$target"
    linked=$((linked + 1))
  done

  echo "Linked $linked skill(s) into $dest. Pruned $pruned stale link(s)."
  if [ "$skipped" -gt 0 ]; then
    echo "Skipped $skipped existing non-symlink skill(s)." >&2
  fi
}

mirror_skill_links "$SKILLS_SRC" "$SKILLS_DEST"

if [ -n "$CLAUDE_DEST" ] && [ "$CLAUDE_DEST" != "$SKILLS_DEST" ]; then
  mirror_skill_links "$SKILLS_DEST" "$CLAUDE_DEST"
fi
