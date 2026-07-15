"""
engine.parser
=============

Recursive-descent parser for the Super Calculator.

The parser converts a sequence of tokens into an Abstract Syntax Tree
(AST). It performs syntax analysis only.

Grammar (simplified)
--------------------

expression
    -> addition

addition
    -> multiplication (("+" | "-") multiplication)*

multiplication
    -> power (("*" | "/" | "//" | "%") power)*

power
    -> unary ("^" power)?

unary
    -> ("+" | "-" | "√") unary
     | postfix

postfix
    -> primary ("!")*

primary
    -> NUMBER
     | CONSTANT
     | IDENTIFIER "(" arguments ")"
     | "(" expression ")"
"""

from __future__ import annotations

from Models.ast_nodes import (
    ASTNode,
    BinaryOperationNode,
    ConstantNode,
    FunctionCallNode,
    NumberNode,
    UnaryOperationNode,
)
from Models.token import Token
from Models.token_type import TokenType


class Parser:
    """
    Recursive-descent parser.
    """

    def __init__(self, tokens: list[Token]) -> None:
        self._tokens = tokens
        self._position = 0

    def parse(self) -> ASTNode:
        """
        Parse the token stream into an AST.

        Returns
        -------
        ASTNode
            Root node of the parsed expression.

        Raises
        ------
        ValueError
            If extra tokens remain after parsing.
        """

        node = self._expression()

        self._consume(TokenType.EOF)

        return node

    # ============================================================
    # Grammar
    # ============================================================

    def _expression(self) -> ASTNode:
        return self._addition()

    def _addition(self) -> ASTNode:

        node = self._multiplication()

        while self._match(
            TokenType.PLUS,
            TokenType.MINUS,
        ):

            operator = self._previous().token_type

            right = self._multiplication()

            node = BinaryOperationNode(
                left=node,
                operator=operator,
                right=right,
            )

        return node

    def _multiplication(self) -> ASTNode:

        node = self._power()

        while self._match(
            TokenType.MULTIPLY,
            TokenType.DIVIDE,
            TokenType.INTEGER_DIVIDE,
            TokenType.MODULUS,
        ):

            operator = self._previous().token_type

            right = self._power()

            node = BinaryOperationNode(
                left=node,
                operator=operator,
                right=right,
            )

        return node

    def _power(self) -> ASTNode:

        node = self._unary()

        if self._match(TokenType.POWER):

            operator = self._previous().token_type

            right = self._power()

            node = BinaryOperationNode(
                left=node,
                operator=operator,
                right=right,
            )

        return node

    def _unary(self) -> ASTNode:

        if self._match(
            TokenType.PLUS,
            TokenType.MINUS,
            TokenType.SQUARE_ROOT,
        ):

            operator = self._previous().token_type

            operand = self._unary()

            return UnaryOperationNode(
                operator=operator,
                operand=operand,
            )

        return self._postfix()
    def _postfix(self) -> ASTNode:
        """
        Parse postfix operators such as factorial.

        Examples
        --------
        5!
        10!!
        """

        node = self._primary()

        while self._match(TokenType.FACTORIAL):
            operator = self._previous().token_type

            node = UnaryOperationNode(
                operator=operator,
                operand=node,
            )

        return node

    def _primary(self) -> ASTNode:
        """
        Parse literals, constants, function calls and grouped
        expressions.
        """

        # ------------------------------------------------------
        # Integer literal
        # ------------------------------------------------------

        if self._match(TokenType.NUMBER):
            return NumberNode(
                value=self._previous().value,
            )

        # ------------------------------------------------------
        # Constants
        # ------------------------------------------------------

        if self._match(TokenType.PI):
            return self._parse_constant(TokenType.PI)

        if self._match(TokenType.E):
            return self._parse_constant(TokenType.E)

        # ------------------------------------------------------
        # Function call
        # ------------------------------------------------------

        if self._match(TokenType.IDENTIFIER):

            function_name = self._previous().value

            self._consume(
                TokenType.LEFT_PAREN,
                "Expected '(' after function name.",
            )

            arguments: list[ASTNode] = []

            if not self._check(TokenType.RIGHT_PAREN):

                while True:

                    arguments.append(
                        self._expression()
                    )

                    if not self._match(TokenType.COMMA):
                        break

            self._consume(
                TokenType.RIGHT_PAREN,
                "Expected ')' after function arguments.",
            )

            return FunctionCallNode(
                name=function_name,
                arguments=tuple(arguments),
            )

        # ------------------------------------------------------
        # Parenthesized expression
        # ------------------------------------------------------

        if self._match(TokenType.LEFT_PAREN):

            expression = self._expression()

            self._consume(
                TokenType.RIGHT_PAREN,
                "Expected ')'.",
            )

            return expression

        raise ValueError(
            f"Unexpected token {self._peek().token_type.name} "
            f"at position {self._peek().position}."
        )

    # ==========================================================
    # Helper Methods
    # ==========================================================

    def _match(self, *types: TokenType) -> bool:
        """
        Consume the current token if it matches one of the
        supplied token types.
        """

        for token_type in types:

            if self._check(token_type):
                self._advance()
                return True

        return False

    def _consume(
        self,
        token_type: TokenType,
        message: str = "Unexpected token.",
    ) -> Token:
        """
        Consume a required token.
        """

        if self._check(token_type):
            return self._advance()

        raise ValueError(message)

    def _check(
        self,
        token_type: TokenType,
    ) -> bool:
        """
        Check whether the current token has the supplied type.
        """

        if self._is_at_end():
            return token_type is TokenType.EOF

        return self._peek().token_type is token_type

    def _advance(self) -> Token:
        """
        Advance to the next token.
        """

        if not self._is_at_end():
            self._position += 1

        return self._previous()

    def _is_at_end(self) -> bool:
        """
        Determine whether parsing has reached EOF.
        """

        return self._peek().token_type is TokenType.EOF

    def _peek(self) -> Token:
        """
        Return the current token.
        """

        return self._tokens[self._position]

    def _previous(self) -> Token:
        """
        Return the previously consumed token.
        """

        return self._tokens[self._position - 1]
    
    def _parse_constant(
        self,
        constant: TokenType,
    ) -> ConstantNode:
        

        precision = None

        if self._match(TokenType.LEFT_BRACKET):

            number = self._consume(
                TokenType.NUMBER,
                "Expected precision."
            )

            precision = number.value

            self._consume(
                TokenType.RIGHT_BRACKET,
                "Expected ']'."
            )

        return ConstantNode(
            constant=constant,
            precision=precision,
        )