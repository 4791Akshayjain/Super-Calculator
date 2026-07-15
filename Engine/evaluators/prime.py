from __future__ import annotations

import math


def is_prime(value: int) -> bool:
    

    if value < 2:
        return False

    if value in (2, 3):
        return True

    if value % 2 == 0:
        return False

    limit = math.isqrt(value)

    divisor = 3

    while divisor <= limit:

        if value % divisor == 0:
            return False

        divisor += 2

    return True