from enum import StrEnum


class BackupServerCdpReplicationJobObjectStatus(StrEnum):
    FAILED = "Failed"
    INPROGRESS = "InProgress"
    PENDING = "Pending"
    SUCCESS = "Success"
    UNKNOWN = "Unknown"
    WARNING = "Warning"

    def __str__(self) -> str:
        return str(self.value)
