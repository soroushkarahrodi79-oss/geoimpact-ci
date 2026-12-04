# Reusable GitHub Action

A composite action that installs the released GeoImpact CI 1.2.0 commit in an
isolated environment and runs `geoimpact analyze`. It does not change the
engine, Report V5 or the CLI.

No release tag contains the action yet. Pin it by the full commit SHA of a
reviewed commit on `main`.

```yaml
permissions:
  contents: read

jobs:
  geoimpact:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: soroushkarahrodi79-oss/geoimpact-ci@<full-commit-sha>
        id: geoimpact
        with:
          config: geoimpact.yml
      - uses: actions/upload-artifact@v7
        if: always() && steps.geoimpact.outputs.report-directory != ''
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
tell them apart. On ERROR, files already in the output directory are left
untouched and `report-directory` is empty. A failure while installing the
engine stops the step before any verdict output exists.

A complete synthetic example is in
[the self-test workflow](../.github/workflows/action-selftest.yml), using the
files in `tests/fixtures/`.

Self-tested on GitHub-hosted Ubuntu and Windows runners. The action needs
network access to GitHub and PyPI.
