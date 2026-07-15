from __future__ import annotations

import math


def estimate_power_digits(
    base: int,
    exponent: int,
) -> int:


    if exponent < 0:
        raise ValueError(
            "Negative exponents are not supported."
        )

    # base^0 = 1
    if exponent == 0:
        return 1

    # 0^n = 0
    if base == 0:
        return 1

    absolute_base = abs(base)

    if absolute_base == 1:
        return 1

    return (
        math.floor(
            exponent * math.log10(absolute_base)
        )
        + 1
    )