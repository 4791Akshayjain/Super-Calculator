from __future__ import annotations

import math


def factorial(value: int) -> int:
    

    if value < 0:
        raise ValueError(
            "Factorial is undefined for negative integers."
        )

    return math.factorial(value)