from enum import StrEnum


class Vb365JobSessionLogLogType(StrEnum):
    ERROR = "Error"
    SUCCESS = "Success"
    UNKNOWN = "Unknown"
    WARNING = "Warning"

    def __str__(self) -> str:
        return str(self.value)
