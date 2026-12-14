from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True, slots=True)
class BatchResult:
    """
    Summary of solving every problem in a problem file.
    """

    input_file: Path

    output_file: Path

    total: int

    solved: int

    failed: int

    execution_time: float = 0.0

    total_digits: int = 0

    @property
    def all_solved(self) -> bool:
        return self.failed == 0
