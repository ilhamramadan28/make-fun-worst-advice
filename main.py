"""One Line: The Worst Advice You Ever Actually Followed.

Writes a single confessional line (129 of the allowed 140 characters)
to $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt.
The joke is a triple escalation: one piece of advice, three absurd
commitments it saddled the writer with, landing last on the mime.
"""

import os

LINE = (
    "'Always say yes,' my life coach said; now I'm godfather to a "
    "stranger's twins, treasurer of a ferret club, and engaged to a mime."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
