"""Writes one error message for an everyday human problem to entry.txt.

The problem is the greeting where one person offers a hand and the other is
already hugging. A failed handshake is what a real client would report.
"""

import os
from pathlib import Path

MAX_CHARS = 180
MAX_WORDS = 25

CODE = "ERR_SSL_HANDSHAKE_FAILED"
SENTENCE = "Client extended a hand, but the server had already committed to a hug."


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
