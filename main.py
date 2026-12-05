#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — make.fun entry.

Writes a single patch-note line to /output/entry.txt (or $MAKEFUN_OUTPUT).

Stdlib only, deterministic: the same bytes on every run.
"""

import os

ENTRY = "Fixed: Monday shipped before the weekend had finished loading."

MIN_CHARS = 1
MAX_CHARS = 180


def validate(text: str) -> None:
    """Enforce the kit gate: UTF-8 text of 1 to 180 chars, not only whitespace,
    on a single line."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8") # must be encodable as UTF-8


def main() -> None:
    validate(ENTRY)
    out_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
