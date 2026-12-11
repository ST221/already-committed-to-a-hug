"""Writes one error message for an everyday human problem to entry.txt.

The problem is the goodbye that does not end: both people then walk the same
way. The code is a connection error, so it names the problem before the sentence does.
"""

import os
from pathlib import Path

MAX_CHARS = 180
MAX_WORDS = 25

CODE = "ERR_CONNECTION_STILL_OPEN"
SENTENCE = "Goodbye sent successfully, but both users are now walking in the same direction."


def message() -> str:
    """Joins code and sentence, refusing anything the contest would not accept."""
    line = f"{CODE}: {SENTENCE}"
    if len(line) > MAX_CHARS or len(line.split()) > MAX_WORDS:
        raise SystemExit(f"too long: {len(line)} characters, {len(line.split())} words")
    if SENTENCE.count(".") != 1 or not SENTENCE.endswith("."):
        raise SystemExit("the message must be one sentence")
    return line


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(message(), encoding="utf-8")


if __name__ == "__main__":
    main()
