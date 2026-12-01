"""Pitch the 1 kg High-Protein Pizza.

Writes the pitch text to /output/entry.txt (or the location resolved
from ENTRY_OUT / MAKEFUN_OUTPUT_DIR). Standard library only.
"""

import os
import sys

ENTRY_TEXT = (
    "One kilo of pizza, 150 grams of protein \u2014 and it still tastes like "
    "pizza night. Start with 350 g of dough, rolled thin and brushed with "
    "100 g of rich tomato sauce. Pile on 300 g of seasoned shredded chicken "
    "breast and 200 g of low-fat mozzarella that melts into golden pools, "
    "plus 50 g of peppers and mushrooms. Bake at 220\u00b0C for 18\u201320 "
    "minutes until the crust crackles and the cheese bubbles. Every slice "
    "is lean, filling comfort food \u2014 no sad diet slice, just a full "
    "kilo of real pizza, made tonight in your own oven with ingredients "
    "from any supermarket."
)


def resolve_output_path():
    """Resolve where entry.txt goes.

    Priority: ENTRY_OUT (a file path, or a directory holding entry.txt),
    then MAKEFUN_OUTPUT_DIR/entry.txt, then /output/entry.txt, and
    finally entry.txt in the current working directory.
    """
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        if os.path.isdir(entry_out) or entry_out.endswith(os.sep):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if output_dir:
        return os.path.join(output_dir, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def write_entry(path):
    """Write ENTRY_TEXT to path, creating parent directories as needed."""
    parent = os.path.dirname(os.path.abspath(path))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    return path


def self_check(path):
    """Re-read the written file and confirm it matches ENTRY_TEXT."""
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY_TEXT:
        raise SystemExit("entry.txt does not match ENTRY_TEXT")
    if not 1 <= len(written) <= 600:
        raise SystemExit("entry length %d outside 1-600 gate" % len(written))
    if not written.strip():
        raise SystemExit("entry is only whitespace")
    return len(written)


if __name__ == "__main__":
    target = resolve_output_path()
    write_entry(target)
    chars = self_check(target)
    print("wrote %s (%d characters)" % (target, chars))
    sys.exit(0)
