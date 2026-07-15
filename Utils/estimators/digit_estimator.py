from __future__ import annotations

from Models.ast_nodes import (
    ASTNode,
    BinaryOperationNode,
    ConstantNode,
    FunctionCallNode,
    NumberNode,
    UnaryOperationNode,
)
from Models.token_type import TokenType

from Utils.estimators.power import estimate_power_digits
from Utils.estimators.factorial import estimate_factorial_digits
from Utils.estimators.root import (
    estimate_square_root_digits,
    estimate_nth_root_digits,
)
from Utils.estimators.constants import (
    estimate_pi_digits,
    estimate_e_digits,
)


def estimate_digits(node: ASTNode, evaluator) -> int:
    

    if isinstance(node, NumberNode):
        return len(str(abs(node.value)))

    if isinstance(node, ConstantNode):

        precision = node.precision

        if node.constant is TokenType.PI:
            return estimate_pi_digits(
                precision if precision is not None else 1
            )

        if node.constant is TokenType.E:
            return estimate_e_digits(
                precision if precision is not None else 1
            )

    if isinstance(node, UnaryOperationNode):

        if node.operator is TokenType.FACTORIAL:
            operand_value = evaluator.evaluate(node.operand)
            return estimate_factorial_digits(operand_value)

        if node.operator is TokenType.SQUARE_ROOT:
            operand_value = evaluator.evaluate(node.operand)
            return estimate_square_root_digits(operand_value)

    if isinstance(node, BinaryOperationNode):

        if node.operator is TokenType.POWER:
            base = evaluator.evaluate(node.left)
            exponent = evaluator.evaluate(node.right)
            return estimate_power_digits(base, exponent)

        # Addition, subtraction, multiplication, division,
        # integer division and modulus don't blow up in size the
        # way exponentiation and factorial do, so it's cheap and
        # safe to evaluate them directly for estimation purposes.
        result = evaluator.evaluate(node)
        return _digits_of(result)

    if isinstance(node, FunctionCallNode):

        if node.name.lower() == "nthroot":
            radicand = evaluator.evaluate(node.arguments[0])
            degree = evaluator.evaluate(node.arguments[1])
            return estimate_nth_root_digits(radicand, degree)

        # Other functions (e.g. Prime) never produce large
        # results, so direct evaluation is safe.
        result = evaluator.evaluate(node)
        return _digits_of(result)

    raise NotImplementedError(
        f"No estimator available for node type "
        f"{type(node).__name__}."
    )


def _digits_of(value: object) -> int:
    """
    Count the decimal digits in a computed value's textual
    representation, ignoring signs and separators.
    """

    text = str(value)

    return sum(character.isdigit() for character in text)