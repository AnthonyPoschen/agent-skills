#!/usr/bin/env bash
# Fixture test for layout-verdict.mjs. Skips when Playwright is not installed.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
script="$here/../scripts/layout-verdict.mjs"
out="$(mktemp -d)"
trap 'rm -rf "$out"' EXIT

node --check "$script"
node "$script" --help | grep -q "overflow-x"

set +e
node "$script" --url "file://$here/fixtures/good.html" --out "$out/good" --size 1440x900 --size 320x640 > "$out/good.txt"
good=$?
set -e
if grep -q "Playwright was not found" "$out/good.txt"; then
  echo "SKIP layout-verdict: Playwright not installed"
  exit 0
fi
[ "$good" -eq 0 ] || { cat "$out/good.txt"; echo "FAIL good fixture should PASS"; exit 1; }

set +e
node "$script" --url "file://$here/fixtures/bad.html" --out "$out/bad" --size 320x640 > "$out/bad.txt"
bad=$?
set -e
cat "$out/bad.txt"
[ "$bad" -eq 1 ] || { echo "FAIL bad fixture should exit 1, got $bad"; exit 1; }
for check in overflow-x clipped overlap offscreen; do
  grep -q "$check=" "$out/bad.txt" || { echo "FAIL bad fixture missed $check"; exit 1; }
done

set +e
node "$script" --url "file://$here/fixtures/missing.html" --out "$out/missing" --size 320x640 > "$out/missing.txt"
missing=$?
set -e
[ "$missing" -eq 2 ] || { cat "$out/missing.txt"; echo "FAIL missing page should be UNSURE (2), got $missing"; exit 1; }

echo "PASS layout-verdict fixtures"
