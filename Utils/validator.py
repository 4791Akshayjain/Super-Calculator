from __future__ import annotations

from dataclasses import dataclass
import re

# Maximum number of characters allowed in an input expression.
# (Not the result size.)
MAX_EXPRESSION_LENGTH = 100000


@dataclass(slots=True)
class ValidationResult:
    """Represents the outcome of an input validation."""

    valid: bool
    message: str = ""


class Validator:
    """
    Performs basic validation on user input.
    """


    _allowed_pattern = re.compile(
        r"^[0-9A-Za-z\s+\-*/%^().,\[\]!√πe]*$"
    )

    @staticmethod
    def validate(expression: str) -> ValidationResult:

        if expression is None:
            return ValidationResult(False, "Expression cannot be empty.")

        expression = expression.strip()

        if expression == "":
            return ValidationResult(False, "Expression cannot be empty.")

        if len(expression) > MAX_EXPRESSION_LENGTH:
            return ValidationResult(
                False,
                f"Expression exceeds {MAX_EXPRESSION_LENGTH:,} characters."
            )

        if not Validator._allowed_pattern.fullmatch(expression):
            return ValidationResult(
                False,
                "Expression contains invalid characters."
            )

        result = Validator._check_brackets(expression)
        if not result.valid:
            return result

        return ValidationResult(True)

    @staticmethod
    def _check_brackets(expression: str) -> ValidationResult:
        """
        Check (), [] balance.
        """

        stack = []

        pairs = {
            ')': '(',
            ']': '[',
        }

        opening = set(pairs.values())

        for index, char in enumerate(expression):

            if char in opening:
                stack.append((char, index))

            elif char in pairs:

                if not stack:
                    return ValidationResult(
                        False,
                        f"Unexpected '{char}' at position {index + 1}."
                    )

                top, _ = stack.pop()

                if top != pairs[char]:
                    return ValidationResult(
                        False,
                        f"Mismatched bracket at position {index + 1}."
                    )

        if stack:
            _, position = stack[-1]

            return ValidationResult(
                False,
                f"Missing closing bracket for position {position + 1}."
            )

        return ValidationResult(True)