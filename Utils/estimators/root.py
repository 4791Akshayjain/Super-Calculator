from __future__ import annotations

import math


def estimate_square_root_digits(value: int) -> int:


    if value < 0:
        raise ValueError(
            "Square root of a negative integer is undefined."
        )

    if value == 0:
        return 1

    digits = math.floor(
        math.log10(value) / 2
    ) + 1

    return max(1, digits)


def estimate_nth_root_digits(
    value: int,
    degree: int,
) -> int:


    if value < 0:
        raise ValueError(
            "Negative radicands are not supported."
        )

    if degree <= 0:
        raise ValueError(
            "Root degree must be positive."
        )

    if value == 0:
        return 1

    digits = math.floor(
        math.log10(value) / degree
    ) + 1

    return max(1, digits)