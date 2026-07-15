from __future__ import annotations

from collections.abc import Iterator
from decimal import Decimal, localcontext

from Engine.algorithms.constants.base import ConstantGenerator
from Utils.decimal_context import create_context

_STREAM_CHUNK_SIZE = 1_000_000


class EulerGenerator(ConstantGenerator):
    """
    Computes Euler's number (e) to arbitrary precision using its
    Taylor series expansion: e = sum(1/n!) for n = 0 to infinity.
    """

    def generate(
        self,
        digits: int,
    ) -> Iterator[str]:
        """
        Yield e as fixed-size text chunks.
        """

        value = self.compute(digits)

        text = format(value, "f")

        for start in range(0, len(text), _STREAM_CHUNK_SIZE):
            yield text[start:start + _STREAM_CHUNK_SIZE]

    @staticmethod
    def compute(digits: int) -> Decimal:
        """
        Return e as a Decimal accurate to the requested number of
        significant digits.
        """

        context = create_context(digits)

        with localcontext(context):

            tolerance = Decimal(1).scaleb(-context.prec)

            total = Decimal(0)
            factorial = Decimal(1)
            n = 0

            while True:

                term = Decimal(1) / factorial

                total += term

                if term < tolerance:
                    break

                n += 1
                factorial *= n

        return total