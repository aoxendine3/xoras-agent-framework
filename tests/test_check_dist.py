"""Tests for scripts/check_dist.py: the release checker must reject the
packaging fault shipped in 2.4.4 (top-level `tests`/`examples` packages)."""

import importlib.util
import io
import tarfile
import zipfile
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("check_dist", ROOT / "scripts" / "check_dist.py")
check_dist = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(check_dist)

VERSION = check_dist._project_version()
DIST_INFO = f"xoras_agent_framework-{VERSION}.dist-info"


def _metadata(version=VERSION, license_expr="MIT"):
    lines = ["Metadata-Version: 2.4", "Name: xoras-agent-framework", f"Version: {version}"]
    if license_expr:
        lines.append(f"License-Expression: {license_expr}")
    return "\n".join(lines) + "\n"


def _wheel(tmp_path, files, version=VERSION, license_expr="MIT", top_level="xoras"):
    path = tmp_path / f"xoras_agent_framework-{VERSION}-py3-none-any.whl"
    with zipfile.ZipFile(path, "w") as wheel:
        for name in files:
            wheel.writestr(name, "")
        wheel.writestr(f"{DIST_INFO}/METADATA", _metadata(version, license_expr))
        if top_level is not None:
            wheel.writestr(f"{DIST_INFO}/top_level.txt", top_level + "\n")
    return path


def _sdist(tmp_path, files):
    path = tmp_path / f"xoras_agent_framework-{VERSION}.tar.gz"
    with tarfile.open(path, "w:gz") as sdist:
        for name in files:
            info = tarfile.TarInfo(name)
            info.size = 0
            sdist.addfile(info, io.BytesIO(b""))
    return path


PREFIX = f"xoras_agent_framework-{VERSION}/"


def test_clean_wheel_and_sdist_pass(tmp_path):
    _wheel(tmp_path, ["xoras/__init__.py", "xoras/cli.py"])
    _sdist(tmp_path, [PREFIX + "pyproject.toml", PREFIX + "xoras/__init__.py", PREFIX + "tests/test_x.py"])
    assert check_dist.main(["check_dist", str(tmp_path)]) == 0


def test_the_2_4_4_fault_is_rejected(tmp_path):
    # 2.4.4 installed top-level `tests` and `examples` packages and shipped xoras/tests
    wheel = _wheel(
        tmp_path,
        ["xoras/__init__.py", "xoras/tests/test_runtime.py", "tests/test_runtime.py", "examples/01_basic_agent.py"],
        top_level="examples\ntests\nxoras",
    )
    problems = check_dist.check_wheel(wheel, VERSION)
    assert any("extra top-level entries ['examples', 'tests']" in p for p in problems)
    assert any("ships xoras/tests/" in p for p in problems)
    assert any("top_level.txt" in p for p in problems)


@pytest.mark.parametrize(
    "kwargs, expected",
    [
        ({"version": "0.0.1"}, "Version '0.0.1'"),
        ({"license_expr": None}, "License-Expression is None"),
        ({"license_expr": "GPL-3.0"}, "License-Expression is 'GPL-3.0'"),
    ],
)
def test_metadata_mismatches_are_rejected(tmp_path, kwargs, expected):
    wheel = _wheel(tmp_path, ["xoras/__init__.py"], **kwargs)
    assert any(expected in p for p in check_dist.check_wheel(wheel, VERSION))


def test_wheel_without_metadata_is_rejected(tmp_path):
    path = tmp_path / "bad.whl"
    with zipfile.ZipFile(path, "w") as wheel:
        wheel.writestr("xoras/__init__.py", "")
    assert any("no " in p and "METADATA" in p for p in check_dist.check_wheel(path, VERSION))


def test_wheel_without_top_level_txt_is_fine(tmp_path):
    wheel = _wheel(tmp_path, ["xoras/__init__.py"], top_level=None)
    assert check_dist.check_wheel(wheel, VERSION) == []


def test_sdist_faults_are_rejected(tmp_path):
    sdist = _sdist(tmp_path, ["elsewhere/file.py", PREFIX + "xoras/tests/test_x.py"])
    problems = check_dist.check_sdist(sdist, VERSION)
    assert any("entries outside" in p for p in problems)
    assert any("ships xoras/tests/" in p for p in problems)


def test_missing_distributions_fail(tmp_path, capsys):
    assert check_dist.main(["check_dist", str(tmp_path)]) == 1
    assert "no wheel or sdist" in capsys.readouterr().err


def test_problems_are_reported_and_fail(tmp_path, capsys):
    _wheel(tmp_path, ["xoras/__init__.py", "tests/test_x.py"])
    _sdist(tmp_path, [PREFIX + "pyproject.toml"])
    assert check_dist.main(["check_dist", str(tmp_path)]) == 1
    assert "extra top-level entries ['tests']" in capsys.readouterr().err


def test_project_version_matches_pyproject():
    text = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    assert f'version = "{VERSION}"' in text


def test_missing_version_is_an_error(tmp_path, monkeypatch):
    (tmp_path / "pyproject.toml").write_text("[project]\nname = 'x'\n", encoding="utf-8")
    monkeypatch.setattr(check_dist, "ROOT", tmp_path)
    with pytest.raises(SystemExit):
        check_dist._project_version()
