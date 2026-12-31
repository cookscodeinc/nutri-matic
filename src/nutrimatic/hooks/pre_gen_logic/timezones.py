# SPDX-FileCopyrightText: Jared W. Cook
# SPDX-License-Identifier: GPL-3.0-or-later

"""nutri-matic Package

© Jared W. Cook

See the LICENSE file for more details.

Author: Jared W. Cook
"""

import json
import zoneinfo
from pathlib import Path

# 1. Filter and Sort the zones (using the previous filter logic)
filtered_zones = [
    tz
    for tz in zoneinfo.available_timezones()
    if "/" in tz and not tz.startswith(("Etc/", "SystemV/", "US/"))
]

all_timezones = sorted(filtered_zones)

# 2. Reorder the list to prioritize "America/Los_Angeles"
preferred_zone = "America/Los_Angeles"

if preferred_zone in all_timezones:
    # Remove it from its sorted place
    all_timezones.remove(preferred_zone)
    # Insert it at the very beginning (index 0)
    all_timezones.insert(0, preferred_zone)


def update_timezone_choices(config_path: Path = Path("cookiecutter.json")) -> None:
    """Update the timezone choices in the supplied Cookiecutter configuration."""
    data = json.loads(config_path.read_text())
    data["timezone"] = all_timezones
    config_path.write_text(json.dumps(data, indent=4))


if __name__ == "__main__":
    update_timezone_choices()
