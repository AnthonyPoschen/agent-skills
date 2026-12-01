#!/bin/sh
# Links repo skills into ~/.agents/skills and those entries into ~/.claude/skills.
# Run: sh tests/link-agent-skills-test.sh
set -eu

ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
LINK="$ROOT/scripts/link-agent-skills.sh"
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT

fail() {
  echo "FAIL $1" >&2
  exit 1
}

assert_link() {
  path=$1
  want=$2
  [ -L "$path" ] || fail "$path is not a symlink"
  got=$(readlink "$path")
  [ "$got" = "$want" ] || fail "$path -> $got, want $want"
}

export HOME="$T/home"
export AGENT_SKILLS_SRC="$T/src"
unset AGENT_SKILLS_DIR
unset CLAUDE_SKILLS_DIR

mkdir -p "$AGENT_SKILLS_SRC/alpha" "$AGENT_SKILLS_SRC/beta" "$HOME/.agents/skills/extra"
mkdir -p "$HOME/.agents/skills/kept" "$HOME/.claude/skills/kept"
printf 'real\n' > "$HOME/.claude/skills/kept/SKILL.md"
elsewhere=$(mktemp -d)
ln -s "$elsewhere" "$HOME/.claude/skills/alpha"
ln -s "$HOME/.agents/skills/gone" "$HOME/.claude/skills/gone"
ln -s "$elsewhere" "$HOME/.claude/skills/other"

out=$(sh "$LINK" 2>&1)
printf '%s\n' "$out"

assert_link "$HOME/.agents/skills/alpha" "$AGENT_SKILLS_SRC/alpha"
assert_link "$HOME/.agents/skills/beta" "$AGENT_SKILLS_SRC/beta"
assert_link "$HOME/.claude/skills/alpha" "$HOME/.agents/skills/alpha"
assert_link "$HOME/.claude/skills/beta" "$HOME/.agents/skills/beta"
assert_link "$HOME/.claude/skills/extra" "$HOME/.agents/skills/extra"
assert_link "$HOME/.claude/skills/other" "$elsewhere"
[ -d "$HOME/.claude/skills/kept" ] && [ ! -L "$HOME/.claude/skills/kept" ] || fail "kept directory was replaced"
[ ! -e "$HOME/.claude/skills/gone" ] || fail "stale claude link remains"
printf '%s\n' "$out" | grep -q "Skipping existing non-symlink skill: $HOME/.claude/skills/kept" || fail "missing skip message"

out=$(sh "$LINK" 2>&1)
printf '%s\n' "$out" | grep -q "Linked 0 skill(s) into $HOME/.agents/skills" || fail "agents relink was not idle"
printf '%s\n' "$out" | grep -q "Linked 0 skill(s) into $HOME/.claude/skills" || fail "claude relink was not idle"

rm -rf "$AGENT_SKILLS_SRC/beta" "$HOME/.agents/skills/extra"
out=$(sh "$LINK" 2>&1)
printf '%s\n' "$out"
[ ! -e "$HOME/.agents/skills/beta" ] || fail "stale agents link remains"
[ ! -e "$HOME/.claude/skills/beta" ] || fail "claude still links removed agents skill"
[ ! -e "$HOME/.claude/skills/extra" ] || fail "claude still links removed extra skill"
assert_link "$HOME/.claude/skills/alpha" "$HOME/.agents/skills/alpha"

export AGENT_SKILLS_DIR="$T/custom-agents"
unset CLAUDE_SKILLS_DIR
mkdir -p "$T/custom-agents/from-custom"
sh "$LINK" >/dev/null
[ -d "$AGENT_SKILLS_DIR/from-custom" ] || fail "custom agents dir lost its own skill"
[ ! -e "$HOME/.claude/skills/from-custom" ] || fail "custom agents dir wrote into the default claude dir"
[ -d "$HOME/.claude/skills/kept" ] || fail "custom agents run changed the default claude dir"

echo "link-agent-skills-test: ok"
