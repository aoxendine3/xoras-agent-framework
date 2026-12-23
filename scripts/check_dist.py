"""Check built distributions before they are published.

Usage: python scripts/check_dist.py dist/

Exits 1 if a wheel would install anything besides the `xoras` package, if a
wheel or sdist ships the in-package test copies, or if the metadata does not
match pyproject.toml. Run it after `python -m build`.
"""

from __future__ import annotations

import re
import sys
import tarfile
import zipfile
from email.parser import Parser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ALLOWED_TOP_LEVEL = {"xoras"}


def _project_version() -> str:
    text = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    match = re.search(r'^version\s*=\s*"([^"]+)"', text, re.MULTILINE)
    if not match:
        raise SystemExit("pyproject.toml has no version")
    return match.group(1)


def check_wheel(path: Path, version: str) -> list[str]:
    problems: list[str] = []
    with zipfile.ZipFile(path) as wheel:
        names = wheel.namelist()
        dist_info = f"xoras_agent_framework-{version}.dist-info"
        tops = {name.split("/")[0] for name in names} - {dist_info}
        extra = tops - ALLOWED_TOP_LEVEL
        if extra:
            problems.append(f"{path.name}: installs extra top-level entries {sorted(extra)}")
        if any(name.startswith("xoras/tests/") for name in names):
            problems.append(f"{path.name}: ships xoras/tests/")
        try:
            meta = Parser().parsestr(wheel.read(f"{dist_info}/METADATA").decode("utf-8"))
        except KeyError:
            return problems + [f"{path.name}: no {dist_info}/METADATA"]
        if meta.get("Version") != version:
            problems.append(f"{path.name}: Version {meta.get('Version')!r} != {version!r}")
        if meta.get("License-Expression") != "MIT":
            problems.append(f"{path.name}: License-Expression is {meta.get('License-Expression')!r}")
        try:
            top_level = wheel.read(f"{dist_info}/top_level.txt").decode("utf-8").split()
        except KeyError:
            top_level = []
        if set(top_level) - ALLOWED_TOP_LEVEL:
            problems.append(f"{path.name}: top_level.txt lists {sorted(top_level)}")
    return problems


def check_sdist(path: Path, version: str) -> list[str]:
    problems: list[str] = []
    prefix = f"xoras_agent_framework-{version}/"
    with tarfile.open(path) as sdist:
        names = sdist.getnames()
    if any(not name.startswith(prefix.rstrip("/")) for name in names):
        problems.append(f"{path.name}: entries outside {prefix}")
    if any(name.startswith(prefix + "xoras/tests/") for name in names):
        problems.append(f"{path.name}: ships xoras/tests/")
    return problems


def main(argv: list[str]) -> int:
    dist = Path(argv[1]) if len(argv) > 1 else ROOT / "dist"
    version = _project_version()
    wheels = sorted(dist.glob(f"xoras_agent_framework-{version}-*.whl"))
    sdists = sorted(dist.glob(f"xoras_agent_framework-{version}.tar.gz"))
    if not wheels or not sdists:
        print(f"check_dist: no wheel or sdist for {version} in {dist}", file=sys.stderr)
        return 1
    problems = [p for w in wheels for p in check_wheel(w, version)]
    problems += [p for s in sdists for p in check_sdist(s, version)]
    for problem in problems:
        print(f"check_dist: {problem}", file=sys.stderr)
    if not problems:
        print(f"check_dist: {len(wheels)} wheel(s), {len(sdists)} sdist(s) for {version}: OK")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
