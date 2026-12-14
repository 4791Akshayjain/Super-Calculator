from __future__ import annotations

import sys

sys.set_int_max_str_digits(0)  # Disable Python's default int->str
                                # conversion limit; MAX_RESULT_DIGITS
                                # is this app's own governor.

from collections.abc import Callable
from datetime import datetime
from itertools import chain
from pathlib import Path
from time import perf_counter

from Engine.evaluator import Evaluator
from Engine.operation_registry import OperationRegistry
from Engine.parser import Parser
from Engine.tokenizer import Tokenizer

from Models.batch_result import BatchResult
from Models.calculation_request import CalculationRequest
from Models.calculation_result import CalculationResult

from Utils.error_formatter import format_error
from Utils.estimators.digit_estimator import estimate_digits
from Utils.expression_validator import validate_expression
from Utils.file_manager import (
    create_solution_file,
    save_result,
    save_result_to,
)
from Utils.file_opener import open_file
from Utils.numeric_validator import validate_result_digit_limit
from Utils.problem_file_reader import read_problems
from Utils.result_formatter import format_result
from Utils.timer import Timer

from config import RESULT_HEADER_SEPARATOR, TIMESTAMP_FORMAT

# Called as progress(position, total, expression) before each problem
# of a problem file is solved.
ProgressCallback = Callable[[int, int, str], None]

# Answers up to this many digits are written on the same line as
# their "Answer" label; longer ones start on their own line.
_INLINE_ANSWER_MAX_DIGITS = 60

_PROBLEM_SEPARATOR = "-" * 80


class CalculatorEngine:
    """
    Main calculation engine.
    """

    def __init__(self) -> None:
        self._registry = OperationRegistry()
        self._register_operations()
        self._evaluator = Evaluator(self._registry)

    def calculate(self, request: CalculationRequest) -> CalculationResult:
        with Timer() as timer:
            value, digit_count = self._evaluate_expression(
                request.expression
            )

        # Pull the first chunk now, so an unsupported result type fails
        # here instead of after an empty file has been created.
        chunks = iter(format_result(value))
        result_stream = chain((next(chunks),), chunks)

        if request.output_path is not None:
            output_path = save_result_to(
                request.output_path,
                result_stream,
            )
        else:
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

    def calculate_file(
        self,
        problem_file: Path,
        progress: ProgressCallback | None = None,
    ) -> BatchResult:
        """
        Solve every problem in a text file (one problem per line) and
        write the answers to a new "<name>_solution.txt" file.

        A problem that cannot be solved is reported in the solution
        file and does not stop the remaining problems.
        """

        problem_file = Path(problem_file)

        problems = read_problems(problem_file)
        total = len(problems)

        output_path, handle = create_solution_file(problem_file)

        solved = 0
        failed = 0
        total_digits = 0

        started = perf_counter()

        with handle:

            handle.write(self._solution_header(problem_file))

            for position, problem in enumerate(problems, start=1):

                if progress is not None:
                    progress(position, total, problem.expression)

                handle.write(f"{_PROBLEM_SEPARATOR}\n")
                handle.write(
                    f"Problem {position}  (line {problem.line_number})\n"
                )
                handle.write(f"Expression : {problem.expression}\n")

                try:
                    with Timer() as problem_timer:
                        value, digit_count = self._evaluate_expression(
                            problem.expression
                        )

                    # Pull the first chunk now, so an unsupported
                    # result type is reported as this problem's error
                    # instead of aborting the whole file half-written.
                    chunks = iter(format_result(value))
                    first_chunk = next(chunks)

                except Exception as exc:
                    failed += 1
                    handle.write(f"Error      : {format_error(exc)}\n")
                    continue

                solved += 1
                total_digits += digit_count

                if digit_count <= _INLINE_ANSWER_MAX_DIGITS:
                    handle.write("Answer     : ")
                else:
                    handle.write("Answer     :\n")

                handle.write(first_chunk)

                for chunk in chunks:
                    handle.write(chunk)

                handle.write("\n")

                if not isinstance(value, bool):
                    handle.write(f"Digits     : {digit_count:,}\n")

                handle.write(
                    f"Time       : {problem_timer.elapsed_time:.6f} s\n"
                )

                # Release a potentially huge answer before the next
                # problem is evaluated.
                del value, chunks

            elapsed = perf_counter() - started

            handle.write(f"{RESULT_HEADER_SEPARATOR}\n")
            handle.write(
                f"Solved {solved} of {total} problem(s)"
                + (f", {failed} failed" if failed else "")
                + f" in {elapsed:.6f} s\n"
            )

        open_file(output_path, total_digits)

        return BatchResult(
            input_file=problem_file,
            output_file=output_path,
            total=total,
            solved=solved,
            failed=failed,
            execution_time=elapsed,
            total_digits=total_digits,
        )

    # ==========================================================
    # Internal
    # ==========================================================

    def _evaluate_expression(
        self,
        expression: str,
    ) -> tuple[object, int]:
        """
        Validate, parse and evaluate one expression.

        Returns
        -------
        tuple[object, int]
            The value and its (estimated) number of digits.
        """

        validate_expression(expression)

        tokens = Tokenizer(expression).tokenize()

        ast = Parser(tokens).parse()

        digit_count = estimate_digits(ast, self._evaluator)
        validate_result_digit_limit(digit_count)

        value = self._evaluator.evaluate(ast)

        return value, digit_count

    @staticmethod
    def _solution_header(problem_file: Path) -> str:

        timestamp = datetime.now().strftime(TIMESTAMP_FORMAT)

        return (
            "Super Calculator - Solutions\n"
            f"Problem file : {problem_file.name}\n"
            f"Solved on    : {timestamp}\n"
            f"{RESULT_HEADER_SEPARATOR}\n"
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
