from __future__ import annotations

import re

from config import (
    INVALID_FILENAME_CHARACTERS,
    MAX_FILENAME_LENGTH,
)

# Windows reserved device names.
_RESERVED_NAMES = {
    "CON",
    "PRN",
    "AUX",
    "NUL",
    "COM1",
    "COM2",
    "COM3",
    "COM4",
    "COM5",
    "COM6",
    "COM7",
    "COM8",
    "COM9",
    "LPT1",
    "LPT2",
    "LPT3",
    "LPT4",
    "LPT5",
    "LPT6",
    "LPT7",
    "LPT8",
    "LPT9",
}


def sanitize_filename(filename: str) -> str:
    

    filename = filename.strip()

    if not filename:
        return "Result"

    for character in INVALID_FILENAME_CHARACTERS:
        filename = filename.replace(character, "_")

    # Remove ASCII control characters.
    filename = "".join(
        ch for ch in filename
        if ord(ch) >= 32
    )

    # Collapse repeated whitespace.
    filename = re.sub(r"\s+", " ", filename)

    # Windows does not allow trailing spaces or periods.
    filename = filename.rstrip(" .")

    if not filename:
        filename = "Result"

    if filename.upper() in _RESERVED_NAMES:
        filename = f"_{filename}"

    if len(filename) > MAX_FILENAME_LENGTH:
        filename = filename[:MAX_FILENAME_LENGTH].rstrip()

    return filename