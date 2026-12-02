#!/usr/bin/env bash
# Behaviour tests for scripts/quiet-run (PASS / FAIL / UNSURE, log on disk).
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
QR="$ROOT/scripts/quiet-run"
WORKDIR="$(mktemp -d)"
trap 'rm -rf "$WORKDIR"' EXIT
export TMPDIR="$WORKDIR/tmp"
mkdir -p "$TMPDIR"

fail() { echo "FAIL: $*" >&2; exit 1; }

# $1 expected exit, $2 name, remaining: command to capture
run() {
  local expected=$1 name=$2
  shift 2
  local out="$WORKDIR/$name.out" ec=0
  set +e
  "$@" >"$out" 2>"$WORKDIR/$name.err"
  ec=$?
  set -e
  [ "$ec" -eq "$expected" ] || fail "$name: exit $ec, expected $expected (stdout=$(cat "$out") stderr=$(cat "$WORKDIR/$name.err"))"
}

log_path_from() {
  sed -n 's/^log: //p' "$1" | tail -n 1
}

# PASS: short stdout, full command output only in the log.
run 0 pass "$QR" --label ok --log "$WORKDIR/ok.log" -- sh -c 'echo noisy-success; exit 0'
grep -qx 'PASS ok' "$WORKDIR/pass.out" || fail "pass: missing PASS line"
grep -qx "log: $WORKDIR/ok.log" "$WORKDIR/pass.out" || fail "pass: missing log path"
[ "$(wc -l < "$WORKDIR/pass.out")" -eq 2 ] || fail "pass: stdout should be verdict + log only"
grep -qx 'noisy-success' "$WORKDIR/ok.log" || fail "pass: log missing command output"
grep -q 'noisy-success' "$WORKDIR/pass.out" && fail "pass: command output leaked to stdout"

# Idempotent: same --log is overwritten on a second run.
run 0 pass2 "$QR" --label ok --log "$WORKDIR/ok.log" -- sh -c 'echo second-run; exit 0'
grep -qx 'second-run' "$WORKDIR/ok.log" || fail "idempotent: log not overwritten"
grep -q 'noisy-success' "$WORKDIR/ok.log" && fail "idempotent: first-run output still in log"

# FAIL: error slice from the log, exit preserved.
run 1 failerr "$QR" --label lint --log "$WORKDIR/lint.log" -- sh -c 'echo filler; echo error: boom; echo more; exit 1'
head -n 1 "$WORKDIR/failerr.out" | grep -qx 'FAIL lint exit=1' || fail "fail: missing FAIL line"
grep -qx 'error: boom' "$WORKDIR/failerr.out" || fail "fail: missing error slice"
grep -q 'filler' "$WORKDIR/failerr.out" && fail "fail: non-matching lines should be omitted when a match exists"
grep -qx "log: $WORKDIR/lint.log" "$WORKDIR/failerr.out" || fail "fail: missing log path"

# FAIL with no error pattern: last lines of the log.
run 7 failtail "$QR" --label test --log "$WORKDIR/tail.log" -- sh -c 'echo only-this; exit 7'
head -n 1 "$WORKDIR/failtail.out" | grep -qx 'FAIL test exit=7' || fail "failtail: missing FAIL line"
grep -qx 'only-this' "$WORKDIR/failtail.out" || fail "failtail: should print last lines"

# --keep-tail limits matched error lines.
run 1 keeptail "$QR" --label clip --keep-tail 2 --log "$WORKDIR/keep.log" -- sh -c 'echo error: a; echo error: b; echo error: c; exit 1'
[ "$(grep -c '^error:' "$WORKDIR/keeptail.out")" -eq 2 ] || fail "keep-tail: expected 2 error lines"
grep -q 'error: a' "$WORKDIR/keeptail.out" && fail "keep-tail: should drop the oldest matches"

# UNSURE: command exit 2 (scripted-verification).
run 2 unsure2 "$QR" --label check --log "$WORKDIR/u2.log" -- sh -c 'echo borderline; exit 2'
head -n 1 "$WORKDIR/unsure2.out" | grep -qx 'UNSURE check exit=2' || fail "unsure2: missing UNSURE line"
grep -qx 'borderline' "$WORKDIR/unsure2.out" || fail "unsure2: should print tail when no error pattern"

# UNSURE: signal termination (128+signal).
run 143 unsure_sig "$QR" --label killed --log "$WORKDIR/sig.log" -- sh -c 'kill -TERM $$'
head -n 1 "$WORKDIR/unsure_sig.out" | grep -qx 'UNSURE killed exit=143' || fail "signal: missing UNSURE line ($(cat "$WORKDIR/unsure_sig.out"))"

# Default log lands under TMPDIR when --log is omitted.
run 0 deflog "$QR" --label def -- sh -c 'echo in-default-log; exit 0'
def_log=$(log_path_from "$WORKDIR/deflog.out")
[ -n "$def_log" ] || fail "default log: no log path"
case $def_log in
  "$TMPDIR"/*) ;;
  *) fail "default log: $def_log is not under TMPDIR=$TMPDIR" ;;
esac
grep -qx 'in-default-log' "$def_log" || fail "default log: missing command output"

# Creates parent directories for --log.
run 0 nested "$QR" --label nest --log "$WORKDIR/a/b/c.log" -- true
[ -f "$WORKDIR/a/b/c.log" ] || fail "nested: log dir not created"

# Wrapper error: missing command after --.
set +e
"$QR" --label no-cmd -- >"$WORKDIR/nocmd.out" 2>"$WORKDIR/nocmd.err"
ec=$?
set -e
[ "$ec" -eq 3 ] || fail "no-cmd: exit $ec, expected 3"
grep -q '^UNSURE no-cmd exit=3$' "$WORKDIR/nocmd.out" || fail "no-cmd: missing UNSURE line"

# Wrapper error: missing --label.
set +e
"$QR" -- true >"$WORKDIR/nolabel.out" 2>"$WORKDIR/nolabel.err"
ec=$?
set -e
[ "$ec" -eq 3 ] || fail "no-label: exit $ec, expected 3"
grep -q '^UNSURE ' "$WORKDIR/nolabel.out" || fail "no-label: missing UNSURE line"

echo "quiet-run-test: ok"
