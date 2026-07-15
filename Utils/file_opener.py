

from __future__ import annotations

import os
from pathlib import Path

from config import AUTO_OPEN_RESULT_LIMIT


def open_file(
    file_path: Path,
    digit_count: int,
) -> bool:


    if digit_count > AUTO_OPEN_RESULT_LIMIT:
        return False

    os.startfile(file_path)

    return True


def open_folder(folder_path: Path) -> None:


    os.startfile(folder_path)