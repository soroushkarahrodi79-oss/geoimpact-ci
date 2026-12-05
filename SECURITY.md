# Security policy

## Supported versions

Only the latest release (currently 1.2.x) is considered for security fixes.

## Reporting a vulnerability

Do not put vulnerability details in a public issue.

If the repository's **Security** tab offers **Report a vulnerability**, use it.
If it does not, open an issue that only asks the maintainer for a private
channel, without technical details.

Include the version, operating system, steps to reproduce and the impact you
observed. This project is maintained by one person on a best-effort basis; no
response time is guaranteed.

## Scope

GeoImpact CI is a local command-line tool. It reads the YAML configuration and
GeoJSON files you point it to, including absolute paths named in the
configuration, and writes reports to the directory you choose. Review
configurations from untrusted sources before running them, especially in CI.
It is not designed to sandbox untrusted input.
