# SPDX-FileCopyrightText: Jared W. Cook
# SPDX-License-Identifier: GPL-3.0-or-later

"""Validate runtime metadata and legacy license handling."""

from importlib.metadata import PackageNotFoundError
from unittest.mock import patch

from nutrimatic.models.metadata import DEFAULT_METADATA, Metadata


def test_spdx_license_expression() -> None:
    with patch(
        "nutrimatic.models.metadata.metadata",
        return_value={
            "Version": "0.1.16",
            "License-Expression": "GPL-3.0-or-later",
            "License": "AGPL-3.0-or-later",
        },
    ):
        assert Metadata.from_package().license == "GPL-3.0-or-later"


def test_legacy_package_license() -> None:
    with patch(
        "nutrimatic.models.metadata.metadata",
        return_value={"License": "AGPL-3.0-or-later"},
    ):
        assert Metadata.from_package().license == "AGPL-3.0-or-later"


def test_missing_package_metadata() -> None:
    with patch(
        "nutrimatic.models.metadata.metadata",
        side_effect=PackageNotFoundError,
    ):
        assert Metadata.from_package().license == DEFAULT_METADATA.license
        assert DEFAULT_METADATA.license == "GPL-3.0-or-later"
