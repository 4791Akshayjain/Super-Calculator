

from __future__ import annotations


def modulus(
    dividend: int,
    divisor: int,
) -> int:


    if divisor == 0:
        raise ZeroDivisionError(
            "Modulo by zero."
        )

    return dividend % divisor