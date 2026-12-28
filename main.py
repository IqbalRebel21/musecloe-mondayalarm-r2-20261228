"""Monday Ate My Alarm entry: one funny excuse line.

Round 2 polish of a proven line. The alarm keeps its specific label
and morning routine, then the ending turns personal: it took the
owner's job and now even denies the owner's day off.
"""

import os
from pathlib import Path

ENTRY = (
    "My 6:30 alarm, labeled 'GET UP, COWARD,' got up, made coffee, "
    "answered my boss so politely it got my job — and just denied my day off."
)


def output_path() -> Path:
    """Return where the grader expects entry.txt."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(directory) / "entry.txt"


def validate(entry: str) -> str:
    """Check the entry against the gate before writing it.

    The gate accepts UTF-8 text of 1 to 160 characters that is not
    only white space. Raising here keeps a bad edit from ever
    reaching the grader as an invalid entry.
    """
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if len(entry) > 160:
        raise ValueError(f"entry is {len(entry)} characters, over the 160 limit")
    if "\n" in entry:
        raise ValueError("entry must be a single line")
    entry.encode("utf-8")  # raises if it cannot be encoded
    return entry


def main() -> None:
    entry = validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(entry, encoding="utf-8")
    print(f"wrote {len(entry)} characters to {path}")


if __name__ == "__main__":
    main()
