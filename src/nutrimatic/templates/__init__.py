# SPDX-FileCopyrightText: Jared W. Cook
# SPDX-License-Identifier: GPL-3.0-or-later

"""nutri-matic Package

© Jared W. Cook

See the LICENSE file for more details.

Author: Jared W. Cook
"""

from .cc_templates import generate_makefile, generate_readme

__all__ = [
    "generate_makefile",
    "generate_readme",
]
