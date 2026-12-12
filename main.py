#!/usr/bin/env python3
"""Demotion ledger for one restart, written to /output/entry.txt.

Each proof of identity lowers the narrator's status instead of
raising it, until even the reflection demands references.
"""

import os

STATUS_LADDER = [
    "Owner at restart",
    "suspect at login",
    "evidence in my pocket",
    "accomplice at approval",
    "confession in six digits",
    "mugshot for the camera",
]
PUNCH = "my reflection asked for references"


def compose_line() -> str:
    beats = ", ".join(STATUS_LADDER)
    return f"{beats}—and {PUNCH}."


def main() -> None:
    target = "/output/entry.txt"
    os.makedirs(os.path.dirname(target), exist_ok=True)
    data = (compose_line() + "\n").encode("utf-8")
    handle = os.open(target, os.O_CREAT | os.O_TRUNC | os.O_WRONLY, 0o644)
    try:
        offset = 0
        while offset < len(data):
            offset += os.write(handle, data[offset:])
    finally:
        os.close(handle)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
