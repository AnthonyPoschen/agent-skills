#!/usr/bin/env bash
set -euo pipefail
verifier="$(cd "$(dirname "$0")/.." && pwd)/skills/scripted-verification/scripts/verdict-skeleton.sh"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cd "$tmp"
export TMPDIR="$tmp"
cat > run-check <<'EOF'
#!/bin/sh
printf '%s\n' "$OUTPUT"
exit "$STATUS"
EOF
chmod +x run-check

check() {
  local expected=$1 code=$2 output=$3 status=$4 actual=0 result
  result=$(OUTPUT="$output" STATUS="$status" "$verifier") || actual=$?
  if [[ $actual != "$code" || "$result" != "$expected "* ]]; then
    echo "Expected $expected ($code) for '$output' exiting $status, got $result ($actual)" >&2
    exit 1
  fi
  evidence=${result##*evidence=}
  [[ $(cat "$evidence/raw.log") == "$output" ]]
}

check ERROR 3 'score 0.01' 1
check ERROR 3 'score unknown' 0
check ERROR 3 'missing' 0
check ERROR 3 $'score 0.01\nscore 0.50' 0
check ERROR 3 'score 0.01 extra' 0
check PASS 0 'score 0.02' 0
first=$evidence
check UNSURE 2 'score 0.05' 0
check FAIL 1 'score 0.10' 0
grep -qx 'score 0.02' "$first/raw.log"
echo "verdict-test: ok"
