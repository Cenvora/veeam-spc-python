from enum import StrEnum


class PublicCloudPolicyState(StrEnum):
    DISABLED = "Disabled"
    DISABLING = "Disabling"
    ENABLED = "Enabled"
    ENABLING = "Enabling"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
