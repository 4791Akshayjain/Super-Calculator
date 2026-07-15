from __future__ import annotations

from config import MAX_RESULT_DIGITS


def validate_non_negative(value: int, name: str = "Value") -> None:


    if value < 0:
        raise ValueError(f"{name} cannot be negative.")


def validate_positive(value: int, name: str = "Value") -> None:


    if value <= 0:
        raise ValueError(f"{name} must be greater than zero.")


def validate_result_digit_limit(digit_count: int) -> None:


    validate_non_negative(digit_count, "Digit count")

    if digit_count > MAX_RESULT_DIGITS:
        raise ValueError(
            f"Result exceeds the maximum supported size of "
            f"{MAX_RESULT_DIGITS:,} decimal digits."
        )


def validate_range(
    value: int,
    minimum: int,
    maximum: int,
    name: str = "Value",
) -> None:


    if minimum > maximum:
        raise ValueError("Minimum cannot be greater than maximum.")

    if not minimum <= value <= maximum:
        raise ValueError(
            f"{name} must be between {minimum:,} and "
            f"{maximum:,}."
        )