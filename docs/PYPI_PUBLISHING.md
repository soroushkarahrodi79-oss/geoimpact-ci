# PyPI publication readiness

Status: **1.2.1 published** on 2026-12-05
([project page](https://pypi.org/project/geoimpact-ci/1.2.1/)), through the
Trusted Publishing workflow. SHA-256 reported by PyPI:

| File | SHA-256 |
|---|---|
| `geoimpact_ci-1.2.1-py3-none-any.whl` | `f2a8369838f8857306df9e9ca3034529736ed4409b0d5a2acb412c43459b04e0` |
| `geoimpact_ci-1.2.1.tar.gz` | `3fe94b9f61b798417cd76382210cf96166a065358afaceee6aa504d1f47a727b` |

The rest of this page is the preparation record of 2026-12-04, before
publication.

## Distribution audit

Published files for 1.2.0 (as archived on Zenodo):

| Item | Finding |
|---|---|
| Wheel | `geoimpact` modules, metadata and `LICENSE` only. |
| Source distribution | Also contains `tests/*.py` without fixtures or `scripts/`; test collection fails from the archive. |
| Third-party data | No file under `research/` in either distribution. |
| License | MIT, declared as an SPDX expression, `LICENSE` included. |

`MANIFEST.in` now leaves `tests/` out of future source distributions. The
published 1.2.0 files are not changed.

## Python versions

| Version | Where it is tested |
|---|---|
| 3.11 | CI, Linux |
| 3.12 | Local macOS arm64 run on 2026-12-04; **not in CI** |
| 3.13 | CI, macOS |
| 3.14 | CI, Windows |

Each version is tested on one operating system only.

## Name

`https://pypi.org/pypi/geoimpact-ci/json` and the TestPyPI equivalent returned
404. This does not guarantee that PyPI will accept the name, and a pending
publisher does not reserve it.

## Version decision

The first PyPI publication will be **1.2.1**, not the archived 1.2.0, so that the
published source distribution is complete and matches a build of its tag. See
the [1.2.1 release record](RELEASE_V1_2_1.md).

## Before the first publication (owner actions)

1. **Choose the version.** `main` now differs from the 1.2.0 release in its
   packaging (and in documentation), so a build from `main` must not be
   published as 1.2.0. Either:
   - upload the exact archived 1.2.0 wheel and source distribution by hand
     (they match the tag, but include the incomplete test suite), or
   - prepare 1.2.1 as a new release. Report V5 records the package version, so
     canonical report hashes will change and must be re-qualified and recorded,
     as was done for 1.2.0.
2. Create a GitHub environment named `pypi` with required reviewer approval.
3. On PyPI, add a pending Trusted Publisher: project `geoimpact-ci`, owner
   `soroushkarahrodi79-oss`, repository `geoimpact-ci`, workflow
   `publish-pypi.yml`, environment `pypi`.
4. Run the **Publish to PyPI** workflow manually with the new tag.

The workflow refuses `v1.2.0`: rebuilding that tag would not reproduce the
archived bytes. A new version also needs `EXPECTED_VERSION` and the canonical
hashes in the verification scripts updated.

## Known limits of the package

- Runtime dependencies are pinned exactly, which supports reproducibility but
  can conflict with other packages. Install in a dedicated environment.
- The README uses relative links, which will not resolve on the PyPI project
  page.
