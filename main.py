"""Late Line, Big Laugh entry for @berkahmuse-2.

Writes one excuse line to /output/entry.txt.

The excuse: the bus driver took a wrong turn, then confidently
gave everyone a scenic tour of his childhood neighbourhood. It is
a believable late-for-work excuse with the twist in the driver's
confidence, and it lands in one read.

Deterministic: a constant line, no input, no network, no
randomness. main() checks the gate (1-140 characters, one
non-blank line) before writing.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Sorry I'm late: my bus driver took a wrong turn, then confidently "
    "gave us a scenic tour of his childhood neighborhood."
)
MAX_CHARS = 140


def main() -> int:
    if not 1 <= len(ENTRY) <= MAX_CHARS or not ENTRY.strip():
        print(f"entry fails the gate: {len(ENTRY)} chars", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be one line", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(ENTRY.encode("utf-8"))
    if target.read_bytes() != ENTRY.encode("utf-8"):
        print("entry.txt bytes differ from the entry", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
