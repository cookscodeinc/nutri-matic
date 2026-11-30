# SPDX-FileCopyrightText: Jared W. Cook
# SPDX-License-Identifier: GPL-3.0-or-later

"""Validate timezone choices without import-time file modifications."""

import importlib
import json
from pathlib import Path

from pytest import MonkeyPatch

from nutrimatic.hooks.pre_gen_logic import timezones


def test_import_does_not_require_cookiecutter_file(
    tmp_path: Path, monkeypatch: MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    importlib.reload(timezones)
    assert not (tmp_path / "cookiecutter.json").exists()


def test_timezone_update_preserves_other_values(tmp_path: Path) -> None:
    config = tmp_path / "cookiecutter.json"
    config.write_text(json.dumps({"project_name": "example", "timezone": []}))
    timezones.update_timezone_choices(config)
    data = json.loads(config.read_text())
    assert data["project_name"] == "example"
    assert data["timezone"][0] == "America/Los_Angeles"
    assert data["timezone"] == timezones.all_timezones
