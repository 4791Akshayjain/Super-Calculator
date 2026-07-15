from __future__ import annotations

from collections.abc import Iterator
from decimal import Decimal, localcontext

from Engine.algorithms.constants.base import ConstantGenerator
from Utils.decimal_context import create_context

_STREAM_CHUNK_SIZE = 1_000_000


class ChudnovskyGenerator(ConstantGenerator):
    """
    Computes pi to arbitrary precision using the Chudnovsky
    algorithm.
    """

    def generate(
        self,
        digits: int,
    ) -> Iterator[str]:
        """
        Yield pi as fixed-size text chunks.
        """

        value = self.compute(digits)

        text = format(value, "f")

        for start in range(0, len(text), _STREAM_CHUNK_SIZE):
            yield text[start:start + _STREAM_CHUNK_SIZE]

    @staticmethod
    def compute(digits: int) -> Decimal:
        """
        Return pi as a Decimal accurate to the requested number
        of significant digits.
        """

        context = create_context(digits)

        with localcontext(context):

            constant_term = 426880 * Decimal(10005).sqrt()

            multinomial = Decimal(1)
            linear_term = Decimal(13591409)
            exponential_term = Decimal(1)
            series_sum = linear_term

            k = Decimal(6)

            # Each iteration contributes roughly 14 correct
            # digits, so this comfortably covers the requested
            # precision plus guard digits.
            iterations = digits // 14 + 2

            for i in range(1, iterations):

                multinomial *= (k ** 3 - 16 * k)
                multinomial /= Decimal(i) ** 3

                linear_term += 545140134
                exponential_term *= -262537412640768000

                series_sum += (
                    multinomial * linear_term / exponential_term
                )

                k += 12

            pi = constant_term / series_sum

        return pi