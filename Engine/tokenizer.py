from __future__ import annotations

from Models.token import Token
from Models.token_type import TokenType


class Tokenizer:
    """Converts a mathematical expression into tokens."""

    def __init__(self, expression: str) -> None:
        self._expression = expression
        self._length = len(expression)
        self._position = 0

    def tokenize(self) -> list[Token]:
        """Tokenize the entire expression."""

        tokens: list[Token] = []

        while self._position < self._length:

            character = self._current_character()

            # Ignore whitespace
            if character.isspace():
                self._advance()
                continue

            # Integer
            if character.isdigit():
                tokens.append(self._read_number())
                continue

            # Identifier
            if character.isalpha():
                tokens.append(self._read_identifier())
                continue

            # π
            if character == "π":
                tokens.append(
                    Token(
                        token_type=TokenType.PI,
                        value=None,
                        lexeme="π",
                        position=self._position,
                    )
                )
                self._advance()
                continue

            # e
            if character == "e":
                tokens.append(
                    Token(
                        token_type=TokenType.E,
                        value=None,
                        lexeme="e",
                        position=self._position,
                    )
                )
                self._advance()
                continue

            # Integer division //
            if (
                character == "/"
                and self._peek() == "/"
            ):
                tokens.append(
                    Token(
                        token_type=TokenType.INTEGER_DIVIDE,
                        value=None,
                        lexeme="//",
                        position=self._position,
                    )
                )
                self._advance()
                self._advance()
                continue

            # Single-character operators
            single_tokens = {
                "+": TokenType.PLUS,
                "-": TokenType.MINUS,
                "*": TokenType.MULTIPLY,
                "/": TokenType.DIVIDE,
                "%": TokenType.MODULUS,
                "^": TokenType.POWER,
                "!": TokenType.FACTORIAL,
                "(": TokenType.LEFT_PAREN,
                ")": TokenType.RIGHT_PAREN,
                "[": TokenType.LEFT_BRACKET,
                "]": TokenType.RIGHT_BRACKET,
                ",": TokenType.COMMA,
                "√": TokenType.SQUARE_ROOT,
            }

            if character in single_tokens:
                tokens.append(
                    Token(
                        token_type=single_tokens[character],
                        value=None,
                        lexeme=character,
                        position=self._position,
                    )
                )

                self._advance()
                continue

            raise ValueError(
                f"Unexpected character '{character}' "
                f"at position {self._position}."
            )

        tokens.append(
            Token(
                token_type=TokenType.EOF,
                value=None,
                lexeme="",
                position=self._position,
            )
        )

        return tokens

    # ==========================================================
    # Private Helpers
    # ==========================================================

    def _read_number(self) -> Token:

        start = self._position

        while (
            self._position < self._length
            and self._current_character().isdigit()
        ):
            self._advance()

        lexeme = self._expression[start:self._position]

        return Token(
            token_type=TokenType.NUMBER,
            value=int(lexeme),
            lexeme=lexeme,
            position=start,
        )

    def _read_identifier(self) -> Token:

        start = self._position

        while (
            self._position < self._length
            and (
                self._current_character().isalnum()
                or self._current_character() == "_"
            )
        ):
            self._advance()

        lexeme = self._expression[start:self._position]

        return Token(
            token_type=TokenType.IDENTIFIER,
            value=lexeme,
            lexeme=lexeme,
            position=start,
        )

    def _current_character(self) -> str:
        return self._expression[self._position]

    def _peek(self) -> str | None:
      

        if self._position + 1 >= self._length:
            return None

        return self._expression[self._position + 1]

    def _advance(self) -> None:
        self._position += 1