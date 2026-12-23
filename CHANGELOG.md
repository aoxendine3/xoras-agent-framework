# Changelog

## 2.4.5 (unreleased)

### Fixed
- **Packaging:** the 2.4.4 wheel installed the repository's `tests/` and `examples/` folders into
  site-packages as top-level packages named `tests` and `examples`, and also shipped the copies
  under `xoras/tests/`. Installing it could overwrite another project's `tests` package. Wheels
  and sdists now contain only the `xoras` package.

### Changed
- License metadata uses the SPDX expression `MIT` with `license-files` (PEP 639); the build
  requires setuptools 77 or later.
- Classifiers name the Python versions CI tests (3.10, 3.11, 3.12) and mark the package OS
  independent.
- Project links list the repository, issue tracker and this changelog first.
- The README title no longer carries a version number, so it can't fall behind a release.
- The PyPI summary says plainly what the package does, and the keywords include the terms people
  search for (`ai-agents`, `llm`, `agent-security`, `audit-trail`, `code-scanning`).
- The README opens with a one-minute example, says the code examples run as written, and states
  that the benchmark figures come from the native MTPO engine, not the pure-Python reference
  `HexCellRing` in this package. The two throughput figures it quoted are now both labelled with
  their workloads.
- The README banner is a new image of the XORAS Sentry gate: unsafe calls stopped, safe code passing into signed receipts. The two earlier
  AI-generated images, whose text was garbled, are kept in `docs/assets/legacy/`.
- The performance badges moved from the top of the README to the benchmarks section.
- The compliance wording no longer says the package issues audit certificates. A new section says
  plainly that XORAS is not certified, and that SOC 2 and ISO 27001 are the standards we test against.
- Development status is Beta, not Production/Stable.
- `logs/xoras_agent_traces.jsonl` is no longer tracked: the runtime and the test suite write to it,
  so every test run left the repository modified.

### Added
- `scripts/check_dist.py`: checks built wheels and sdists, and fails if they install anything
  besides `xoras`, ship the in-package test copies, or carry metadata that disagrees with
  `pyproject.toml`. CI runs it after every build, and the PyPI workflow runs it before
  publishing. `tests/test_check_dist.py` covers it, including the exact 2.4.4 fault.
