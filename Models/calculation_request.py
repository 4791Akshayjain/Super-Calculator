from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True, slots=True)
class CalculationRequest:
    expression: str

    # Where to save the result. None means "use the default results
    # folder and an automatic file name".
    output_path: Path | None = None

    def __post_init__(self) -> None:
        """
        Validate the request after creation.
        """
        expression = self.expression.strip()

        if not expression:
            raise ValueError("Expression cannot be empty.")

        object.__setattr__(self, "expression", expression)
