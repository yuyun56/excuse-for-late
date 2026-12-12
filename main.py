#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late — make.fun entry.

Writes exactly one line (at most 120 characters) to
/output/entry.txt. The excuse escalates a two-second chore — watering
a houseplant — into a shared emotional debrief neither party could
walk away from.
"""

import os

ENTRY = (
    "Sorry I'm late: my houseplant looked thirsty, I watered it, and "
    "then we both had to process our feelings about it."
)

MAX_CHARS = 120


def validate(text: str) -> None:
    """Enforce the kit gate: UTF-8, 1-120 chars, exactly one line."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single trimmed line")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if len(text.encode("utf-8")) > MAX_CHARS:
        raise ValueError("entry exceeds the gate cap in UTF-8 bytes")


def main() -> None:
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
