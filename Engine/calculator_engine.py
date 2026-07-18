from __future__ import annotations

import sys

sys.set_int_max_str_digits(0)  # Disable Python's default int->str
                                # conversion limit; MAX_RESULT_DIGITS
                                # is this app's own governor.

from Engine.evaluator import Evaluator
from Engine.operation_registry import OperationRegistry
from Engine.parser import Parser
from Engine.tokenizer import Tokenizer

from Models.calculation_request import CalculationRequest
from Models.calculation_result import CalculationResult

from Utils.estimators.digit_estimator import estimate_digits
from Utils.expression_validator import validate_expression
from Utils.file_manager import save_result
from Utils.file_opener import open_file
from Utils.numeric_validator import validate_result_digit_limit
from Utils.result_formatter import format_result
from Utils.timer import Timer


class CalculatorEngine:
    """
    Main calculation engine.
    """

    def __init__(self) -> None:
        self._registry = OperationRegistry()
        self._register_operations()
        self._evaluator = Evaluator(self._registry)

    def calculate(self, request: CalculationRequest) -> CalculationResult:
        validate_expression(request.expression)

        with Timer() as timer:
            tokenizer = Tokenizer(request.expression)
            tokens = tokenizer.tokenize()

            parser = Parser(tokens)
            ast = parser.parse()

            digit_count = estimate_digits(ast, self._evaluator)
            validate_result_digit_limit(digit_count)

            value = self._evaluator.evaluate(ast)

        result_stream = format_result(value)

        output_path = save_result(
            filename=request.expression,
            content=result_stream,
        )

        open_file(output_path, digit_count)

        return CalculationResult(
            success=True,
            digit_count=digit_count,
            execution_time=timer.elapsed_time,
            output_file=output_path,
            error_message=None,
        )

    def _register_operations(self) -> None:
        from Engine.evaluators.add import add
        from Engine.evaluators.subtract import subtract
        from Engine.evaluators.multiply import multiply
        from Engine.evaluators.divide import divide
        from Engine.evaluators.integer_divide import integer_divide
        from Engine.evaluators.modulus import modulus
        from Engine.evaluators.power import power
        from Engine.evaluators.factorial import factorial
        from Engine.evaluators.sqrt import sqrt
        from Engine.evaluators.nth_root import nth_root
        from Engine.evaluators.prime import is_prime
        from Engine.evaluators.identity import identity
        from Engine.evaluators.negate import negate

        from Engine.algorithms.constants.chudnovsky import ChudnovskyGenerator
        from Engine.algorithms.constants.euler import EulerGenerator

        from Models.token_type import TokenType
        from config import DEFAULT_CONSTANT_PRECISION

        self._registry.register_binary(TokenType.PLUS, add)
        self._registry.register_binary(TokenType.MINUS, subtract)
        self._registry.register_binary(TokenType.MULTIPLY, multiply)
        self._registry.register_binary(TokenType.DIVIDE, divide)
        self._registry.register_binary(TokenType.INTEGER_DIVIDE, integer_divide)
        self._registry.register_binary(TokenType.MODULUS, modulus)
        self._registry.register_binary(TokenType.POWER, power)

        self._registry.register_unary(TokenType.FACTORIAL, factorial)
        self._registry.register_unary(TokenType.SQUARE_ROOT, sqrt)
        self._registry.register_unary(TokenType.PLUS, identity)
        self._registry.register_unary(TokenType.MINUS, negate)

        def compute_pi(precision: int = DEFAULT_CONSTANT_PRECISION):
            return ChudnovskyGenerator.compute(precision)

        def compute_e(precision: int = DEFAULT_CONSTANT_PRECISION):
            return EulerGenerator.compute(precision)

        self._registry.register_unary(TokenType.PI, compute_pi)
        self._registry.register_unary(TokenType.E, compute_e)

        self._registry.register_function("Prime", is_prime)
        self._registry.register_function("NthRoot", nth_root)