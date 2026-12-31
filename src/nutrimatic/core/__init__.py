# SPDX-FileCopyrightText: Jared W. Cook
# SPDX-License-Identifier: GPL-3.0-or-later

"""nutri-matic Package

© Jared W. Cook

See the LICENSE file for more details.

Author: Jared W. Cook
Description: Core Imports.
"""

from .bash import (
    clean,
    make,
    tree,
)
from .config import ensure_config
from .github import fetch_namespace
from .logger import setup_logging
from .utils import make_dirs

__all__ = [
    "clean",
    "ensure_config",
    "fetch_namespace",
    "make",
    "make_dirs",
    "setup_logging",
    "tree",
]
