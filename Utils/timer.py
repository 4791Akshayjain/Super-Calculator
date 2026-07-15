

from __future__ import annotations

from time import perf_counter


class Timer:


    def __init__(self) -> None:
        self._start_time: float | None = None
        self._end_time: float | None = None

    def __enter__(self) -> "Timer":
        """
        Start timing.
        """
        self._start_time = perf_counter()
        self._end_time = None
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> None:
  
        self._end_time = perf_counter()

    @property
    def elapsed_time(self) -> float:


        if self._start_time is None:
            raise RuntimeError("Timer has not been started.")

        if self._end_time is None:
            raise RuntimeError("Timer has not been stopped.")

        return self._end_time - self._start_time

    @property
    def elapsed_milliseconds(self) -> float:


        return self.elapsed_time * 1000.0