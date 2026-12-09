from enum import StrEnum


class Vb365ServerManagementAgentStatus(StrEnum):
    ERROR = "Error"
    FAILEDTOUPDATE = "FailedToUpdate"
    HEALTHY = "Healthy"
    INACCESSIBLE = "Inaccessible"
    INSTALLATION = "Installation"
    RESTARTING = "Restarting"
    UNKNOWN = "Unknown"
    UPDATING = "Updating"
    WARNING = "Warning"

    def __str__(self) -> str:
        return str(self.value)
