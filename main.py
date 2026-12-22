#!/usr/bin/env python3
"""Your Houseplant Writes Your Performance Review — make.fun entry.

One line, at most 200 characters: the plant files its annual appraisal
of its owner as a flat KPI ledger — target vs actual waterings, the
11-day August absence, 3 yellow leaves — and closes with the verdict,
a downgrade from "plant parent" to "occasional rain event".
"""

import os
import stat
from pathlib import Path

LINE = (
    "Rating: Needs Improvement. Target 52 waterings, actual 17, "
    "one 11-day August absence, 3 yellow leaves; effective immediately, "
    "downgraded from 'plant parent' to 'occasional rain event'."
)
OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 200


def validate(line: str) -> None:
    assert line, "the review must say something"
    assert line == line.strip(), "no padded appraisal"
    assert "\n" not in line and "\r" not in line, "one line only"
    assert "  " not in line, "no double spaces"
    assert 1 <= len(line) <= MAX_CHARS, f"line exceeds {MAX_CHARS} characters"
    assert line.isascii(), "plain English, no exotic characters"
    assert line[-1] in ".!?", "end the review like you mean it"

    # Appraisal voice: a rating, a target, an actual.
    assert line.startswith("Rating: Needs Improvement."), "open with the rating"
    assert "Target 52 waterings, actual 17" in line, "the KPI ledger"

    # Plant evidence: the long absence and the yellow leaves.
    assert "11-day August absence" in line, "the long absence, on record"
    assert "3 yellow leaves" in line, "the damage, counted"

    # The verdict lands last, and the numbers must convict on their own:
    # actual waterings below a third of target, or the downgrade is unfair.
    assert line.endswith("downgraded from 'plant parent' to 'occasional rain event'."), (
        "close on the downgrade"
    )
    assert 17 * 3 < 52, "actual must be under a third of target"
    assert "effective immediately" in line, "the downgrade is not a suggestion"


def main() -> None:
    validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
