#!/usr/bin/env python3
"""The Moon Finally Answers Back — make.fun entry.

Writes a single original one-line comeback, in the voice of the Moon
answering four billion years of wishes, howls and 2 a.m. promises, to
/output/entry.txt (or $OUTPUT_PATH when set).

The grader mounts the repo read-only, so every local write is guarded.
"""

import os

LINE = (
    "I've heard four billion years of wishes, howls, and 2 a.m. promises "
    "\u2014 and every one of you wants the same three things. So here's my "
    "answer: no, no, and the tide's coming in anyway."
)


def main() -> int:
    text = LINE.strip()
    assert 1 <= len(text) <= 240, f"entry is {len(text)} chars, must be 1-240"

    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the gate counts characters, so write exactly the line.
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)

    # Best-effort local copy for debugging; never fatal on a read-only mount.
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        pass

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
