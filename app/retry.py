from collections.abc import Callable
from time import sleep
from typing import TypeVar

T = TypeVar("T")


def retry_with_backoff(operation: Callable[[], T], attempts: int = 3, timeout_seconds: int = 10) -> T:
    last_error: Exception | None = None
    for attempt in range(attempts):
        try:
            return operation()
        except TimeoutError as exc:
            last_error = exc
            if attempt < attempts - 1:
                sleep(min(timeout_seconds, 2**attempt))
    raise RuntimeError("operation failed after retries") from last_error
