from __future__ import annotations

import shutil
from collections.abc import Iterable
from datetime import datetime
from itertools import count
from pathlib import Path
from typing import TextIO

from config import (
    OUTPUT_ENCODING,
    OUTPUT_FILE_EXTENSION,
    RESULTS_FOLDER,
    SOLUTION_FILE_SUFFIX,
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

    return save_result_to(output_path, content)


def save_result_to(
    path: Path,
    content: Iterable[str],
) -> Path:
    """
    Write a result to the exact file chosen by the user.

    The folder is created if necessary and ".txt" is added when the
    chosen name has no extension. An existing file is overwritten (the
    Save dialog has already asked the user to confirm that).

    Returns
    -------
    Path
        The path that was written.
    """

    path = Path(path)

    if not path.suffix:
        path = path.with_suffix(OUTPUT_FILE_EXTENSION)

    path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    with path.open(
        mode="w",
        encoding=OUTPUT_ENCODING,
    ) as file:

        for chunk in content:
            file.write(chunk)

    return path


# ==========================================================
# Save As
# ==========================================================


def copy_result(
    source: Path,
    destination: Path,
) -> Path:
    """
    Copy a saved result to a location chosen by the user.

    The destination folder is created if necessary, and ".txt" is
    added when the chosen name has no extension. The original result
    is kept in the results folder.

    Returns
    -------
    Path
        The path of the copy.
    """

    source = Path(source)
    destination = Path(destination)

    if not source.is_file():
        raise FileNotFoundError(
            f"The result file no longer exists: {source}"
        )

    if not destination.suffix:
        destination = destination.with_suffix(
            OUTPUT_FILE_EXTENSION
        )

    destination.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    if destination.exists() and destination.samefile(source):
        return destination

    shutil.copyfile(source, destination)

    return destination


# ==========================================================
# Solution Files (solve from a .txt file)
# ==========================================================


def create_solution_file(
    problem_file: Path,
) -> tuple[Path, TextIO]:
    """
    Create a new solution file for a problem file and open it for
    writing.

    The file is named "<problem file name>_solution.txt" and is created
    next to the problem file. If that folder is not writable the
    results folder is used instead. An existing file is never
    overwritten; a number is added to the name instead.

    Returns
    -------
    tuple[Path, TextIO]
        The solution file's path and an open text handle for it.
        The caller must close the handle.
    """

    problem_file = Path(problem_file)

    stem = problem_file.stem + SOLUTION_FILE_SUFFIX

    last_error: OSError | None = None

    for folder in (problem_file.parent, RESULTS_FOLDER):

        try:
            folder.mkdir(parents=True, exist_ok=True)

            return _create_unique_file(folder, stem)

        except OSError as exc:
            last_error = exc

    raise OSError(
        f"Could not create a solution file: {last_error}"
    )


def _create_unique_file(
    folder: Path,
    stem: str,
) -> tuple[Path, TextIO]:

    for number in count(1):

        name = stem if number == 1 else f"{stem}_{number}"

        path = folder / (name + OUTPUT_FILE_EXTENSION)

        try:
            # Mode "x" fails instead of overwriting an existing file.
            handle = path.open(
                mode="x",
                encoding=OUTPUT_ENCODING,
            )

        except FileExistsError:
            continue

        return path, handle

    raise AssertionError("unreachable")
