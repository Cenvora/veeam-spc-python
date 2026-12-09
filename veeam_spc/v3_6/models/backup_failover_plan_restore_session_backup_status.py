from enum import StrEnum


class BackupFailoverPlanRestoreSessionBackupStatus(StrEnum):
    FAILED = "Failed"
    RUNNING = "Running"
    SUCCESS = "Success"
    UNKNOWN = "Unknown"
    WARNING = "Warning"

    def __str__(self) -> str:
        return str(self.value)
