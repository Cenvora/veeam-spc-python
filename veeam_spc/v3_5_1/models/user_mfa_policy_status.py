from enum import StrEnum


class UserMfaPolicyStatus(StrEnum):
    DISABLED = "Disabled"
    ENABLED = "Enabled"
    ENABLEDBYINHERITANCE = "EnabledByInheritance"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
