#!/usr/bin/env python3
"""One funny line about a phone dying at 1% battery.

The program writes a single joke to entry.txt in the output
directory the harness provides. It reads the directory from
MAKEFUN_OUTPUT_DIR first, then falls back to /output, and for a
manual run it uses an output folder next to this file.
"""

import os
import sys

JOKE = "My phone died at 1% halfway through 'I love y', so as far as Mum knows, those were my last words."


def output_dir():
    """Pick where entry.txt goes, preferring the harness directory."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output")


def main():
    line = JOKE.strip()
    if not line or "\n" in line:
        print("error: the joke must be one non-empty line", file=sys.stderr)
        return 1
    if len(line) > 140:
        print(f"error: the joke is {len(line)} characters, over the 140 limit", file=sys.stderr)
        return 1
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(f"{line} ({len(line)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
