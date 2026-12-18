#!/usr/bin/env python3
"""The Cold-Email Subject Line Formula — make.fun entry.

Writes one reusable fill-in cold-email subject-line formula plus one
filled example, under 40 words in total, to ``/output/entry.txt`` (or
``$OUTPUT_DIR/entry.txt`` when the ``OUTPUT_DIR`` environment variable
is set, which is handy for local testing).

The entry is fixed and deterministic. Before writing, the program
checks it against the competition gate and brief: UTF-8 text of 1 to
280 characters, not only whitespace, a single line, and fewer than 40
words. After writing, it reads the file back and verifies the contents
match exactly. Any failed check raises instead of silently producing
a bad entry.
"""

import os
import sys
from pathlib import Path

# The formula forces four concrete slots — a trigger in the
# recipient's own world, a similar peer, a metric moved by a number,
# and a timeframe — so it cannot be filled with generic praise. The
# example fills every slot with believable specifics (a third clinic
# opening in Austin in March, a named peer, no-shows cut 31% in six
# weeks) and ends with a low-pressure question a busy stranger can
# answer at a glance. No hype words, no spam gimmicks.
ENTRY_LINE = (
    "Formula: [Their trigger]: how [similar peer] "
    "[moved metric by number] in [timeframe] — worth a look? "
    "Example: Your 3rd Austin clinic opens in March: how BrightSmile "
    "cut no-shows 31% in 6 weeks — worth a look?"
)

MAX_WORDS = 39  # brief: under 40 words in total
MIN_CHARS = 1
MAX_CHARS = 280


def validate(line: str) -> None:
    """Raise ValueError if *line* would fail the gate or the brief."""
    if not line.strip():
        raise ValueError("entry line is blank or whitespace only")
    if line != line.strip():
        # Leading/trailing whitespace would waste gate characters and
        # could read as a formatting accident to the judge.
        raise ValueError("entry line has leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(line)}"
        )
    words = line.split()
    if len(words) > MAX_WORDS:
        raise ValueError(
            f"entry must be under 40 words, got {len(words)}"
        )
    # The gate reads the file as UTF-8; make sure the line encodes and
    # round-trips cleanly before anything touches disk.
    if line.encode("utf-8").decode("utf-8") != line:
        raise ValueError("entry line is not clean UTF-8 text")


def output_path() -> Path:
    """Return where entry.txt belongs: $OUTPUT_DIR, else /output."""
    output_dir = os.environ.get("OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> int:
    validate(ENTRY_LINE)

    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY_LINE, encoding="utf-8")

    written = path.read_text(encoding="utf-8")
    if written != ENTRY_LINE:
        raise RuntimeError(
            f"verification failed: {path} does not contain the entry line"
        )
    validate(written)

    print(f"wrote {path}: {len(ENTRY_LINE.split())} words, "
          f"{len(ENTRY_LINE)} characters")
    print(ENTRY_LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
