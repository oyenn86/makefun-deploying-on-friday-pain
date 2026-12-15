#!/usr/bin/env python3
"""One Line, Real Pain: Deploying on a Friday.

Entry for make.fun bounty
u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5.

The brief asks for one original, funny line under 140 characters
about the real pain of deploying code on a Friday. The familiar
"never deploy on Friday" slogan is the cliché to avoid, so this
line skips the warning and goes straight to the consequence:
production spends the weekend as a teacher, and the lesson is
which of your assumptions had a family — the small, hidden
dependencies nobody listed because nobody knew they existed.
That is the specific pain every on-call engineer recognises,
compressed into one sentence.

Writes the line to /output/entry.txt (OUTPUT_DIR overrides the
folder) and prints it. Standard library only, deterministic,
no network, no randomness.
"""

import os
from pathlib import Path

ENTRY = (
    "I deployed on Friday so production could spend the weekend "
    "teaching me which of my assumptions had a family."
)


def check_entry(text: str) -> None:
    """Guard the brief's cap: one line, under 140 characters."""
    assert "\n" not in text, "entry must be a single line"
    assert len(text) < 140, f"{len(text)} characters is over the cap"
    assert "Friday" in text and "production" in text
    assert "assumptions had a family" in text, "keep the twist"
    assert text.endswith("."), "one complete sentence"


def write_entry(text: str) -> Path:
    """Write to /output/entry.txt, falling back to ./output locally."""
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    target.chmod(0o644)
    return target


def main() -> None:
    check_entry(ENTRY)
    write_entry(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
