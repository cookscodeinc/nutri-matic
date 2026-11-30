# SPDX-FileCopyrightText: Jared W. Cook
# SPDX-License-Identifier: GPL-3.0-or-later

"""nutri-matic Package

© Jared W. Cook

See the LICENSE file for more details.

Author: Jared W. Cook
"""

from .docs import add_docs
from .extract import extract
from .list import list_namespace
from .run import run

__all__ = [
    "add_docs",
    "extract",
    "list_namespace",
    "run",
]
