"""Run the installed GeoImpact CLI and report its outcome to GitHub Actions.

Exit codes follow the CLI contract: PASS=0, BLOCK=1, ERROR=2. The CLI is run
into a fresh directory, so a report left over from an earlier run is never read
as the current result, and a crash is reported as ERROR rather than BLOCK.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ARTIFACTS = ("report.json", "report.md", "relationship-regressions.geojson")
EXPECTED_EXIT = {"PASS": 0, "BLOCK": 1}


def run(config: str, out: str) -> tuple[str, int]:
    with tempfile.TemporaryDirectory() as temporary:
        fresh = Path(temporary) / "out"
        completed = subprocess.run(
            [sys.executable, "-I", "-m", "geoimpact.cli", "analyze",
             "--config", config, "--out", str(fresh)],
            check=False,
        )
        try:
            verdict = json.loads((fresh / "report.json").read_bytes())["verdict"]
        except (OSError, ValueError, KeyError, TypeError):
            return "ERROR", 2
        if verdict not in EXPECTED_EXIT or completed.returncode != EXPECTED_EXIT[verdict]:
            return "ERROR", 2
        destination = Path(out)
        destination.mkdir(parents=True, exist_ok=True)
        for name in ARTIFACTS:
            shutil.copyfile(fresh / name, destination / name)
        return verdict, completed.returncode


def main() -> int:
    config = os.environ["GEOIMPACT_CONFIG"]
    out = os.environ["GEOIMPACT_OUT"]
    try:
        # A line break would let the value write extra step outputs.
        if "\n" in out or "\r" in out:
            raise ValueError("'out' must be a single line")
        verdict, code = run(config, out)
    except (OSError, ValueError) as error:
        print(f"GeoImpact action error: {error}", file=sys.stderr)
        verdict, code = "ERROR", 2
    outputs = os.environ.get("GITHUB_OUTPUT")
    if outputs:
        with open(outputs, "a", encoding="utf-8") as stream:
            stream.write(f"verdict={verdict}\nexit-code={code}\n")
            stream.write(f"report-directory={'' if verdict == 'ERROR' else out}\n")
    print(f"GeoImpact outcome: {verdict} (exit {code})")
    return code


if __name__ == "__main__":
    raise SystemExit(main())
