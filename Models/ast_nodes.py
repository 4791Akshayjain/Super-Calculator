
from __future__ import annotations

from abc import ABC
from dataclasses import dataclass

from Models.token_type import TokenType


# ============================================================================
# Base AST Node
# ============================================================================


@dataclass(frozen=True, slots=True)
class ASTNode(ABC):
    """
    Base class for all AST nodes.
    """


# ============================================================================
# Literal Nodes
# ============================================================================


@dataclass(frozen=True, slots=True)
class NumberNode(ASTNode):
    """
    Represents an integer literal.

    Example
    -------
    12345
    """

    value: int


@dataclass(frozen=True, slots=True)
class ConstantNode(ASTNode):
    constant: TokenType

    precision: int | None = None


# ============================================================================
# Unary Operation
# ============================================================================


@dataclass(frozen=True, slots=True)
class UnaryOperationNode(ASTNode):
    """
    Represents a unary operation.

    Examples
    --------
    -5
    √25
    100!
    """

    operator: TokenType
    operand: ASTNode


# ============================================================================
# Binary Operation
# ============================================================================


@dataclass(frozen=True, slots=True)
class BinaryOperationNode(ASTNode):
    """
    Represents a binary operation.

    Examples
    --------
    2 + 3

    4 * 5

    2 ^ 100
    """

    left: ASTNode
    operator: TokenType
    right: ASTNode


# ============================================================================
# Function Call
# ============================================================================


@dataclass(frozen=True, slots=True)
class FunctionCallNode(ASTNode):
    """
    Represents a function call.

    Examples
    --------
    Prime(17)

    GCD(100, 25)

    Fib(1000)
    """

    name: str
    arguments: tuple[ASTNode, ...]