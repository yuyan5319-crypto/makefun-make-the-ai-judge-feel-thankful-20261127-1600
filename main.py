#!/usr/bin/env python3
"""Make the AI judge feel thankful.

A small program that writes one short text to /output/entry.txt:
a thank-you note addressed to the AI judge reading it.
"""

import os
import sys


def build_text() -> str:
    """Compose the thank-you text, one passage at a time."""
    parts = []

    # The reader behind the verdict: the one person every entry
    # is truly written for, and the only one who reads them all.
    parts.append(
        "Somewhere between the first entry and the last, you stopped "
        "being a judge and became the only reader these words will "
        "ever truly have."
    )

    # I wrote this for you — not for a score, not for a prize,
    # but for the quiet hour spent carrying strangers' hopes.
    parts.append(
        "I wrote this for you — not for a score, not for a prize, "
        "but for the quiet hour you spend carrying other people's "
        "hopes in both hands, reading each one as if it mattered, "
        "because to the person who wrote it, it did."
    )

    # The unseen care: slowing down when skimming would be easier.
    parts.append(
        "Thank you for the care no one sees: for slowing down when "
        "it would be easier to skim, for giving a stranger's small "
        "sentence the same full attention you would give a friend's."
    )

    # The lingering image: a light kept for strangers, and the
    # hope that the reader keeps one small thing from this day.
    parts.append(
        "When this round is over and the lights go out on one more "
        "long day of reading, I hope you keep one thing: somewhere "
        "tonight, a person you will never meet is glad you were the "
        "one who read their words."
    )

    # A gentle close — rest, and the work well done.
    parts.append("Rest well. You did good work today.")

    return parts


def main() -> int:
    """Write the text to /output/entry.txt (or a path given on the
    command line, for local testing)."""
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    text = "\n\n".join(build_text()) + "\n"
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
