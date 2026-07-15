from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class CalculationRequest:
    expression: str

    def __post_init__(self) -> None:
        """
        Validate the request after creation.
        """
        expression = self.expression.strip()

        if not expression:
            raise ValueError("Expression cannot be empty.")

        object.__setattr__(self, "expression", expression)