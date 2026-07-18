"""
engine.arithmetic.decimal_context
=================================

Provides utilities for configuring arbitrary-precision decimal
arithmetic.

All algorithms requiring Decimal arithmetic should obtain their
precision through this module instead of modifying the global decimal
context directly.
"""

from __future__ import annotations

from decimal import Context
from decimal import ROUND_HALF_EVEN


# Guard digits used during intermediate calculations.
_GUARD_DIGITS = 10


def create_context(precision: int) -> Context:
    
    if precision < 1:
        raise ValueError(
            "Precision must be at least 1."
        )

    return Context(
        prec=precision + _GUARD_DIGITS,
        rounding=ROUND_HALF_EVEN,
    )