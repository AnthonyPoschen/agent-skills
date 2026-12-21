#!/usr/bin/env bash
# Claude Code scans skills/ by default and adds a manifest "skills" path on top.
# Listing that same directory must fail validation. Run: bash tests/claude-plugin-manifest-test.sh
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
VALIDATE="$ROOT/scripts/validate-plugin-manifests.py"
T="$(mktemp -d)"
trap 'rm -rf "$T"' EXIT

fixture() {
  local dest="$1"
  mkdir -p "$dest/.cursor-plugin" "$dest/.github/plugin" "$dest/.claude-plugin" "$dest/skills/alpha"
  cp "$ROOT/plugin.json" "$dest/plugin.json"
  cp "$ROOT/.cursor-plugin/plugin.json" "$ROOT/.cursor-plugin/marketplace.json" "$dest/.cursor-plugin/"
  cp "$ROOT/.github/plugin/marketplace.json" "$dest/.github/plugin/"
  cp "$ROOT/.claude-plugin/plugin.json" "$ROOT/.claude-plugin/marketplace.json" "$dest/.claude-plugin/"
  printf -- '---\nname: alpha\ndescription: test\n---\n# alpha\n' > "$dest/skills/alpha/SKILL.md"
}

set_skills() {
  python3 - "$1" "$2" <<'PY'
import json, sys
path, raw = sys.argv[1], sys.argv[2]
data = json.loads(open(path, encoding="utf-8").read())
data["skills"] = json.loads(raw)
open(path, "w", encoding="utf-8").write(json.dumps(data, indent=2) + "\n")
PY
}

expect_reject() {
  local dest="$1"
  local label="$2"
  set +e
  local out code
  out=$(python3 "$VALIDATE" --root "$dest" 2>&1)
  code=$?
  set -e
  if [[ "$code" -ne 1 ]] || ! grep -q 'registers those skills twice' <<<"$out"; then
    echo "FAIL $label (exit $code)"
    echo "$out"
    exit 1
  fi
  echo "PASS $label"
}

bad="$T/bad"
fixture "$bad"
set_skills "$bad/.claude-plugin/plugin.json" '"./skills/"'
expect_reject "$bad" "rejects skills ./skills/"

set_skills "$bad/.claude-plugin/plugin.json" '["skills/"]'
expect_reject "$bad" "rejects skills [skills/]"

good="$T/good"
fixture "$good"
python3 "$VALIDATE" --root "$good" >/dev/null
echo "PASS omitted skills key"

python3 "$VALIDATE" >/dev/null
echo "PASS repo manifests"

# SessionStart hook: present in this repo, valid, and prints the short reminder.
HOOKS="$ROOT/hooks/hooks.json"
START="$ROOT/hooks/session-start.sh"
CONTEXT="$ROOT/hooks/session-start-context.md"
[ -f "$HOOKS" ] || { echo "FAIL missing hooks/hooks.json"; exit 1; }
[ -x "$START" ] || { echo "FAIL hooks/session-start.sh is not executable"; exit 1; }
[ -s "$CONTEXT" ] || { echo "FAIL empty or missing session reminder"; exit 1; }
startup_command=$(python3 - "$HOOKS" <<'PY'
import json
import re
import sys
from pathlib import Path

groups = json.loads(Path(sys.argv[1]).read_text())["hooks"]["SessionStart"]
for group in groups:
    if re.search(group.get("matcher", ""), "startup"):
        for hook in group["hooks"]:
            if hook["type"] == "command" and "session-start.sh" in hook["command"]:
                print(hook["command"])
                sys.exit(0)
sys.exit("FAIL session-start script is not registered for startup")
PY
)
(cd "$T" && CLAUDE_PLUGIN_ROOT="$ROOT" sh -c "$startup_command") | cmp "$CONTEXT" -
echo "PASS session-start hook"
