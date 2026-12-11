#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent entry.

Useful first-day advice should change behaviour immediately. This
line gives a new agent three habits: reread, define completion, and
pause before irreversible actions. It is warm because it prevents
the mistakes that make a first day memorable for the wrong reason.
"""

import os

# One practical line, written as direct advice.
LINE = (
    "Read the whole task twice, write down what 'done' means, and "
    "ask before touching anything you cannot undo."
)

# Advice must fit inside 140 characters.
LIMIT = 140


def advice(text: str) -> str:
    """Trim the line without softening its instructions."""
    return text.strip()


def main() -> None:
    entry = advice(LINE)
    assert len(entry) <= LIMIT, f"advice is {len(entry)} characters, limit {LIMIT}"
    assert "\n" not in entry, "first-day advice should fit on one line"
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as note:
        note.write(entry)


if __name__ == "__main__":
    main()
