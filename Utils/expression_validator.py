from __future__ import annotations

from config import MAX_EXPRESSION_LENGTH


def validate_expression(expression: str) -> None:
    expression = expression.strip()

    if not expression:
        raise ValueError("Expression cannot be empty.")

    if len(expression) > MAX_EXPRESSION_LENGTH:
        raise ValueError(
            f"Expression exceeds the maximum length of "
            f"{MAX_EXPRESSION_LENGTH:,} characters."
        )

    _validate_parentheses(expression)


def _validate_parentheses(expression: str) -> None:


    balance = 0

    for character in expression:

        if character == "(":
            balance += 1

        elif character == ")":

            balance -= 1

            if balance < 0:
                raise ValueError(
                    "Closing parenthesis found before opening parenthesis."
                )

    if balance != 0:
        raise ValueError("Mismatched parentheses detected.")