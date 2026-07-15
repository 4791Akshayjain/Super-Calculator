

from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QTextEdit,
    QMessageBox,
)

from Engine.calculator_engine import CalculatorEngine
from Models.calculation_request import CalculationRequest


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
        self.setWindowTitle("Super Calculator")
        self.resize(900, 600)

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

        self._expression = QLineEdit()
        self._expression.setPlaceholderText(
            "Enter expression..."
        )

        self._calculate_button = QPushButton(
            "Calculate"
        )

        self._status = QTextEdit()
        self._status.setReadOnly(True)

        layout.addWidget(title)
        layout.addWidget(self._expression)
        layout.addWidget(self._calculate_button)
        layout.addWidget(self._status)

        self._calculate_button.clicked.connect(
            self._calculate
        )

    # ==========================================================
    # Event Handlers
    # ==========================================================

    def _calculate(self) -> None:
        """
        Handle Calculate button clicks.
        """

        expression = self._expression.text().strip()

        if not expression:
            QMessageBox.warning(
                self,
                "Input Required",
                "Please enter an expression.",
            )
            return

        request = CalculationRequest(
            expression=expression,
        )

        try:

            result = self._engine.calculate(
                request
            )

            self._status.clear()

            self._status.append(
                "Calculation completed successfully.\n"
            )

            self._status.append(
                f"Digits      : {result.digit_count}"
            )

            self._status.append(
                f"Time        : {result.execution_time:.6f} s"
            )

            self._status.append(
                f"Output File : {result.output_file}"
            )

        except Exception as exc:

            QMessageBox.critical(
                self,
                "Calculation Error",
                str(exc),
            )