from enum import StrEnum


class VOneServerAlarmsSynchronizationStatus(StrEnum):
    ACTIVE = "Active"
    DISABLED = "Disabled"
    ERROR = "Error"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
