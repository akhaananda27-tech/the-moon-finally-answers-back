#!/usr/bin/env python3
"""The Moon Finally Answers Back — make.fun entry.

Reads entry.txt next to this script and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (printing it when unset).
Stdlib only.
SPDX-License-Identifier: MIT
"""

import os
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    data = (here / "entry.txt").read_bytes()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        out_path = Path(out_dir) / "entry.txt"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_bytes(data)
    sys.stdout.buffer.write(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
