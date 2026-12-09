from enum import StrEnum


class BackupAgentStatus(StrEnum):
    ACTIVE = "Active"
    NOTRUNNING = "NotRunning"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
