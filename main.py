#!/usr/bin/env python3
"""Funniest Autocorrect Fail - make.fun entry.

Writes a single-line autocorrect fail to
$MAKEFUN_OUTPUT_DIR/entry.txt (falls back to output/entry.txt).
Stdlib only, deterministic.
"""

import os

ENTRY_TEXT = (
    "I texted my boss 'I'll bring the quarterly reports' "
    "and autocorrect sent 'I'll bring the quarterly raccoons.'"
)


def main() -> None:
    # Fail loudly instead of writing an entry the gate would reject.
    text = ENTRY_TEXT.strip()
    if not 1 <= len(text) <= 199:
        raise ValueError(
            f"entry must be 1-199 characters, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
