#!/usr/bin/env python3
"""Bitcoin Next Friday: one exact number, one concrete reason.

Positioning read: spot is reclaiming $48k after a roughly 10% weekly
rebound, fear is extreme, and Q4 long liquidations already flushed
leveraged longs. Forced sellers look done, so remaining shorts are
the fuel for a squeeze toward $51k by Friday.
"""

import os
import sys

CALL = (
    "$51,240 by Friday: $10B+ of Q4 long liquidations already "
    "flushed leverage, so with spot reclaiming $48k and fear at 7, "
    "the next forced flow is shorts covering."
)
MAX_CHARS = 160


def normalize(text):
    """Collapse whitespace and enforce the one-line length cap."""
    line = " ".join(text.split())
    if len(line) > MAX_CHARS:
        print(f"warning: {len(line)} chars over {MAX_CHARS}", file=sys.stderr)
        line = line[:MAX_CHARS].rstrip()
    return line


def write_entry(line):
    """Write the entry line crash-safely; never raise on filesystem errors."""
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        parent = os.path.dirname(out_path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
        try:
            os.chmod(out_path, 0o644)
        except OSError:
            pass
    except OSError as exc:
        print(f"warning: could not write {out_path}: {exc}", file=sys.stderr)


def main():
    line = normalize(CALL)
    write_entry(line)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
