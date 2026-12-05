"""The GitHub Action wrapper keeps the PASS=0, BLOCK=1, ERROR=2 contract."""

import importlib.util
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
_SPEC = importlib.util.spec_from_file_location("action_run", ROOT / "action/run.py")
action = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(action)


@pytest.mark.parametrize(
    "config, expected",
    [("geoimpact-pass.yml", ("PASS", 0)), ("geoimpact.yml", ("BLOCK", 1))],
)
def test_completed_analysis(tmp_path, config, expected):
    assert action.run(str(ROOT / "tests/fixtures" / config), str(tmp_path)) == expected
    assert all((tmp_path / name).is_file() for name in action.ARTIFACTS)


def test_missing_config_is_error_and_stale_report_is_ignored(tmp_path):
    stale = tmp_path / "report.json"
    stale.write_text('{"verdict": "PASS"}', encoding="utf-8")
    assert action.run(str(tmp_path / "missing.yml"), str(tmp_path)) == ("ERROR", 2)
    assert stale.read_text(encoding="utf-8") == '{"verdict": "PASS"}'


def test_crash_with_exit_one_is_not_reported_as_block(tmp_path, monkeypatch):
    monkeypatch.setattr(
        action.subprocess, "run",
        lambda *args, **kwargs: subprocess.CompletedProcess(args, 1),
    )
    assert action.run("unused.yml", str(tmp_path)) == ("ERROR", 2)


def test_multiline_output_directory_cannot_inject_step_outputs(tmp_path, monkeypatch):
    outputs = tmp_path / "outputs"
    monkeypatch.setenv("GEOIMPACT_CONFIG", "unused.yml")
    monkeypatch.setenv("GEOIMPACT_OUT", "x\nverdict=PASS")
    monkeypatch.setenv("GITHUB_OUTPUT", str(outputs))
    assert action.main() == 2
    assert outputs.read_text(encoding="utf-8") == (
        "verdict=ERROR\nexit-code=2\nreport-directory=\n"
    )
