from __future__ import annotations

from Models.token import Token, TokenType

from Models.ast_nodes import (
    ASTNode,
    NumberNode,
    ConstantNode,
    UnaryNode,
    BinaryNode,
    FunctionNode,
    RootNode,
    FactorialNode,
    Operator,
)


class Parser:

    def __init__(self, tokens: list[Token]):

        self.tokens = tokens

        self.position = 0

    # =====================================================
    # Public Entry
    # =====================================================

    def parse(self) -> ASTNode:

        """
        Parse the complete token stream.
        """

        node = self.parse_expression()

        self.expect(TokenType.EOF)

        return node

    # Navigation Helpers


    def current(self) -> Token:

        return self.tokens[self.position]

    def previous(self) -> Token:

        return self.tokens[self.position - 1]

    def advance(self) -> Token:

        token = self.current()

        if self.position < len(self.tokens) - 1:
            self.position += 1

        return token

    def check(self, token_type: TokenType) -> bool:

        return self.current().type == token_type

    def match(self, *token_types: TokenType) -> bool:

        if self.current().type in token_types:

            self.advance()

            return True

        return False

    def expect(self, token_type: TokenType) -> Token:

        token = self.current()

        if token.type != token_type:

            raise SyntaxError(
                f"Expected {token_type.name} "
                f"but found {token.type.name} "
                f"at position {token.position}"
            )

        self.advance()

        return token

   # Grammar


    def parse_expression(self) -> ASTNode:



        return self.parse_addition()

     # -----------------------------------------------------

    def parse_addition(self) -> ASTNode:
        node = self.parse_multiplication()

        while True:

            if self.match(TokenType.PLUS):

                node = BinaryNode(
                    operator=Operator.ADD,
                    left=node,
                    right=self.parse_multiplication(),
                )

            elif self.match(TokenType.MINUS):

                node = BinaryNode(
                    operator=Operator.SUBTRACT,
                    left=node,
                    right=self.parse_multiplication(),
                )

            else:
                break

        return node

    # -----------------------------------------------------

    def parse_multiplication(self) -> ASTNode:

        node = self.parse_power()

        while True:

            if self.match(TokenType.MULTIPLY):

                node = BinaryNode(
                    operator=Operator.MULTIPLY,
                    left=node,
                    right=self.parse_power(),
                )

            elif self.match(TokenType.DIVIDE):

                node = BinaryNode(
                    operator=Operator.DIVIDE,
                    left=node,
                    right=self.parse_power(),
                )

            elif self.match(TokenType.INTEGER_DIVIDE):

                node = BinaryNode(
                    operator=Operator.INTEGER_DIVIDE,
                    left=node,
                    right=self.parse_power(),
                )

            elif self.match(TokenType.MODULO):

                node = BinaryNode(
                    operator=Operator.MODULO,
                    left=node,
                    right=self.parse_power(),
                )

            else:
                break

        return node
        # -----------------------------------------------------

    def parse_power(self) -> ASTNode:

        left = self.parse_factorial()

        if self.match(TokenType.POWER):

            right = self.parse_power()

            return BinaryNode(
                operator=Operator.POWER,
                left=left,
                right=right,
            )

        return left

    # -----------------------------------------------------

    def parse_factorial(self) -> ASTNode:
        node = self.parse_unary()

        while self.match(TokenType.FACTORIAL):

            node = FactorialNode(
                operand=node
            )

        return node
        # -----------------------------------------------------

    def parse_unary(self) -> ASTNode:
        if self.match(TokenType.PLUS):

            return self.parse_unary()

        if self.match(TokenType.MINUS):

            return UnaryNode(
                operator=Operator.NEGATE,
                operand=self.parse_unary(),
            )

        return self.parse_root()

    # -----------------------------------------------------

    def parse_root(self) -> ASTNode:

        if self.match(TokenType.ROOT):

            return RootNode(
                degree=None,
                radicand=self.parse_power(),
            )

        node = self.parse_primary()

        # 5√32

        if self.match(TokenType.ROOT):

            return RootNode(
                degree=node,
                radicand=self.parse_power()
            )

        return node

    # -----------------------------------------------------

    def parse_primary(self) -> ASTNode:
 

        token = self.current()

        # ---------------------------------------------
        # NUMBER
        # ---------------------------------------------

        if self.match(TokenType.NUMBER):

            return NumberNode(
                value=int(token.value)
            )

        # ---------------------------------------------
        # IDENTIFIER
        # ---------------------------------------------

        if self.match(TokenType.IDENTIFIER):

            name = token.value

            # -----------------------------------------
            # Constants
            # -----------------------------------------

            if name in ("π", "pi", "PI", "Pi", "e"):

                precision = None

                if self.match(TokenType.LBRACKET):

                    precision = self.parse_expression()

                    self.expect(TokenType.RBRACKET)

                return ConstantNode(
                    name=name,
                    precision=precision,
                )

            # -----------------------------------------
            # Function
            # -----------------------------------------

            if self.match(TokenType.LPAREN):

                arguments = []

                if not self.check(TokenType.RPAREN):

                    while True:

                        arguments.append(
                            self.parse_expression()
                        )

                        if not self.match(TokenType.COMMA):
                            break

                self.expect(TokenType.RPAREN)

                return FunctionNode(
                    name=name,
                    arguments=arguments,
                )

            raise SyntaxError(
                f"Unexpected identifier '{name}'"
            )

        # ---------------------------------------------
        # Parenthesized Expression
        # ---------------------------------------------

        if self.match(TokenType.LPAREN):

            node = self.parse_expression()

            self.expect(TokenType.RPAREN)

            return node

        # ---------------------------------------------
        # Error
        # ---------------------------------------------

        raise SyntaxError(
            f"Unexpected token "
            f"{self.current().type.name} "
            f"at position "
            f"{self.current().position}"
        )