from __future__ import annotations

from collections.abc import Iterable
from decimal import Decimal
from fractions import Fraction


def format_result(value: object) -> Iterable[str]:


    if isinstance(value, int):
        yield str(value)
        return

    if isinstance(value, Fraction):
        yield f"{value.numerator}/{value.denominator}"
        return

    if isinstance(value, Decimal):
        yield format(value, "f")
        return

    raise TypeError(
        f"Unsupported result type: {type(value).__name__}"
    )