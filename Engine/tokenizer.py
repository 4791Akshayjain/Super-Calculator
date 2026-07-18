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
        tokens: list[Token] = []

        while self._position < self._length:
            character = self._current_character()

            if character.isspace():
                self._advance()
                continue

            if character.isdigit():
                tokens.append(self._read_number())
                continue

            # π is unambiguously the constant -- it never appears
            # as part of a longer identifier.
            if character == "π":
                tokens.append(Token(TokenType.PI, None, "π", self._position))
                self._advance()
                continue

            # A bare 'e' is Euler's constant. If it's immediately
            # followed by more letters/digits/underscore, treat it
            # as the start of a regular identifier instead (so a
            # future function like "exp(...)" still works).
            if character == "e" and not self._identifier_continues():
                tokens.append(Token(TokenType.E, None, "e", self._position))
                self._advance()
                continue

            if character.isalpha():
                tokens.append(self._read_identifier())
                continue

            if character == "/" and self._peek() == "/":
                tokens.append(Token(TokenType.INTEGER_DIVIDE, None, "//", self._position))
                self._advance()
                self._advance()
                continue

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
                tokens.append(Token(single_tokens[character], None, character, self._position))
                self._advance()
                continue

            raise ValueError(f"Unexpected character '{character}' at position {self._position}.")

        tokens.append(Token(TokenType.EOF, None, "", self._position))
        return tokens

    def _read_number(self) -> Token:
        start = self._position
        while self._position < self._length and self._current_character().isdigit():
            self._advance()
        lexeme = self._expression[start:self._position]
        return Token(TokenType.NUMBER, int(lexeme), lexeme, start)

    def _read_identifier(self) -> Token:
        start = self._position
        while (
            self._position < self._length
            and (self._current_character().isalnum() or self._current_character() == "_")
        ):
            self._advance()
        lexeme = self._expression[start:self._position]
        return Token(TokenType.IDENTIFIER, lexeme, lexeme, start)

    def _identifier_continues(self) -> bool:
        next_character = self._peek()
        return next_character is not None and (
            next_character.isalnum() or next_character == "_"
        )

    def _current_character(self) -> str:
        return self._expression[self._position]

    def _peek(self) -> str | None:
        if self._position + 1 >= self._length:
            return None
        return self._expression[self._position + 1]

    def _advance(self) -> None:
        self._position += 1