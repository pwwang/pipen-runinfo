# Property tests for pipen-runinfo

These tests encode general invariants restored by historical bug fixes:
language-path resolution and plugin None-tolerance, Python session-code
injection (future imports, docstrings, indentation, sys.modules snapshots,
version propagation), R session guards/error handling, and example naming.

Run from the repository root:

    /home/pwwang/github/pipen-runinfo/.venv/bin/python -m pytest tests/property -p no:cacheprovider -o addopts="" -q

Hypothesis tests use `@settings(max_examples=50, deadline=None, database=None)`;
runs are offline, deterministic, order-independent, and sleep/network free.
See `mapping.json` and `MAPPING.md` for the commit-to-test mapping.
