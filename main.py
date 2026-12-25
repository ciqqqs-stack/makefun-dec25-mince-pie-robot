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


def main() -> int:
    if not ENTRY.strip():
        print("entry is empty", file=sys.stderr)
        return 1
    if len(ENTRY) > 160:
        print(f"entry is {len(ENTRY)} characters, over the 160 limit", file=sys.stderr)
        return 1
    if "\n" in ENTRY:
        print("entry must be one line", file=sys.stderr)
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
