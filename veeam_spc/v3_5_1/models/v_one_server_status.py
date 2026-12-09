from enum import StrEnum


class VOneServerStatus(StrEnum):
    HEALTHY = "Healthy"
    INACCESSIBLE = "Inaccessible"
    UNKNOWN = "Unknown"
    WARNING = "Warning"

    def __str__(self) -> str:
        return str(self.value)
