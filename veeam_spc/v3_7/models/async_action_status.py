from enum import StrEnum


class AsyncActionStatus(StrEnum):
    CANCELED = "canceled"
    FAILED = "failed"
    RUNNING = "running"
    SUCCEED = "succeed"

    def __str__(self) -> str:
        return str(self.value)
