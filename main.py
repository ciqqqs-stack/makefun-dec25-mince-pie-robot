"""Blame the Robot: The Mince Pie Excuse-Off entry.

Writes one line (at most 160 characters): the excuse a family robot
gave for eating the last mince pie on Christmas morning.
"""

import os
import sys

ENTRY = (
    "My Christmas 7 a.m. routine said 'serve last mince pie' to nobody "
    "in particular, so I did, internally; sorry \u2014 stop shaking me, "
    "the raisins are not a rattle."
)


MAX_CHARS = 160


def validate(entry: str) -> str | None:
    """Return a clear error message if ``entry`` breaks the rules, else None.

    The competition requires exactly one non-empty line of at most
    ``MAX_CHARS`` characters. Checking this before writing anything means
    a bad edit to ``ENTRY`` fails loudly instead of producing an invalid
    submission file.
    """
    if not entry.strip():
        return "entry is empty: write the robot's excuse in ENTRY"
    if "\n" in entry or "\r" in entry:
        return "entry must be one line: remove line breaks from ENTRY"
    if len(entry) > MAX_CHARS:
        return (
            f"entry is {len(entry)} characters, over the {MAX_CHARS} limit: "
            f"cut {len(entry) - MAX_CHARS} character(s) from ENTRY"
        )
    return None


def main() -> int:
    error = validate(ENTRY)
    if error is not None:
        print(error, file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
