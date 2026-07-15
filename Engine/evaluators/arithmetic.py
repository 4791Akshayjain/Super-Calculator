from __future__ import annotations

from models.ast_nodes import *

def evaluate_number(node):

    return node.value


def evaluate_unary(node, evaluator):

    value = evaluator.evaluate(node.operand)

    if node.operator == Operator.NEGATE:

        return -value

    return value


def evaluate_binary(node, evaluator):

    left = evaluator.evaluate(node.left)

    right = evaluator.evaluate(node.right)

    if node.operator == Operator.ADD:
        return left + right

    if node.operator == Operator.SUBTRACT:
        return left - right

    if node.operator == Operator.MULTIPLY:
        return left * right

    if node.operator == Operator.DIVIDE:
        return left / right

    if node.operator == Operator.INTEGER_DIVIDE:
        return left // right

    if node.operator == Operator.MODULO:
        return left % right

    if node.operator == Operator.POWER:
        return pow(left, right)

    raise ValueError(
        f"Unknown operator {node.operator}"
    )