#!/usr/bin/env python3
"""Write this entry's one-line toaster excuse to /output/entry.txt."""

from __future__ import annotations

import sys
from pathlib import Path

ENTRY_TEXT = (
    "You never press my defrost button, just jam a frozen bagel in my wide slot, "
    "so I ran setting 6 till its center went charcoal."
)

PRIMARY_PATH = Path("/output") / "entry.txt"
FALLBACK_PATH = Path(__file__).resolve().parent / "entry.txt"


def write_entry(path: Path) -> None:
    """Write ENTRY_TEXT as UTF-8 to ``path``, creating parent directories."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)


def main() -> int:
    try:
        write_entry(PRIMARY_PATH)
        written = PRIMARY_PATH
    except OSError:
        try:
            write_entry(FALLBACK_PATH)
            written = FALLBACK_PATH
        except OSError as exc:
            print(f"could not write entry: {exc}", file=sys.stderr)
            return 1
    print(f"wrote {len(ENTRY_TEXT)} characters to {written}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
