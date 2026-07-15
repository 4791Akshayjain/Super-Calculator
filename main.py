from __future__ import annotations

import sys

from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication

from config import (
    APPLICATION_NAME,
    APPLICATION_VERSION,
    WINDOW_ICON,
)

from Engine.calculator_engine import CalculatorEngine
from UI.main_window import MainWindow


def main() -> int:
    """
    Launch the application.
    """

    app = QApplication(sys.argv)

    app.setApplicationName(APPLICATION_NAME)
    app.setApplicationVersion(APPLICATION_VERSION)

    if WINDOW_ICON.exists():
        app.setWindowIcon(QIcon(str(WINDOW_ICON)))

    engine = CalculatorEngine()

    window = MainWindow(engine)

    window.show()

    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())