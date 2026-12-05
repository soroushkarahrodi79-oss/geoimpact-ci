# Zenodo record verification: GeoImpact CI 1.2.0

Checked on 2026-12-04 against tag `v1.2.0`
(commit `45237d7caaea2aa4b81359e46f1623918645078c`). Nothing in the release or
the Zenodo record was modified.

## Record

| Field | Value |
|---|---|
| Record | <https://zenodo.org/records/24748092> |
| Version DOI | `10.5281/zenodo.24748092` |
| Concept DOI | `10.5281/zenodo.24748091` (resolved to record 24748092 on the check date) |
| Version / publication date | 1.2.0 / 2026-10-06 |
| Record created | 2026-12-02 |
| Title | GeoImpact CI: deterministic spatial change evidence for GeoJSON |
| Author | Karahrodi, Soroush, ORCID 0009-0003-8495-4601 |
| License | MIT |

## Files

`SHA256SUMS` matched the other four downloaded files. Sizes and MD5 values
matched the Zenodo record metadata.

| File | SHA-256 |
|---|---|
| `geoimpact_ci-1.2.0-py3-none-any.whl` | `3d4ed2a3126a5a1723ff39545c2a4b8554cfeb0f3d33033e0917a97c8a6334cb` |
| `geoimpact_ci-1.2.0.tar.gz` | `8103d5539fe306f613adc7a652f110ec14716fc3c981bd525ff1484602128e49` |
| `GeoImpact_CI_1.2.0_reproduction.zip` | `4e00ed77524aba48a0936dda2c9e46f055dcf4646a727b376ce8c9e6900d02e7` |
| `CITATION.cff` | `79daced89fcecdad498958efa4e40e5038f20635697a27649ca137770cff59b0` |
| `SHA256SUMS` | `ddff39250ebb24ada7baf034732c9df18222f071c1ffde1b9f08e3350e0667c3` |

## Correspondence with the tag

- Wheel: all Python modules and `LICENSE` are byte-identical to the tag. The
  remaining members are packaging metadata. The embedded long description
  matches the tag's README.
- Source distribution: every file that exists in the tag is byte-identical. The
  rest is generated packaging metadata.
- Reproduction archive: `CITATION.cff`, `LICENSE`, `NOTICE.md` and the synthetic
  example files are byte-identical to the tag (examples map to `tests/fixtures/`).
  `README_PUBLICATION.md` was written for the deposit.
- Installing the wheel and running the archived example returned exit 1 (BLOCK)
  and 0 (PASS). The BLOCK outputs matched the canonical v1.2.0 hashes. Checked on
  macOS arm64 with Python 3.12 only.
- No file under `research/` is in the wheel, source distribution or archive.

## Known discrepancies (left unchanged)

- `README_PUBLICATION.md` and the `CITATION.cff` inside the reproduction archive
  predate the DOI: the first says no DOI has been minted and the second has no
  DOI or ORCID. The record-level `CITATION.cff` has the ORCID and commit but no
  DOI field.
- The wheel and source distribution were built for the deposit; they are not
  GitHub release assets.
- The source distribution contains test modules without their fixtures and
  scripts, so its test suite cannot run from the archive. Runtime use is not
  affected.

Correcting any of these in published files requires a new version.
