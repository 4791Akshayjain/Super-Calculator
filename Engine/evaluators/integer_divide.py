

from __future__ import annotations


def integer_divide(
    dividend: int,
    divisor: int,
) -> int:

    if divisor == 0:
        raise ZeroDivisionError(
            "Division by zero."
        )

    return dividend // divisor