#!/usr/bin/env python3
"""session-d10: the expired-session notice, rewritten to hurt.

Writes exactly one line (at most 199 characters) to /output/entry.txt:
the 'your session has expired, please log in again' notice, made as
funny and as painful as possible.
"""

import os

LINE = (
    "Your session has expired \u2014 please log in again. "
    "After three hours together, your unsaved work has already "
    "moved on, met someone new, and forgotten your name."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
