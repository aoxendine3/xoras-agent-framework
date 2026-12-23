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

### Added
- `scripts/check_dist.py`: checks built wheels and sdists, and fails if they install anything
  besides `xoras`, ship the in-package test copies, or carry metadata that disagrees with
  `pyproject.toml`. CI runs it after every build, and the PyPI workflow runs it before
  publishing. `tests/test_check_dist.py` covers it, including the exact 2.4.4 fault.
