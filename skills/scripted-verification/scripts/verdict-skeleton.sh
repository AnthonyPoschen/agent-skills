#!/usr/bin/env bash
# Verdict script skeleton. Replace measure() and the thresholds.
# Exit codes: 0 PASS, 1 FAIL, 2 UNSURE (agent reviews evidence first), 3 check error.
set -euo pipefail

if [[ $# == 0 ]]; then
  out=$(mktemp -d "${TMPDIR:-/tmp}/verify.XXXXXXXX") || exit 3
elif [[ $# == 2 && $1 == --out && -n $2 ]]; then
  out=$2
  mkdir -p -- "$out" || exit 3
else
  echo "usage: $0 [--out DIR]" >&2
  exit 3
fi

verdict() { printf '%s %s evidence=%s\n' "$1" "$2" "$out"; exit "$3"; }
trap 'verdict ERROR "check failed to run" 3' ERR

measure() {
  # Run the real check. Keep raw output in $out; echo one number.
  ./run-check > "$out/raw.log" 2>&1 || return 1
  awk '$1 == "score" { if (NF != 2 || ++seen > 1) exit 1; print $2 }' "$out/raw.log"
}

pass_max=0.02   # above the measured noise floor
fail_min=0.10   # clearly broken
export LC_ALL=C
score=$(measure) || verdict ERROR "measurement failed" 3
number='^[+-]?([0-9]+([.][0-9]*)?|[.][0-9]+)([eE][+-]?[0-9]+)?$'
[[ $score =~ $number ]] || verdict ERROR "expected one numeric score" 3
printf '%s\n' "$score" > "$out/score.txt"

if awk -v score="$score" -v max="$pass_max" 'BEGIN{exit !(score <= max)}'; then
  verdict PASS "score=$score" 0
elif awk -v score="$score" -v min="$fail_min" 'BEGIN{exit !(score >= min)}'; then
  verdict FAIL "score=$score" 1
else
  verdict UNSURE "score=$score in borderline band" 2
fi
