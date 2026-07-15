from __future__ import annotations

from fractions import Fraction


def divide(
    dividend: int,
    divisor: int,
) -> Fraction:


    if divisor == 0:
        raise ZeroDivisionError(
            "Division by zero."
        )

    return Fraction(
        dividend,
        divisor,
    )