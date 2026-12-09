from enum import StrEnum


class Vb365ServerServerApiVersion(StrEnum):
    UNKNOWN = "Unknown"
    V6 = "V6"
    V7 = "V7"
    V8 = "V8"

    def __str__(self) -> str:
        return str(self.value)
