"""Planet Earth v2.0 Patch Notes — make.fun entry.

Writes the tournament-champion patch note verbatim to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``) and prints it.

The note itself is a fixed string: the program's only job is to deliver
it unchanged. No network, no file reads, no secrets, no randomness —
the output is byte-identical on every run.
"""

import os
import sys
from pathlib import Path

# Tournament champion (see ENTRY-STATUS.md for the 16-candidate bracket):
# a removal that shipped, then got reverted because the food chain
# objected — the sharpest specific surprise of the field, in a perfectly
# straight changelog voice.
ENTRY = (
    "Removed mosquitoes in 2.0.0. "
    "Reverted in 2.0.1 after the food chain filed a complaint."
)


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
