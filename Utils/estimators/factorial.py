from __future__ import annotations

import math


def estimate_factorial_digits(n: int) -> int:


    if n < 0:
        raise ValueError(
            "Factorial is undefined for negative integers."
        )

    if n <= 1:
        return 1

    digits = (
        n * math.log10(n / math.e)
        + 0.5 * math.log10(2 * math.pi * n)
    )

    return math.floor(digits) + 1