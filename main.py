#!/usr/bin/env python3
"""Write the one-line entry for the Restart Required popup bounty."""

import os

LINE = (
    "Restart Required to Install Updates. Your 40 unsaved tabs will be "
    "restored — mostly. The one with your actual work will return as a "
    "blank page titled 'Untitled'."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
