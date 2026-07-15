from __future__ import annotations

from collections.abc import Callable
from typing import Any

from Models.token_type import TokenType


class OperationRegistry:
    

    def __init__(self) -> None:
        self._binary_operations: dict[
            TokenType,
            Callable[..., Any],
        ] = {}

        self._unary_operations: dict[
            TokenType,
            Callable[..., Any],
        ] = {}

        self._functions: dict[
            str,
            Callable[..., Any],
        ] = {}

    # ==========================================================
    # Binary Operations
    # ==========================================================

    def register_binary(
        self,
        operator: TokenType,
        implementation: Callable[..., Any],
    ) -> None:
        

        self._binary_operations[operator] = implementation

    def get_binary(
        self,
        operator: TokenType,
    ) -> Callable[..., Any]:
      

        try:
            return self._binary_operations[operator]

        except KeyError as exc:
            raise KeyError(
                f"No binary operation registered for "
                f"{operator.name}."
            ) from exc

    # ==========================================================
    # Unary Operations
    # ==========================================================

    def register_unary(
        self,
        operator: TokenType,
        implementation: Callable[..., Any],
    ) -> None:
        """
        Register a unary operation.
        """

        self._unary_operations[operator] = implementation

    def get_unary(
        self,
        operator: TokenType,
    ) -> Callable[..., Any]:
        """
        Retrieve a unary operation.
        """

        try:
            return self._unary_operations[operator]

        except KeyError as exc:
            raise KeyError(
                f"No unary operation registered for "
                f"{operator.name}."
            ) from exc

    # ==========================================================
    # Functions
    # ==========================================================

    def register_function(
        self,
        name: str,
        implementation: Callable[..., Any],
    ) -> None:
      

        self._functions[name.lower()] = implementation

    def get_function(
        self,
        name: str,
    ) -> Callable[..., Any]:
       

        key = name.lower()

        try:
            return self._functions[key]

        except KeyError as exc:
            raise KeyError(
                f"Function '{name}' is not registered."
            ) from exc

    # ==========================================================
    # Utility Methods
    # ==========================================================

    def has_binary(
        self,
        operator: TokenType,
    ) -> bool:
        #Return True if a binary operator is registered.

        return operator in self._binary_operations

    def has_unary(
        self,
        operator: TokenType,
    ) -> bool:
        #Return True if a unary operator is registered.

        return operator in self._unary_operations

    def has_function(
        self,
        name: str,
    ) -> bool:
        #Return True if a function is registered.

        return name.lower() in self._functions