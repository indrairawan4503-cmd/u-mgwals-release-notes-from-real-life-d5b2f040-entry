#!/usr/bin/env python3
"""Release Notes From Real Life — variant A (alarm snooze habit).

Writes one brutally honest changelog line to /output/entry.txt.
Python 3 stdlib only, no network, no secrets. Deterministic.
"""

import os

ENTRY = (
    "v2.4.1: snooze cap raised 3 to 9 after 7 snoozes in 63 minutes "
    "before 07:12; alarm reclassifies 06:30 as 'aspirational'. "
    "BUG-4821 closed: user is the bug."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
