# Kubernetes Rules

Validate rendered manifests with kubeconform in CI:

```sh
kustomize build overlays/prod | kubeconform -strict -summary \
  -schema-location default \
  -schema-location 'https://raw.githubusercontent.com/datreeio/CRDs-catalog/main/{{.Group}}/{{.ResourceKind}}_{{.ResourceAPIVersion}}.json'
```

With the rules in `lint/semgrep/` and the rendered manifests in `rendered.yaml`,
run `semgrep --error --config lint/semgrep rendered.yaml` to block violations.
