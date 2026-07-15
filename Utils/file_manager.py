from __future__ import annotations

from collections.abc import Iterable
from datetime import datetime
from pathlib import Path

from config import (
    OUTPUT_ENCODING,
    OUTPUT_FILE_EXTENSION,
    RESULTS_FOLDER,
)
from Utils.filename_utils import sanitize_filename


def ensure_results_directory() -> None:
    
    #Ensure that the results directory exists.
 

    RESULTS_FOLDER.mkdir(
        parents=True,
        exist_ok=True,
    )


def generate_output_path(filename: str) -> Path:
    

    ensure_results_directory()

    safe_name = sanitize_filename(filename)

    path = RESULTS_FOLDER / (
        safe_name + OUTPUT_FILE_EXTENSION
    )

    if not path.exists():
        return path

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    return RESULTS_FOLDER / (
        f"{safe_name}_{timestamp}"
        f"{OUTPUT_FILE_EXTENSION}"
    )


def save_result(
    filename: str,
    content: Iterable[str],
) -> Path:


    output_path = generate_output_path(filename)

    with output_path.open(
        mode="w",
        encoding=OUTPUT_ENCODING,
    ) as file:

        for chunk in content:
            file.write(chunk)

    return output_path