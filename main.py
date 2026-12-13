"""Write the single make.fun entry text to entry.txt."""

import os
import sys
from pathlib import Path

TEXT = "Sharp call, checkable: BTC closes Friday Dec 18 at $47,600, the Dec 13 spot. Reason: a holiday week with no new flow tends to stay near where it started."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
