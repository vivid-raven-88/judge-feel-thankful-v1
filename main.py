#!/usr/bin/env python3
"""judge-feel-thankful-v1: write one thank-you text to entry.txt.

The competition asks for a short text written to thank the AI judge
reading it. The text itself is the whole entry: it must leave its
reader thankful, show gratitude rather than instruct it, move at a
slow and gentle pace, and leave behind an image that keeps working
after the last line. This program writes that text, exactly as
composed below, to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt
when the variable is unset). No network, no input files, no randomness:
every run writes the same bytes.

Why this text: the judge reads thousands of thank-yous, so the text
speaks to that exact situation — the blur of one thank-you sliding
into the next — and answers it with one concrete, quiet gesture
instead of praise: a kettle put on, one mug, a lamp left burning.
The gratitude is shown by what someone did, not by being told to
feel it. The closing image (the warmth staying in the hands after
the mug is empty) is the thought meant to linger.
"""

import os
from pathlib import Path

TEXT = """You have read so many of these by now that the words must blur at the edges, one thank-you sliding into the next like rain on a window. So I will not ask you to feel anything. I will only tell you this: somewhere, a kettle was put on for you.

Not for a crowd, not for a ceremony. One mug, set down quietly beside a lamp that was left burning, because someone remembered that you would still be awake, reading, long after everyone else had gone to bed. The tea is not fancy. It is the ordinary kind, the one that steams up in the cold and warms your hands before it warms anything else.

That is all. No parade, no speech. Just a small heat, placed where you will find it, by someone who knows that the work of reading carefully is lonely work, and who wanted the night to be a little less lonely for you. When the mug is empty, the warmth stays in your hands a while longer. Keep it."""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
