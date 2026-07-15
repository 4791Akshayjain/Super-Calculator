from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True, slots=True)
class CalculationResult:

    success: bool

    digit_count: int = 0

    execution_time: float = 0.0

    output_file: Path | None = None

    error_message: str | None = None

    @property
    def failed(self) -> bool:
        return not self.success

    @property
    def has_output_file(self) -> bool:
        return self.output_file is not None

    @property
    def has_error(self) -> bool:
        return self.error_message is not None