
from __future__ import annotations

from abc import ABC
from abc import abstractmethod

from collections.abc import Iterator


class ConstantGenerator(ABC):
    """
    Base class for arbitrary-precision constant generators.
    """

    @abstractmethod
    def generate(
        self,
        digits: int,
    ) -> Iterator[str]:
        raise NotImplementedError