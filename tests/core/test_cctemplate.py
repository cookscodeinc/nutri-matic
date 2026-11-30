# SPDX-FileCopyrightText: Jared W. Cook
# SPDX-License-Identifier: GPL-3.0-or-later

"""Validate explicit template license metadata."""

from pathlib import Path

from nutrimatic.models.cctemplate import CCTemplate


def test_template_license_not_inferred() -> None:
    assert CCTemplate(name="example", path=Path("example")).license is None


def test_explicit_template_license_preserved() -> None:
    template = CCTemplate(
        name="example", path=Path("example"), license="AGPL-3.0-or-later"
    )
    assert template.license == "AGPL-3.0-or-later"
