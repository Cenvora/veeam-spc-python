from enum import StrEnum


class ActivityLogKind(StrEnum):
    EXTERNAL = "External"
    INTERNAL = "Internal"

    def __str__(self) -> str:
        return str(self.value)
