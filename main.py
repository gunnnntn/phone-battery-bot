"""Entry for the make.fun bounty "What Your Phone Battery Really Thinks of You Wins".

Writes one line (25 words or fewer) in the voice of a phone battery at its
last 3%, delivering a brutally honest verdict on its owner's life choices,
to entry.txt in $MAKEFUN_OUTPUT_DIR (default /output).

Chosen from 14 candidates (see strategy.md) against the judge criteria in
order: battery-at-3% verdict voice first, then the laugh, then one specific
everyday moment, then weary-witness character, then economy of words. The
line ties the 3% causally to the choice being judged and makes the battery a
fellow victim of it, rather than reaching for a stock low-battery complaint.
"""

import os

LINE = "I'm at 3% because you filmed the whole concert through me, so neither of us saw it."


def main() -> None:
    # Gate: UTF-8 text of 1-200 characters. Task: one line, 25 words or fewer.
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert LINE.strip(), "entry must not be only white space"
    assert len(LINE.split()) <= 25, "entry must be 25 words or fewer"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
