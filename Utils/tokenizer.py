"""
tokenizer.py
------------

Tokenizer for Super Calculator.
"""

from __future__ import annotations

from Models.token import Token, TokenType


class Tokenizer:

    def __init__(self, expression: str):

        self.expression = expression

        self.position = 0

        self.length = len(expression)

    def tokenize(self) -> list[Token]:

        tokens: list[Token] = []

        while self.position < self.length:

            current = self.expression[self.position]

            if current.isspace():
                self.position += 1
                continue

            if current.isdigit():
                tokens.append(self._number())
                continue

            if current.isalpha() or current == "π":
                tokens.append(self._identifier())
                continue

            if current == "+":
                tokens.append(Token(TokenType.PLUS, "+", self.position))

            elif current == "-":
                tokens.append(Token(TokenType.MINUS, "-", self.position))

            elif current == "*":
                tokens.append(Token(TokenType.MULTIPLY, "*", self.position))

            elif current == "%":
                tokens.append(Token(TokenType.MODULO, "%", self.position))

            elif current == "^":
                tokens.append(Token(TokenType.POWER, "^", self.position))

            elif current == "!":
                tokens.append(Token(TokenType.FACTORIAL, "!", self.position))

            elif current == "(":
                tokens.append(Token(TokenType.LPAREN, "(", self.position))

            elif current == ")":
                tokens.append(Token(TokenType.RPAREN, ")", self.position))

            elif current == "[":
                tokens.append(Token(TokenType.LBRACKET, "[", self.position))

            elif current == "]":
                tokens.append(Token(TokenType.RBRACKET, "]", self.position))

            elif current == ",":
                tokens.append(Token(TokenType.COMMA, ",", self.position))

            elif current == "√":
                tokens.append(Token(TokenType.ROOT, "√", self.position))

            elif current == "/":

                if (
                    self.position + 1 < self.length
                    and self.expression[self.position + 1] == "/"
                ):

                    tokens.append(
                        Token(
                            TokenType.INTEGER_DIVIDE,
                            "//",
                            self.position,
                        )
                    )

                    self.position += 1

                else:

                    tokens.append(
                        Token(
                            TokenType.DIVIDE,
                            "/",
                            self.position,
                        )
                    )

            else:

                raise ValueError(
                    f"Unexpected character '{current}' "
                    f"at position {self.position + 1}"
                )

            self.position += 1

        tokens.append(Token(TokenType.EOF, "", self.position))

        return tokens

    def _number(self) -> Token:

        start = self.position

        while (
            self.position < self.length
            and self.expression[self.position].isdigit()
        ):
            self.position += 1

        return Token(
            TokenType.NUMBER,
            self.expression[start:self.position],
            start,
        )

    def _identifier(self) -> Token:

        start = self.position

        while (
            self.position < self.length
            and (
                self.expression[self.position].isalnum()
                or self.expression[self.position] == "_"
                or self.expression[self.position] == "π"
            )
        ):
            self.position += 1

        return Token(
            TokenType.IDENTIFIER,
            self.expression[start:self.position],
            start,
        )