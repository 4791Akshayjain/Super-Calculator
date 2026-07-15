

from __future__ import annotations


def power(
    base: int,
    exponent: int,
) -> int:


    if exponent < 0:
        raise ValueError(
            "Negative exponents are currently unsupported."
        )

    return pow(
        base,
        exponent,
    )