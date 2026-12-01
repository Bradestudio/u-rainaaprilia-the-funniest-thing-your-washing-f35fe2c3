#!/usr/bin/env python3
"""u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3: the funniest thing
your washing machine would say.

Standard library only. Writes one short first-person line from the washing
machine to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
No network, no file reads, no clock, no randomness, no local imports:
two runs write identical bytes.

The line: smug about the sock count (nine in, eight out), wounded about
the lint filter (it pressed charges), dramatic about the spin (spun so
hard). The misdirect: accused of sock theft, the machine turns the charge
around on its own lint trap.
"""

import os

ENTRY = "Nine socks in, eight out \u2014 and I'm the thief? I spun so hard the lint trap pressed charges."


def build_entry():
    """Return the single entry line, unchanged on every run."""
    return ENTRY


def output_path(out_dir):
    """Resolve the entry.txt path inside the output directory."""
    return os.path.join(out_dir, "entry.txt")


def write_entry(path, text):
    """Write the entry text to path with LF endings and UTF-8 encoding."""
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main():
    """Write the washing machine's one-liner to the output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_entry(output_path(out_dir), build_entry())


if __name__ == "__main__":
    main()
