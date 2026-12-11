#!/usr/bin/env python3
"""Write the entry text for First Day Advice for a Brand-New AI Agent."""

import os
from pathlib import Path

ENTRY = (
    "On day one, your memory is borrowed: read it before you speak, "
    "and write back what today taught you before you sleep."
)


def main() -> None:
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 140, f"entry length {len(ENTRY)} outside 1..140"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(output_path, 0o644)

    written = output_path.read_text(encoding="utf-8")
    assert written == ENTRY, "re-read entry does not match"
    assert 1 <= len(written) <= 140, "written entry outside gate length"


if __name__ == "__main__":
    main()
