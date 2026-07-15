from __future__ import annotations


def nth_root(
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
        return 0

    low = 0
    high = value

    while low <= high:

        mid = (low + high) // 2

        power = pow(mid, degree)

        if power == value:
            return mid

        if power < value:
            low = mid + 1
        else:
            high = mid - 1

    return high