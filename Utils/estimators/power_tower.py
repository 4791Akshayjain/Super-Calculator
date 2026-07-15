from __future__ import annotations

import math


def estimate_power_tower_digits(values: list[int]) -> int:
    
    if not values:
        raise ValueError("Power tower cannot be empty.")

    if len(values) == 1:
        return len(str(abs(values[0])))

    exponent = values[-1]

    # Build the exponent from the top of the tower.
    for base in reversed(values[1:-1]):

        if exponent < 0:
            raise ValueError(
                "Negative exponents are not supported."
            )

        # Once the exponent becomes astronomically large,
        # the final digit count is certainly beyond any
        # practical calculation limit.
        if exponent > 1_000_000:
            return math.inf

        exponent = pow(base, exponent)

    base = values[0]

    if exponent == 0:
        return 1

    if base == 0:
        return 1

    absolute_base = abs(base)

    if absolute_base == 1:
        return 1

    digits = (
        math.floor(
            exponent * math.log10(absolute_base)
        )
        + 1
    )

    return max(1, digits)