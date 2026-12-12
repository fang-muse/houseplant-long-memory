"""Entry for: The Houseplant's Long Memory.

Writes the plant's one-line note (at most 200 characters) to
/output/entry.txt.
"""

from pathlib import Path

NOTE = (
    "Dear human, I have been thirsty since Tuesday. The fern got watered. "
    "The fern. I'm not angry — I'm simply documenting this for whoever "
    "lives here next. Love, your plant."
)
MAX_LENGTH = 200
TARGET = Path("/output/entry.txt")


def guard(note: str) -> None:
    if not note.strip():
        raise ValueError("note must not be blank")
    if "\n" in note or "\r" in note:
        raise ValueError("note must be a single line")
    if len(note) > MAX_LENGTH:
        raise ValueError(f"note is {len(note)} chars, max {MAX_LENGTH}")


def main() -> None:
    guard(NOTE)
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(NOTE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
