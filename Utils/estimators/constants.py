

from __future__ import annotations


def estimate_pi_digits(precision: int = 1) -> int:

    if precision < 0:
        raise ValueError("Precision cannot be negative.")

    return precision + 1


def estimate_e_digits(precision: int = 1) -> int:


    if precision < 0:
        raise ValueError("Precision cannot be negative.")

    return precision + 1