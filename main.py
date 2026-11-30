#!/usr/bin/env python3
"""The Monday Morning Commit Message — make.fun bounty entry.

Writes one funny single-sentence git commit message explaining why
production broke on Monday morning to /output/entry.txt.

Deterministic, standard library only, no network access.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"

# The joke, assembled from its parts so the line stays readable in one
# place and easy to tune: a classic "fix: revert ..." commit prefix, the
# culprit (Friday's deploy), and the reversal — it only passed CI because
# the test database was on holiday too, so the break waited until Monday
# morning, when real traffic finally showed up.
PREFIX = "fix: revert Friday's deploy, which passed CI only because"
PUNCHLINE = "the test database was on holiday too"


def build_message() -> str:
    """Compose the single-sentence commit message."""
    return f"{PREFIX} {PUNCHLINE}"


def validate(message: str) -> None:
    """Enforce the gate: 1-200 UTF-8 chars, not only whitespace,
    exactly one sentence."""
    if not message or not message.strip():
        raise ValueError("message is empty")
    if len(message.encode("utf-8")) > 200:
        raise ValueError(f"message is {len(message.encode('utf-8'))} bytes, over 200")
    if message.strip() != message:
        raise ValueError("message has leading or trailing whitespace")
    if message.count(".") > 1 or message.rstrip(".").count("."):
        raise ValueError("message must be a single sentence")
    if "\n" in message or "\r" in message:
        raise ValueError("message must be a single line")


def main() -> int:
    """Build, validate and write the commit message."""
    message = build_message()
    validate(message)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(message)
    print(f"Wrote {len(message.encode('utf-8'))} bytes to {OUTPUT_PATH}")
    print(message)
    return 0


if __name__ == "__main__":
    sys.exit(main())
