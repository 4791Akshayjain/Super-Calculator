from __future__ import annotations

import math


def evaluate(node, evaluator):

    radicand = evaluator.evaluate(
        node.radicand
    )

    if node.degree is None:

        return math.sqrt(radicand)

    degree = evaluator.evaluate(
        node.degree
    )

    return radicand ** (1 / degree)