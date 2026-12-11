"""Entry for the make.fun competition "Restart Required to Update:
The Honest One-Line Popup".

The program stores a single one-line popup message, validates it, and
writes it exactly as-is (UTF-8, with no trailing newline) to
/output/entry.txt, creating the output directory if necessary.
"""

import os

ENTRY_LINE = (
    "I could have installed this update silently at 3 a.m., but I waited "
    "for an audience: restart now, while your boss is watching your "
    "screen-share."
)

OUTPUT_PATH = "/output/entry.txt"


def validate_entry(line):
    """Raise ValueError unless *line* is a valid one-line entry."""
    if not isinstance(line, str):
        raise ValueError("Entry must be a string.")
    if "\n" in line or "\r" in line:
        raise ValueError("Entry must be a single line without newlines.")
    if not line.strip():
        raise ValueError("Entry must contain visible text, not only whitespace.")
    if not 1 <= len(line) <= 199:
        raise ValueError(
            "Entry must be between 1 and 199 characters long; "
            f"got {len(line)} characters."
        )


def main():
    validate_entry(ENTRY_LINE)
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
