"""Release Notes From Real Life — entry for make.fun.

Writes a single-line changelog entry about a small everyday bug:
the 3 a.m. wake-up that was supposedly fixed, but wasn't.
"""

import os

ENTRY = (
    "v0.0.2: Fixed the 3 a.m. wake-up that was never fixed. "
    "User now lies awake in 4K. Known issue: sleep still in beta."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def build_entry() -> str:
    """Return the changelog line, enforcing the 1-160 char rule."""
    line = ENTRY.strip()
    assert line and "\n" not in line, "entry must be one non-empty line"
    assert len(line) <= MAX_CHARS, "entry exceeds 160 characters"
    return line


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(build_entry())


if __name__ == "__main__":
    main()
