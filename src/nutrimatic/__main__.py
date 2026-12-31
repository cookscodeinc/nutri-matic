# SPDX-FileCopyrightText: Jared W. Cook
# SPDX-License-Identifier: GPL-3.0-or-later

"""nutri-matic Package

© Jared W. Cook

See the LICENSE file for more details.

Author: Jared W. Cook
Description: Entry point for running nutrimatic via `python -m nutrimatic`.
"""

from nutrimatic.cli.main import app


def main() -> None:
    app()


if __name__ == "__main__":
    main()
