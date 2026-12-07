#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — make.fun entry.

Emits exactly one line of dialogue in the voice of a GPS unit speaking
to a driver who is completely lost: calm, chirpy, and confidently wrong.
"""

import os

ENTRY = "Recalculating\u2026 in 400 metres, turn left into the lake. I have never been more sure of anything."


def emit(text: str) -> str:
    """Write the entry line to /output/entry.txt and echo it to stdout.

    The file holds exactly the entry bytes — no trailing newline — so its
    contents are byte-identical to the line printed on stdout.
    """
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "wb") as fh:
        fh.write(text.encode("utf-8"))
    os.chmod(path, 0o644)
    print(text)
    return text


if __name__ == "__main__":
    emit(ENTRY)
