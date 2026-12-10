#!/usr/bin/env python3
"""Write the one-line joke entry for the Phone Dies at 1% bounty."""

import os
import sys
from pathlib import Path

ENTRY = "At 1% I became a hostage negotiator—'Stay with me, baby!'—then my phone flatlined mid-plea."
DEFAULT_OUT = "/output/entry.txt"


def validate(entry: str) -> None:
    if not 1 <= len(entry) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(entry)}")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    for ch in entry:
        code = ord(ch)
        # Reject C0/C1 control characters (includes \n, \r, \t) and DEL.
        if code < 0x20 or 0x7F <= code <= 0x9F:
            raise ValueError(f"entry contains control character U+{code:04X}")
    # Ensure the text survives a strict UTF-8 round-trip unchanged.
    if entry.encode("utf-8").decode("utf-8") != entry:
        raise ValueError("entry is not clean UTF-8 text")


def main() -> int:
    validate(ENTRY)
    out_path = Path(os.environ.get("ENTRY_OUT", DEFAULT_OUT))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    data = ENTRY.encode("utf-8")
    out_path.write_bytes(data)
    if out_path.read_bytes() != data:
        raise IOError("read-back mismatch: written bytes differ from entry")
    print(f"Wrote {len(ENTRY)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
