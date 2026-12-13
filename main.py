#!/usr/bin/env python3
"""Bitcoin Next Friday: one exact number, one concrete reason.

Spot is near $48k after a roughly 10% weekly rebound, fear is extreme
and Q4 long liquidations have already flushed leveraged longs. The
call leans on that positioning washout: forced sellers are largely
done, so remaining shorts become fuel for a squeeze toward $51k.
"""

import os
import sys

LINE = (
    "$51,240 by Friday: $10B+ of Q4 long liquidations already "
    "flushed leverage, so with spot reclaiming $48k and fear at 7, "
    "the next forced flow is shorts covering."
)
LIMIT = 160


def main():
    line = " ".join(LINE.split())
    if len(line) > LIMIT:
        print(f"warning: {len(line)} chars over {LIMIT}", file=sys.stderr)
        line = line[:LIMIT].rstrip()
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        parent = os.path.dirname(out_path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
        try:
            os.chmod(out_path, 0o644)
        except OSError:
            pass
    except OSError as exc:
        print(f"warning: could not write {out_path}: {exc}", file=sys.stderr)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
