from enum import StrEnum


class ResellerStatus(StrEnum):
    ACTIVE = "Active"
    DISABLED = "Disabled"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
