from __future__ import annotations


def format_error(error: BaseException) -> str:
    """
    Return a clean, human-readable message for an exception.
    """

    # str(KeyError("message")) wraps the message in extra quotes,
    # which would show up in the UI and in solution files.
    if isinstance(error, KeyError) and error.args:
        return str(error.args[0])

    message = str(error).strip()

    return message or type(error).__name__
