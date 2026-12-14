from __future__ import annotations

import codecs
from dataclasses import dataclass
from pathlib import Path

from config import PROBLEM_COMMENT_PREFIX


@dataclass(frozen=True, slots=True)
class Problem:
    """
    One problem read from a problem file.
    """

    line_number: int

    expression: str


def read_problems(path: Path) -> list[Problem]:
    """
    Read the problems from a text file.

    Each non-empty line is one problem. Blank lines and lines that
    start with PROBLEM_COMMENT_PREFIX are ignored.

    Raises
    ------
    FileNotFoundError
        If the file does not exist.

    ValueError
        If the file cannot be decoded or contains no problems.
    """

    path = Path(path)

    if not path.is_file():
        raise FileNotFoundError(
            f"Problem file not found: {path}"
        )

    text = _decode(path.read_bytes())

    problems: list[Problem] = []

    for line_number, raw_line in enumerate(
        text.splitlines(),
        start=1,
    ):

        line = raw_line.strip()

        if not line or line.startswith(PROBLEM_COMMENT_PREFIX):
            continue

        problems.append(
            Problem(
                line_number=line_number,
                expression=line,
            )
        )

    if not problems:
        raise ValueError(
            "The problem file does not contain any problems."
        )

    return problems


def _decode(data: bytes) -> str:

    # Notepad's "Unicode" option saves UTF-16 with a byte-order mark.
    # "utf-8-sig" also copes with the BOM Notepad adds to UTF-8 files.
    if data.startswith(
        (codecs.BOM_UTF16_LE, codecs.BOM_UTF16_BE)
    ):
        encoding = "utf-16"
    else:
        encoding = "utf-8-sig"

    try:
        return data.decode(encoding)

    except UnicodeDecodeError as exc:
        raise ValueError(
            "The problem file could not be read. Please save it as "
            "UTF-8 text (in Notepad: File > Save As > Encoding: UTF-8)."
        ) from exc
