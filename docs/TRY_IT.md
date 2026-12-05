# Try GeoImpact CI in about 20 minutes

For researchers and developers who have not worked on this project. You do not
need to contact anyone first. The time is an estimate that nobody outside the
project has confirmed yet, so please report your own.

This is an informal trial. It is **not** a session of the registered
[external validation protocol](EXTERNAL_VALIDATION_V1_PROTOCOL.md), which stays
tied to v1.2.0 and does not count these reports.

All example data is synthetic.

## 1. Install

You need Git and Python 3.11 or later (`python3 --version`; on Windows,
`python --version`).

```text
git clone https://github.com/soroushkarahrodi79-oss/geoimpact-ci.git
cd geoimpact-ci/examples/quickstart
python3 -m venv .venv
source .venv/bin/activate        # PowerShell: .venv\Scripts\Activate.ps1
python -m pip install geoimpact-ci==1.2.1
```

## 2. Run both cases

```text
geoimpact analyze --config pass.yml --out out-pass
geoimpact analyze --config block.yml --out out-block
```

The first should end with exit code 0, the second with 1. Print the last exit
code with `echo $?` (PowerShell: `$LASTEXITCODE`).

## 3. Interpret

Open `out-block/report.md` and, before reading further, answer for yourself:

1. Which feature lost which relationship?
2. Why did the run BLOCK?
3. Does BLOCK mean the data are wrong?

Answers: `clinic` is no longer within `zone-a`. One regression was observed and
the configured threshold is 0. No: BLOCK only says that the declared policy was
exceeded, and PASS does not certify the data either. Exit code 2 means the
analysis did not run (for example, a wrong path), so there is no verdict.

## 4. Run it on pull requests (optional)

In a test repository of your own, copy the files of `examples/quickstart` to the
root, and `github-workflow.yml` to `.github/workflows/geoimpact.yml`. Replace
`<full-commit-sha>` with the full SHA of the
[latest commit on `main`](https://github.com/soroushkarahrodi79-oss/geoimpact-ci/commits/main),
set `config: block.yml`, and open a pull request. The job should fail with the
verdict BLOCK and keep the reports as an artifact. Details:
[GitHub Action](GITHUB_ACTION.md).

## 5. Tell us what happened

Open a
[trial report](https://github.com/soroushkarahrodi79-oss/geoimpact-ci/issues/new?template=trial-report.yml).
Difficulties, abandoned attempts and "this does not fit my case" are as useful
as success. Issues are public: leave out personal, confidential or restricted
data.
