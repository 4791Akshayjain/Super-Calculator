from __future__ import annotations

import threading
from collections.abc import Callable
from typing import Any

from PySide6.QtCore import QObject, Signal

from Utils.error_formatter import format_error

# A task receives a progress emitter: progress(position, total, text).
ProgressEmitter = Callable[[int, int, str], None]
Task = Callable[[ProgressEmitter], Any]


class TaskRunner(QObject):
    """
    Runs a task on a background thread and reports back with Qt
    signals, so the window stays alive while a calculation runs.

    Connect the signals to methods of a QObject (such as the main
    window) so that they are delivered on the GUI thread.
    """

    progress = Signal(int, int, str)
    succeeded = Signal(object)
    failed = Signal(str)
    finished = Signal()

    def __init__(
        self,
        task: Task,
        parent: QObject | None = None,
    ) -> None:
        super().__init__(parent)

        self._task = task

    def start(self) -> None:
        # A daemon thread never keeps the application alive on exit.
        threading.Thread(
            target=self._run,
            daemon=True,
        ).start()

    def _run(self) -> None:

        try:
            result = self._task(self.progress.emit)

        except Exception as exc:
            self.failed.emit(format_error(exc))

        else:
            self.succeeded.emit(result)

        finally:
            self.finished.emit()
