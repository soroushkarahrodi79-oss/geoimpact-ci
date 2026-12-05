# Contributing

GeoImpact CI is a small research-software project maintained by one person.
Bug reports, reproducibility problems, unclear documentation and cases where the
tool does not fit are all useful.

## Report a problem

Open an issue with your operating system, Python version, the GeoImpact version,
the command, its exit code and the error text. Use a small synthetic example if
you can. Do not attach confidential data or data you may not redistribute.
Security problems follow [SECURITY.md](SECURITY.md).

## Set up and test

Python 3.11 or later and Git are required.

```text
python -m venv .venv
source .venv/bin/activate        # PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -e ".[test]"
python -m pytest
```

If a change touches code, packaging or fixtures, also run the contract checks
listed in [the CI workflow](.github/workflows/geoimpact-ci.yml). Documentation
changes do not need local qualification beyond what CI runs.

## Scope

Open an issue before starting anything that would change:

- the analysis CRS, spatial predicates or geometry types;
- PASS/BLOCK/ERROR semantics or exit codes;
- the report contract (V5) or canonical output hashes;
- runtime dependencies.

The current contract is in the [README](README.md) and
[architecture](docs/ARCHITECTURE_V1.md). Gate reports, release records and
research cases are historical evidence: add a new record instead of rewriting
one.

## Data and licensing

Code is MIT-licensed. Files under `research/` are **not** relicensed by that
license; see [NOTICE.md](NOTICE.md). New fixtures should be synthetic, or come
with a documented source and a licence that allows redistribution.

## Pull requests

Keep each pull request to one purpose, say what you ran and what you did not,
and start it as a draft if it is not ready for review.
