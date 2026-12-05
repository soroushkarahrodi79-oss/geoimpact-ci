# Synthetic quick start

One invented zone and two invented points. Nothing here describes a real place.

| Configuration | Change | Expected |
|---|---|---|
| `pass.yml` | the zone grows eastwards; both points stay inside | PASS, exit 0 |
| `block.yml` | the zone shrinks; `clinic` falls outside | BLOCK, exit 1 |

With GeoImpact CI installed (`python -m pip install geoimpact-ci==1.2.1`), run
from this directory:

```text
geoimpact analyze --config pass.yml --out out-pass
geoimpact analyze --config block.yml --out out-block
```

Read `out-block/report.md`: the line under "Relationship regressions" names the
point that lost its zone.

To run the same check on pull requests, see
[`github-workflow.yml`](github-workflow.yml). With these files at the root of a
repository, set `config: block.yml` to see a BLOCK.
