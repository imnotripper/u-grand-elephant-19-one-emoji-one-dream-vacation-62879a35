#!/usr/bin/env python3
"""One Emoji, One Dream Vacation.

Writes exactly one emoji — Mount Fuji at dawn — to
/output/entry.txt. Deterministic, stdlib only, no network, no clock,
no randomness: the same fixed emoji on every run.

The emoji was picked from a scored pool of 10 candidates (see
selection.md) against the judge's brief: a travel editor picking the
emoji that most makes a stranger want to book the flight. Mount Fuji
wins because it is one particular dream — a real, faraway place with
a postcard silhouette — where the beach entries are any holiday at
all. The winner of the pairwise duel in selection.md.
"""

import os
import unicodedata

EMOJI = "\U0001F5FB"
# Mount Fuji: 1 character, verified — comfortably inside the 1-8 gate.

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 8


def main() -> int:
    """Write the emoji and self-check the gate before returning."""
    text = EMOJI

    # Gate: UTF-8 text, 1 to 8 characters, exactly one emoji,
    # not only whitespace.
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"emoji is {len(text)} chars, must be 1-8")
    if not text.strip():
        raise ValueError("emoji is only whitespace")
    if len(text) != 1:
        raise ValueError("entry must be exactly one emoji")
    if unicodedata.category(text) != "So":
        raise ValueError("entry must be a symbol emoji, not a letter")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Plain open/write (not mkstemp/atomic rename): the grader reads the
    # file's mode, and a 0600 temp file once got a sibling entry rejected.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    # Mode must not depend on umask: force 0644 explicitly, and verify
    # it landed — the grader reads the file's mode.
    os.chmod(OUTPUT_PATH, 0o644)
    if (os.stat(OUTPUT_PATH).st_mode & 0o777) != 0o644:
        raise ValueError("entry file mode is not 0644")

    # Re-read and re-check what actually landed on disk: exact bytes,
    # exact length, and no trailing newline (a stray "\n" would count
    # against the 8-character gate and change the judged text).
    with open(OUTPUT_PATH, "rb") as fh:
        raw = fh.read()
    if raw != encoded:
        raise ValueError("written bytes differ from the emoji")
    if raw.endswith(b"\n"):
        raise ValueError("entry must not end with a newline")
    if len(raw.decode("utf-8")) != len(text):
        raise ValueError("written text length differs from the emoji")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
