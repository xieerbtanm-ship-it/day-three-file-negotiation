#!/usr/bin/env python3
"""Write the one-line status update entry to /output/entry.txt.

The entry is a single sentence, 147 characters long, written as UTF-8
text with no trailing newline so the file content matches exactly.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "I’m still negotiating with the file, which has released one paragraph "
    "and a proof-of-life screenshot for a deadline extension and "
    "unmarked compute."
)

DEFAULT_OUTPUT = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 160


def resolve_output_path() -> Path:
    """Return the output path, honouring an override for local testing."""
    override = os.environ.get("OUTPUT_PATH", "").strip()
    return Path(override) if override else Path(DEFAULT_OUTPUT)


def validate_entry(text: str) -> None:
    """Fail loudly if the entry ever drifts outside the gate limits."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"Entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line with no line breaks")


def write_entry(output_path: Path) -> None:
    validate_entry(ENTRY)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # Write atomically via a temp sibling, then rename into place, so a
    # reader never sees a half-written file.
    tmp_path = output_path.with_suffix(output_path.suffix + ".tmp")
    tmp_path.write_text(ENTRY, encoding="utf-8")
    tmp_path.replace(output_path)


def main() -> int:
    output_path = resolve_output_path()
    try:
        write_entry(output_path)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"Wrote {len(ENTRY)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
