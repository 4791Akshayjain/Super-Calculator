"""
utils.generators.integer_generator
==================================

Provides a streaming generator for integer values.

The generator yields fixed-size chunks of the integer's decimal
representation, allowing large results to be written to disk without
constructing multiple large intermediate strings.

This module performs formatting only.
"""

from __future__ import annotations

from collections.abc import Iterator


def generate_integer(
    value: int,
    chunk_size: int = 1_000_000,
) -> Iterator[str]:
    """
    Yield an integer as fixed-size text chunks.

    Parameters
    ----------
    value:
        Integer to stream.

    chunk_size:
        Maximum number of characters yielded per chunk.

    Yields
    ------
    str
        Consecutive chunks of the integer representation.

    Raises
    ------
    ValueError
        If chunk_size is less than 1.
    """

    if chunk_size < 1:
        raise ValueError(
            "chunk_size must be at least 1."
        )

    text = str(value)

    for start in range(0, len(text), chunk_size):
        yield text[start:start + chunk_size]