#!/bin/sh
# Incremental Grok session extract. Run on zanven-pc, which holds ~/.grok/sessions.
# Idempotent: extract_grok_sessions.py skips sessions already recorded in .state.json.
set -eu

script_dir=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
sessions=${GROK_SESSIONS:-/home/zanven/.grok/sessions}
out=${GROK_INGEST_OUT:-/home/zanven/grok-ingest/condensed}

if [ ! -d "$sessions" ]; then
  printf 'sessions dir missing: %s\n' "$sessions" >&2
  exit 1
fi

stamp=$(mktemp)
written=$(mktemp)
trap 'rm -f "$stamp" "$written"' EXIT
touch "$stamp"

python3 "$script_dir/extract_grok_sessions.py" --sessions "$sessions" --out "$out"

find "$out" -type f -name '*.md' -newer "$stamp" | sort > "$written"
echo "new files:"
if [ -s "$written" ]; then
  cat "$written"
else
  echo "(none)"
fi
