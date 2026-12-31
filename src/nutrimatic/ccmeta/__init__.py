# SPDX-FileCopyrightText: Jared W. Cook
# SPDX-License-Identifier: GPL-3.0-or-later

"""nutri-matic Package

© Jared W. Cook

See the LICENSE file for more details.

Author: Jared W. Cook
Description: Init ccmeta tools.
"""

from .parser import find_templates, load_teabag

__all__ = [
    "find_templates",
    "load_teabag",
]
