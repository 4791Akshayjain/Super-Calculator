from __future__ import annotations

import math


def sqrt(value: int) -> int:
    
    if value < 0:
        raise ValueError(
            "Square root of a negative integer is undefined."
        )

    return math.isqrt(value)