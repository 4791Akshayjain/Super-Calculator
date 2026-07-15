from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from Models.token_type import TokenType


@dataclass(frozen=True, slots=True)
class Token:

    token_type: TokenType
    value: Any | None
    lexeme: str
    position: int

    def __str__(self) -> str:
        return (
            f"Token("
            f"type={self.token_type.name}, "
            f"value={self.value!r}, "
            f"lexeme={self.lexeme!r}, "
            f"position={self.position}"
            f")"
        )

    __repr__ = __str__