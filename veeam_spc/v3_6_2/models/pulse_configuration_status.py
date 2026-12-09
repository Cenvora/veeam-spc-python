from enum import StrEnum


class PulseConfigurationStatus(StrEnum):
    CONFIGURED = "Configured"
    ERROR = "Error"
    NOTCONFIGURED = "NotConfigured"
    UNKNOWN = "Unknown"
    WARNING = "Warning"

    def __str__(self) -> str:
        return str(self.value)
