"""Writes one error message for an everyday human problem to entry.txt.

The problem is the goodbye that does not end: both people say it, then set off
the same way. HTTP 409 Conflict is the status a server sends when two requests
collide, which is exactly what has happened on the pavement.
"""

import os
from pathlib import Path

MAX_CHARS = 180
MAX_WORDS = 25

CODE = "Error 409 Conflict"
SENTENCE = "Goodbye acknowledged by both parties, who are now walking in the same direction."


def message() -> str:
    """Joins code and sentence, refusing anything over the contest's limits."""
    line = f"{CODE}: {SENTENCE}"
    words = len(line.split())
    if len(line) > MAX_CHARS or words > MAX_WORDS:
        raise SystemExit(f"too long: {len(line)} characters, {words} words")
    if SENTENCE.count(".") != 1 or not SENTENCE.endswith("."):
        raise SystemExit("the message must be one sentence")
    return line


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(message(), encoding="utf-8")


if __name__ == "__main__":
    main()
