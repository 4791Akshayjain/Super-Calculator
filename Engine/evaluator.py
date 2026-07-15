

from __future__ import annotations

from Models.ast_nodes import (
    ASTNode,
    BinaryOperationNode,
    ConstantNode,
    FunctionCallNode,
    NumberNode,
    UnaryOperationNode,
)

from Engine.operation_registry import OperationRegistry


class Evaluator:
    """
    Evaluates an AST.

    Mathematical operations are delegated to the
    OperationRegistry.
    """

    def __init__(
        self,
        registry: OperationRegistry,
    ) -> None:

        self._registry = registry

    # ==========================================================
    # Public API
    # ==========================================================

    def evaluate(
        self,
        node: ASTNode,
    ):
        """
        Evaluate an AST node.

        Parameters
        ----------
        node:
            AST node.

        Returns
        -------
        Any
            Result of the evaluation.
        """

        if isinstance(node, NumberNode):
            return node.value

        if isinstance(node, ConstantNode):
            return self._evaluate_constant(node)

        if isinstance(node, UnaryOperationNode):
            return self._evaluate_unary(node)

        if isinstance(node, BinaryOperationNode):
            return self._evaluate_binary(node)

        if isinstance(node, FunctionCallNode):
            return self._evaluate_function(node)

        raise TypeError(
            f"Unsupported AST node: "
            f"{type(node).__name__}"
        )

    # ==========================================================
    # Internal Evaluation
    # ==========================================================

    def _evaluate_unary(
        self,
        node: UnaryOperationNode,
    ):

        operand = self.evaluate(
            node.operand
        )

        operation = self._registry.get_unary(
            node.operator
        )

        return operation(
            operand
        )

    def _evaluate_binary(
        self,
        node: BinaryOperationNode,
    ):

        left = self.evaluate(
            node.left
        )

        right = self.evaluate(
            node.right
        )

        operation = self._registry.get_binary(
            node.operator
        )

        return operation(
            left,
            right,
        )
    
    def _evaluate_constant(
        self,
        node: ConstantNode,
    ):
        """
        Evaluate a mathematical constant.

        Parameters
        ----------
        node:
            Constant AST node.

        Returns
        -------
        Any
            The constant value produced by the registered
            implementation.
        """

        operation = self._registry.get_unary(
            node.constant
        )

        if node.precision is None:
            return operation()

        return operation(node.precision)

    def _evaluate_function(
        self,
        node: FunctionCallNode,
    ):
        """
        Evaluate a function call.

        Parameters
        ----------
        node:
            Function call AST node.

        Returns
        -------
        Any
            Result returned by the registered function.
        """

        function = self._registry.get_function(
            node.name
        )

        arguments = [
            self.evaluate(argument)
            for argument in node.arguments
        ]

        return function(*arguments)