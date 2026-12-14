#!/usr/bin/env bash
set -euo pipefail
reference="$(cd "$(dirname "$0")/.." && pwd)/skills/build-files/references/makefile.md"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cd "$tmp"
awk '/^```make$/ { file = ++n ".mk"; next }
     /^```$/ { file = "" }
     file { print > file }' "$reference"

cat > flux <<'EOF'
#!/bin/sh
echo "$*" >> calls
EOF
chmod +x flux
export PATH="$tmp:$PATH"
export GIT_USERNAME=user GIT_TOKEN=dummy-token GIT_SECRET_REF=repo-auth
export GIT_BRANCH=main GIT_REPO_URL=https://example.org/app.git KUSTOMIZATION_PATH=base
for recipe in 2.mk 3.mk; do
  cat 1.mk "$recipe" > Makefile
  make -n init_cluster > dry 2>&1
  test ! -e calls
  make init_cluster > output 2>&1
  if grep -qF "$GIT_TOKEN" dry output calls; then
    echo "$recipe exposed the token" >&2
    exit 1
  fi
  grep -qF -- '--secret-ref=repo-auth' calls
  rm calls
  if GIT_SECRET_REF= make init_cluster > output 2>&1; then exit 1; fi
  grep -q 'Undefined GIT_SECRET_REF' output
  test ! -e calls
done
echo "makefile-examples-test: ok"
