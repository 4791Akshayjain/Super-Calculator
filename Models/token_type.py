

from __future__ import annotations

from enum import Enum, auto


class TokenType(Enum):
    """
    Enumeration of all token types supported by Super Calculator.

    These token types are consumed by the parser to build the
    Abstract Syntax Tree (AST).
    """

    # ==========================================================
    # Literals
    # ==========================================================

    NUMBER = auto()

    # ==========================================================
    # Mathematical Constants
    # ==========================================================

    PI = auto()
    E = auto()

    # ==========================================================
    # Arithmetic Operators
    # ==========================================================

    PLUS = auto()
    MINUS = auto()
    MULTIPLY = auto()
    DIVIDE = auto()
    INTEGER_DIVIDE = auto()
    MODULUS = auto()
    POWER = auto()

    # ==========================================================
    # Unary Operators
    # ==========================================================

    FACTORIAL = auto()
    SQUARE_ROOT = auto()

    # ==========================================================
    # Grouping Symbols
    # ==========================================================

    LEFT_PAREN = auto()
    RIGHT_PAREN = auto()

    LEFT_BRACKET = auto()
    RIGHT_BRACKET = auto()

    # ==========================================================
    # Separators
    # ==========================================================

    COMMA = auto()

    # ==========================================================
    # Identifiers
    # ==========================================================

    IDENTIFIER = auto()

    # ==========================================================
    # End Of Input
    # ==========================================================

    EOF = auto()
