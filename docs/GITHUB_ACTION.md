# Reusable GitHub Action

A composite action that installs `geoimpact-ci==1.2.1` from PyPI in an isolated
environment and runs `geoimpact analyze`. It does not change the engine, Report
V5 or the CLI.

No release tag contains the action yet, including `v1.2.1`. Pin it by full
commit SHA; `7bd707260b564d5e83701c877bc39ff857fd267e` is the commit on `main`
that added it. A copyable workflow and a synthetic example are in
[`examples/quickstart`](../examples/quickstart/).

## Inputs and outputs

| Input | Default | Meaning |
|---|---|---|
| `config` | required | configuration path, relative to the workspace |
| `out` | `geoimpact-evidence` | report directory, a single line |
| `python-version` | `3.11` | interpreter for the isolated environment |

Outputs: `verdict`, `exit-code`, `report-directory`.

```yaml
permissions:
  contents: read

jobs:
  geoimpact:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: soroushkarahrodi79-oss/geoimpact-ci@7bd707260b564d5e83701c877bc39ff857fd267e
        id: geoimpact
        with:
          config: geoimpact.yml
      - uses: actions/upload-artifact@v7
        if: ${{ !cancelled() && steps.geoimpact.outputs.report-directory != '' }}
        with:
          name: geoimpact-evidence
          path: ${{ steps.geoimpact.outputs.report-directory }}
```

| Outcome | `exit-code` | Step result | Report files |
|---|---:|---|---|
| PASS | 0 | success | written |
| BLOCK | 1 | failure | written |
| ERROR | 2 | failure | not written |

GitHub shows BLOCK and ERROR as failed steps, so read the `verdict` output to
tell them apart. A failed Python setup or installation also reports ERROR and 2.
On ERROR, files already in the output directory are left untouched and
`report-directory` is empty. `exit-code` is the GeoImpact outcome; GitHub does
not expose the step's process exit code to later steps.

## Reproducibility and security

- The action needs only `contents: read` for your checkout and uses no secrets
  or token.
- The engine version and its three direct dependencies are pinned. Transitive
  dependencies (such as NumPy) are resolved by pip at run time and are not
  hash-locked.
- Installation accepts wheels only and ignores pip environment settings, so a
  private package mirror configured through them is not used.
- Configurations may name absolute paths. Review untrusted configurations
  before running them (see [SECURITY.md](../SECURITY.md)).

Self-tested on GitHub-hosted Ubuntu, Windows and macOS runners. Self-hosted
runners are untested. The action needs network access to GitHub and PyPI.
