# SPDX-FileCopyrightText: Copyright (c) 2026, Jared W. Cook
# SPDX-License-Identifier: GPL-3.0-or-later
"""Exercise the shared Python release boundary without registry access."""

import importlib
import json
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path
from typing import Any

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
planner: Any = importlib.import_module("release_plan")
preparer: Any = importlib.import_module("release_prepare")
builder: Any = importlib.import_module("build_candidate")

CURRENT = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]["version"]
VERSION_FILES = (
    "pyproject.toml",
    "Makefile",
    "docs/cookiecutter_input.json",
    "docs/jekyll/Makefile",
    "docs/jekyll/_config.yml",
    "docs/sphinx/conf.py",
)


def git(root: Path, *args: str) -> str:
    return subprocess.check_output(["git", "-C", str(root), *args], text=True).strip()


@pytest.fixture
def repository(tmp_path: Path) -> tuple[Path, str]:
    root = tmp_path / "fixture"
    root.mkdir()
    git(root, "init", "-b", "feat-001")
    git(root, "config", "user.name", "Synthetic Test")
    git(root, "config", "user.email", "test@example.invalid")
    for name in (*VERSION_FILES, "release-policy.json"):
        target = root / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / name, target)
    git(root, "add", "-A")
    git(root, "commit", "-m", "chore: synthetic published baseline")
    return root, git(root, "rev-parse", "HEAD")


def test_prepare_all_versions(repository: tuple[Path, str], tmp_path: Path) -> None:
    root, base = repository
    git(root, "commit", "--allow-empty", "-m", "fix: synthetic package fix")
    head = git(root, "rev-parse", "HEAD")
    out = tmp_path / "prepared"
    plan = preparer.prepare(root, base, CURRENT, CURRENT, out)
    assert plan["version_change_required"]
    assert git(root, "rev-parse", "HEAD") == head
    assert not git(root, "status", "--porcelain")
    assert not git(root, "tag", "--list")
    git(root, "apply", str(out / "version.patch"))
    assert set(git(root, "diff", "--name-only").splitlines()) == set(VERSION_FILES)
    assert json.loads((out / "plan.json").read_text()) == plan
    assert (
        f'release = "{plan["proposed_version"]}"'
        in (root / "docs/sphinx/conf.py").read_text()
    )
    assert 'version: "9.1.6"' in (root / "docs/jekyll/_config.yml").read_text()


def test_reject_existing_output(repository: tuple[Path, str], tmp_path: Path) -> None:
    root, head = repository
    out = tmp_path / "existing"
    out.mkdir()
    with pytest.raises(ValueError, match="new directory outside"):
        builder.build_candidate(root, head, CURRENT, out)


def test_reject_internal_output(repository: tuple[Path, str]) -> None:
    root, head = repository
    with pytest.raises(ValueError, match="new directory outside"):
        builder.build_candidate(root, head, CURRENT, root / "dist")


def test_reject_dirty_source(repository: tuple[Path, str], tmp_path: Path) -> None:
    root, head = repository
    (root / "untracked.txt").write_text("not part of the approved source")
    out = tmp_path / "candidate"
    with pytest.raises(ValueError, match="clean checkout"):
        builder.build_candidate(root, head, CURRENT, out)
    assert not out.exists()


def test_reject_stale_target(repository: tuple[Path, str], tmp_path: Path) -> None:
    root, head = repository
    git(root, "commit", "--allow-empty", "-m", "fix: synthetic change")
    with pytest.raises(ValueError, match="does not match target"):
        builder.build_candidate(root, head, CURRENT, tmp_path / "candidate")


def test_reject_version_drift(repository: tuple[Path, str], tmp_path: Path) -> None:
    root, head = repository
    out = tmp_path / "candidate"
    with pytest.raises(ValueError, match="Version mismatch"):
        builder.build_candidate(root, head, "9.9.9", out)
    assert not out.exists()


def test_legacy_mutation_targets_fail_closed() -> None:
    for target in ("publish", "publish-test", "git-release", "bump-version-patch"):
        result = subprocess.run(
            ["make", target], cwd=ROOT, capture_output=True, text=True, check=False
        )
        assert result.returncode != 0
        assert "Direct publication and version changes are disabled" in result.stdout
