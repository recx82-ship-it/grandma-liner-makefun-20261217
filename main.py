"""Grandma's Funniest One-Liner.

Writes one grandma text line (at most 120 characters) to
/output/entry.txt, falling back to ./entry.txt when /output is
not writable (e.g. a local run).
"""

import os
from pathlib import Path

# Revision: cut the explaining opener and let Gran win the
# argument in her own quoted voice, ending on her sign-off.
ENTRY = (
    "Your grandad says I text too much. I told him, 'Then stop "
    "reading over my shoulder, Harold.' Love, Gran x"
)
MAX_CHARS = 120


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")


def main() -> None:
    validate(ENTRY)
    destination = Path(os.environ.get("OUTPUT_FILE", "/output/entry.txt"))
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(ENTRY, encoding="utf-8")
    except OSError:
        destination = Path("./entry.txt")
        destination.write_text(ENTRY, encoding="utf-8")
    print(f"{ENTRY} ({len(ENTRY)} chars) -> {destination}")


if __name__ == "__main__":
    main()
