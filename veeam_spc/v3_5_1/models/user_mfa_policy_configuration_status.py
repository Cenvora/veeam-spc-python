from enum import StrEnum


class UserMfaPolicyConfigurationStatus(StrEnum):
    CONFIGURED = "Configured"
    NOTCONFIGURED = "NotConfigured"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
