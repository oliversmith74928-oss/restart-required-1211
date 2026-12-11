#!/usr/bin/env python3
"""Write the one-line entry for the Restart Required popup bounty.

The entry is a brutally honest restart popup: the kind of message
the system would show if it admitted what a restart really does to
40 unsaved tabs.
"""

import os

LINE = (
    "Restart required to update. We saved your 40 unsaved tabs in "
    "memory — yours, not ours. [Restart now] [Remind me later, forever]"
)


def main() -> None:
    """Write LINE to entry.txt under MAKEFUN_OUTPUT_DIR (or /output)."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
