from __future__ import annotations

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QKeyEvent, QTextCursor
from PySide6.QtWidgets import QPlainTextEdit


class ExpressionEdit(QPlainTextEdit):
    """
    Large, multi-line box for typing an expression.

    Long expressions wrap instead of scrolling sideways. Enter
    submits the expression; Shift+Enter starts a new line (line breaks
    are treated as spaces by the calculator).
    """

    submitted = Signal()

    def keyPressEvent(self, event: QKeyEvent) -> None:

        if event.key() in (
            Qt.Key.Key_Return,
            Qt.Key.Key_Enter,
        ) and not (
            event.modifiers() & Qt.KeyboardModifier.ShiftModifier
        ):
            self.submitted.emit()
            return

        super().keyPressEvent(event)

    def insert_text(self, text: str, step_back: int = 0) -> None:
        """
        Insert text at the cursor (replacing any selection), then move
        the cursor back by step_back characters.
        """

        cursor = self.textCursor()
        cursor.insertText(text)

        if step_back:
            cursor.movePosition(
                QTextCursor.MoveOperation.Left,
                QTextCursor.MoveMode.MoveAnchor,
                step_back,
            )

        self.setTextCursor(cursor)
        self.setFocus()

    def backspace(self) -> None:
        """
        Delete the selection, or the character before the cursor.
        """

        cursor = self.textCursor()
        cursor.deletePreviousChar()

        self.setTextCursor(cursor)
        self.setFocus()
