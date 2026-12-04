# GeoImpact CI v1.2.1 — release candidate record

Status: **candidate, not released**. No tag, GitHub release, PyPI upload or DOI
exists for 1.2.1.

## Why

The 1.2.0 source distribution carries test modules without their fixtures. The
published 1.2.0 files stay unchanged; the correction needs a new version before
the first PyPI publication.

## Canonical hashes

Compared on macOS arm64, Python 3.12, by running tag `v1.2.0` and this
candidate on the same inputs. In `report.json` and `report.md` the only changed
line is the recorded GeoImpact CI version. Linux, Windows and macOS CI must
confirm these values before release.

| Case | report.json | report.md | relationship GeoJSON (unchanged) |
|---|---|---|---|
| Synthetic | `7cfba79c55d75b8bde86fff891c02be9b4c93c3b5c0a2d7f9d96bfe09fd944f9` | `7ee663a64416bc68f32f74171d00b639bc38fbfa4d818c331b36c44fae7c6826` | `a3557416a5a6f7c6eb5c3fa5d4b14a48864249f208981138e6d21bc542318978` |
| Madrid | `c5e32cf2323daa5e0d915eef57258e9eee0bb2047f3368cd16ca6f6d8a3bbf93` | `22e13b58b2c4ccef18d4550abaa9fefbaff53156fb12567b2d8eb2ae976f7719` | `0689f0983441f4c3c745690c9f7bf409347862f93d94754a2ef15826c49e6bcf` |
| Sierra | `9ddfdde3ea0a2f85d59bbde93c6964a64b38c90a20fe1a35a3a375ea994246ad` | `e95171670f8c32b8c792bb49433d8db2ac7d4c8510c870ef5912c48a4b9d8acf` | `a55b431e78049bb7fdc7330ffdf2c9f8e87712545ebba199445408d48694225a` |

The 1.2.0 values remain recorded in the [1.2.0 release record](RELEASE_V1_2_0.md).

## Release steps (each needs owner approval)

1. Merge this change only when ready to release.
2. Create tag and GitHub release `v1.2.1`.
3. Configure the `pypi` environment and Trusted Publisher, then run the publish
   workflow ([PyPI notes](PYPI_PUBLISHING.md)).
4. Archive on Zenodo and add the new version DOI to `CITATION.cff` and the
   README; set `date-released`.
5. Update the README install instructions to `v1.2.1`.
