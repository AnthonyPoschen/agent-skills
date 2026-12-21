# Apply Selected Rules To A Repo

1. Check for `go.mod` (Go), `Cargo.toml` (Rust), Kubernetes YAML
   (`kind:` + `apiVersion:`, kustomize or Helm output) and CSS (`*.css` or a
   Stylelint config).
2. For Go, merge the relevant [golangci-lint settings](../rules/go/golangci.yml).
   Copy selected [Semgrep rules and fixtures](../rules/go/semgrep/) together
   into `lint/semgrep/testdata/` so Go tooling skips the intentional violations.
   Run the [two checks](../SKILL.md#give-fast-feedback) from the project root.
3. For Rust, merge selected [Cargo lints](../rules/rust/Cargo-lints.toml) into
   `[workspace.lints]` and opt in library crates only, as its header says.
   Merge the relevant [Clippy settings](../rules/rust/clippy.toml) into
   `clippy.toml`. Run `cargo clippy --all-targets -- -D warnings`. Watch for
   existing `as` casts when introducing cast lints.
4. For Kubernetes, run [kubeconform](../rules/k8s/README.md)
   and copy selected [rules and fixtures](../rules/k8s/semgrep/) together.
   Run them on rendered output (`kustomize build`), so placeholder image names
   are already replaced.
5. For CSS, copy [rules/css/](../rules/css/) (or merge
   [rules/css/create-config.cjs](../rules/css/create-config.cjs)). Set `themeFile`,
   `prefix`, and `deprecated` for your palette. Install `stylelint@16.23.1`
   and `postcss-html`, and run Stylelint as in
   [rules/css/README.md](../rules/css/README.md).
6. If existing violations block adoption, check new code first with
   golangci-lint `new-from-rev` or Semgrep `--baseline-commit`. Reduce the
   backlog under [Baselines Only Shrink](baselines.md).
   Fix genuine violations in the code. Correct a faulty rule with the valid
   case it rejected, then rerun the check.
7. Run [rules/test.sh](../rules/test.sh) for changes to this collection or the
   project's own rule tests for local changes.
