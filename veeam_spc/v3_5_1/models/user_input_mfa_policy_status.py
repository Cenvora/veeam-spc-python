from enum import StrEnum


class UserInputMfaPolicyStatus(StrEnum):
    DISABLED = "Disabled"
    ENABLED = "Enabled"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
