from enum import StrEnum


class MeasureCategory(StrEnum):
    NONE = "None"
    SIZE = "Size"
    TIME = "Time"
    UNITS = "Units"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
