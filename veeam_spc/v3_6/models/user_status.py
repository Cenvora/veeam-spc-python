from enum import StrEnum


class UserStatus(StrEnum):
    DISABLED = "Disabled"
    ENABLED = "Enabled"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
