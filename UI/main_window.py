from __future__ import annotations

import os
from collections.abc import Callable
from pathlib import Path
from typing import Any

from PySide6.QtCore import Qt
from PySide6.QtGui import QCloseEvent, QFont, QFontDatabase
from PySide6.QtWidgets import (
    QFileDialog,
    QGridLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QMessageBox,
    QProgressBar,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

from config import (
    DEFAULT_FONT_SIZE,
    FILE_DIALOG_FILTER,
    MIN_WINDOW_HEIGHT,
    MIN_WINDOW_WIDTH,
    OUTPUT_FILE_EXTENSION,
    RESULTS_FOLDER,
    STATUS_FONT_SIZE,
    TITLE_FONT_SIZE,
    WINDOW_HEIGHT,
    WINDOW_WIDTH,
)

from Engine.calculator_engine import CalculatorEngine

from Models.batch_result import BatchResult
from Models.calculation_request import CalculationRequest
from Models.calculation_result import CalculationResult

from UI.expression_edit import ExpressionEdit
from UI.task_runner import ProgressEmitter, TaskRunner

from Utils.file_manager import copy_result, ensure_results_directory
from Utils.filename_utils import sanitize_filename


# Symbol buttons:
# (button label, text inserted, characters to move the cursor back
#  afterwards, tooltip)
_SYMBOL_BUTTONS: tuple[tuple[str, str, int, str], ...] = (
    ("π", "π", 0, "Pi. Add a precision in brackets, e.g. π[1000]"),
    ("e", "e", 0, "Euler's number. Add a precision in brackets, e.g. e[1000]"),
    ("^", "^", 0, "Power, e.g. 2^100"),
    ("√", "√", 0, "Square root, e.g. √144"),
    ("n!", "!", 0, "Factorial, e.g. 100!"),
    ("%", "%", 0, "Modulus (remainder), e.g. 17 % 5"),
    ("//", "//", 0, "Integer division, e.g. 17 // 5"),
    ("(", "(", 0, "Opening parenthesis"),
    (")", ")", 0, "Closing parenthesis"),
    ("[ ]", "[]", 1, "Precision brackets for π and e, e.g. π[500]"),
    (",", ",", 0, "Argument separator, e.g. NthRoot(27, 3)"),
    ("Prime( )", "Prime()", 1, "Prime(n) tells whether n is prime"),
    ("NthRoot( )", "NthRoot()", 1, "NthRoot(value, degree), e.g. NthRoot(27, 3)"),
)

_SYMBOL_COLUMNS = 8

_HELP_TEXT = (
    "Type an expression above, e.g. 2^1000, 100!, π[500] or Prime(97), "
    "using the symbol buttons for π, e, ^, √ and more. Press Enter or "
    "Calculate and choose where to save the result.\n"
    "Solve from File...: pick a .txt file with one problem per line "
    "(blank lines and lines starting with # are ignored); the answers "
    "go to a new <name>_solution.txt next to it.\n"
    "Save As...: save a copy of the last result under another name "
    "or in another folder."
)


class MainWindow(QMainWindow):
    """
    Main application window.
    """

    def __init__(
        self,
        engine: CalculatorEngine,
    ) -> None:
        super().__init__()

        self._engine = engine

        self._runner: TaskRunner | None = None
        self._last_output: Path | None = None
        self._last_dir: Path | None = None
        self._pad_buttons: list[QPushButton] = []

        self.setWindowTitle("Super Calculator")
        self.resize(WINDOW_WIDTH, WINDOW_HEIGHT)
        self.setMinimumSize(MIN_WINDOW_WIDTH, MIN_WINDOW_HEIGHT)

        self._create_ui()

    # ==========================================================
    # UI Construction
    # ==========================================================

    def _create_ui(self) -> None:

        central = QWidget()
        self.setCentralWidget(central)

        layout = QVBoxLayout(central)

        title = QLabel("Super Calculator")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title_font = QFont(title.font())
        title_font.setPointSize(TITLE_FONT_SIZE)
        title_font.setBold(True)
        title.setFont(title_font)

        self._expression = ExpressionEdit()
        self._expression.setPlaceholderText(
            "Enter expression...  (Enter = calculate, "
            "Shift+Enter = new line)"
        )
        expression_font = QFont(self._expression.font())
        expression_font.setPointSize(DEFAULT_FONT_SIZE + 5)
        self._expression.setFont(expression_font)
        self._expression.setMinimumHeight(150)
        self._expression.submitted.connect(
            self._calculate
        )

        self._progress_label = QLabel("")
        self._progress = QProgressBar()
        self._progress.setTextVisible(False)
        self._progress_label.hide()
        self._progress.hide()

        self._status = QTextEdit()
        self._status.setReadOnly(True)
        self._status.setMinimumHeight(80)
        self._status.setPlainText(_HELP_TEXT)
        status_font = QFontDatabase.systemFont(
            QFontDatabase.SystemFont.FixedFont
        )
        status_font.setPointSize(STATUS_FONT_SIZE)
        self._status.setFont(status_font)

        layout.addWidget(title)
        layout.addWidget(self._expression, stretch=3)
        layout.addWidget(self._create_symbol_pad())
        layout.addLayout(self._create_action_row())
        layout.addWidget(self._progress_label)
        layout.addWidget(self._progress)
        layout.addWidget(self._status, stretch=1)

        self._expression.setFocus()

    def _create_symbol_pad(self) -> QGroupBox:

        group = QGroupBox("Symbols")
        grid = QGridLayout(group)

        for index, (label, text, step_back, tip) in enumerate(
            _SYMBOL_BUTTONS
        ):
            button = self._make_pad_button(label, tip)

            # Default arguments freeze this iteration's values.
            button.clicked.connect(
                lambda _checked=False, t=text, b=step_back:
                    self._insert_symbol(t, b)
            )

            row, column = divmod(index, _SYMBOL_COLUMNS)
            grid.addWidget(button, row, column)

        editing_buttons = (
            ("⌫", "Delete the character before the cursor",
             self._backspace),
            ("Clear", "Clear the expression",
             self._clear_expression),
        )

        position = len(_SYMBOL_BUTTONS)

        for label, tip, handler in editing_buttons:
            button = self._make_pad_button(label, tip)
            button.clicked.connect(handler)

            row, column = divmod(position, _SYMBOL_COLUMNS)
            grid.addWidget(button, row, column)
            position += 1

        return group

    def _make_pad_button(
        self,
        label: str,
        tooltip: str,
    ) -> QPushButton:

        button = QPushButton(label)
        button.setToolTip(tooltip)
        button.setMinimumHeight(36)

        # Keep keyboard focus (and the cursor) in the expression box.
        button.setFocusPolicy(Qt.FocusPolicy.NoFocus)

        self._pad_buttons.append(button)

        return button

    def _create_action_row(self) -> QHBoxLayout:

        row = QHBoxLayout()

        self._calculate_button = QPushButton("Calculate")
        self._calculate_button.setToolTip(
            "Calculate the expression (or press Enter)"
        )

        self._open_file_button = QPushButton("Solve from File...")
        self._open_file_button.setToolTip(
            "Solve every problem in a .txt file "
            "(one problem per line) and save the answers to a new file"
        )

        self._save_as_button = QPushButton("Save As...")
        self._save_as_button.setToolTip(
            "Save a copy of the last result under another name or folder"
        )
        self._save_as_button.setEnabled(False)

        for button in (
            self._calculate_button,
            self._open_file_button,
            self._save_as_button,
        ):
            button.setMinimumHeight(38)
            row.addWidget(button)

        self._calculate_button.clicked.connect(self._calculate)
        self._open_file_button.clicked.connect(self._solve_from_file)
        self._save_as_button.clicked.connect(self._save_as)

        return row

    # ==========================================================
    # Symbol Buttons
    # ==========================================================

    def _insert_symbol(self, text: str, step_back: int) -> None:

        self._expression.insert_text(text, step_back)

    def _backspace(self) -> None:

        self._expression.backspace()

    def _clear_expression(self) -> None:

        self._expression.clear()
        self._expression.setFocus()

    # ==========================================================
    # Actions
    # ==========================================================

    def _calculate(self) -> None:
        """
        Handle Calculate button clicks (and the Enter key).
        """

        if self._runner is not None:
            return

        expression = self._expression.toPlainText().strip()

        if not expression:
            QMessageBox.warning(
                self,
                "Input Required",
                "Please enter an expression.",
            )
            return

        output_path = self._choose_output_path(expression)

        if output_path is None:
            return

        self._last_dir = output_path.parent

        request = CalculationRequest(
            expression=expression,
            output_path=output_path,
        )

        self._run_task(
            lambda _progress: self._engine.calculate(request),
            self._on_calculation_done,
            "Calculating...",
        )

    def _choose_output_path(self, expression: str) -> Path | None:
        """
        Ask the user for the file name and folder of the result.

        Returns None if the user cancels, in which case nothing is
        calculated.
        """

        folder = self._last_dir

        if folder is None:
            ensure_results_directory()
            folder = RESULTS_FOLDER

        suggestion = folder / (
            sanitize_filename(expression) + OUTPUT_FILE_EXTENSION
        )

        path, _ = QFileDialog.getSaveFileName(
            self,
            "Save Result As",
            str(suggestion),
            FILE_DIALOG_FILTER,
        )

        return Path(path) if path else None

    def _solve_from_file(self) -> None:
        """
        Let the user pick a problem file and solve it.
        """

        if self._runner is not None:
            return

        path, _ = QFileDialog.getOpenFileName(
            self,
            "Open Problem File",
            str(self._last_dir or Path.home()),
            FILE_DIALOG_FILTER,
        )

        if not path:
            return

        problem_file = Path(path)
        self._last_dir = problem_file.parent

        self._run_task(
            lambda progress: self._engine.calculate_file(
                problem_file,
                progress,
            ),
            self._on_batch_done,
            f"Solving {problem_file.name}...",
        )

    def _save_as(self) -> None:
        """
        Save a copy of the last result under a name and in a folder
        chosen by the user.
        """

        if self._runner is not None:
            return

        source = self._last_output

        if source is None or not source.exists():
            QMessageBox.information(
                self,
                "Nothing to Save",
                "Calculate something first, then use Save As to keep "
                "a copy of the result wherever you like.",
            )
            return

        suggestion = (self._last_dir or source.parent) / source.name

        path, _ = QFileDialog.getSaveFileName(
            self,
            "Save Result As",
            str(suggestion),
            FILE_DIALOG_FILTER,
        )

        if not path:
            return

        destination = Path(path)
        self._last_dir = destination.parent

        self._run_task(
            lambda _progress: copy_result(source, destination),
            self._on_saved,
            "Saving a copy...",
        )

    # ==========================================================
    # Background Tasks
    # ==========================================================

    def _run_task(
        self,
        task: Callable[[ProgressEmitter], Any],
        on_success: Callable[[Any], None],
        message: str,
    ) -> None:

        self._set_busy(True, message)

        runner = TaskRunner(task, self)

        # Only bound methods of this window are connected, so every
        # handler runs on the GUI thread.
        runner.progress.connect(self._on_progress)
        runner.succeeded.connect(on_success)
        runner.failed.connect(self._on_failed)
        runner.finished.connect(self._on_task_finished)

        self._runner = runner
        runner.start()

    def _set_busy(self, busy: bool, message: str = "") -> None:

        for widget in (
            self._expression,
            self._calculate_button,
            self._open_file_button,
            *self._pad_buttons,
        ):
            widget.setEnabled(not busy)

        self._save_as_button.setEnabled(
            not busy and self._last_output is not None
        )

        self._progress_label.setText(message)
        self._progress_label.setVisible(busy)

        # A (0, 0) range makes the bar show a busy animation.
        self._progress.setRange(0, 0)
        self._progress.setVisible(busy)

        if not busy:
            self._expression.setFocus()

    # ==========================================================
    # Task Results
    # ==========================================================

    def _on_progress(
        self,
        position: int,
        total: int,
        expression: str,
    ) -> None:

        shown = (
            expression
            if len(expression) <= 60
            else expression[:57] + "..."
        )

        self._progress.setRange(0, total)
        self._progress.setValue(position - 1)
        self._progress_label.setText(
            f"Problem {position} of {total}:  {shown}"
        )

    def _on_calculation_done(self, result: CalculationResult) -> None:

        self._last_output = result.output_file

        self._status.clear()

        self._status.append(
            "Calculation completed successfully.\n"
        )

        self._status.append(
            f"Digits      : {result.digit_count:,}"
        )

        self._status.append(
            f"Time        : {result.execution_time:.6f} s"
        )

        self._status.append(
            f"Output File : {result.output_file}"
        )

    def _on_batch_done(self, result: BatchResult) -> None:

        self._last_output = result.output_file

        self._status.clear()

        self._status.append("Problem file processed.\n")

        self._status.append(f"Problems    : {result.total}")
        self._status.append(f"Solved      : {result.solved}")

        if result.failed:
            self._status.append(
                f"Failed      : {result.failed} "
                f"(the reasons are in the solution file)"
            )

        self._status.append(
            f"Time        : {result.execution_time:.6f} s"
        )

        self._status.append(f"Solution    : {result.output_file}")

    def _on_saved(self, path: Path) -> None:

        self._status.append(f"\nSaved a copy to: {path}")

    def _on_failed(self, message: str) -> None:

        QMessageBox.critical(
            self,
            "Calculation Error",
            message,
        )

    def _on_task_finished(self) -> None:

        runner = self._runner
        self._runner = None

        if runner is not None:
            runner.deleteLater()

        self._set_busy(False)

    # ==========================================================
    # Window Events
    # ==========================================================

    def closeEvent(self, event: QCloseEvent) -> None:

        if self._runner is None:
            event.accept()
            return

        answer = QMessageBox.question(
            self,
            "Calculation Running",
            "A calculation is still running. Closing now will stop "
            "it and discard the unfinished result.\n\nClose anyway?",
            QMessageBox.StandardButton.Yes
            | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )

        if answer != QMessageBox.StandardButton.Yes:
            event.ignore()
            return

        event.accept()

        # A running Python calculation cannot be cancelled from the
        # outside, so end the process instead of waiting for it.
        os._exit(0)
