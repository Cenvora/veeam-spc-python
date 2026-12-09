from enum import StrEnum


class BackupServerObjectStorageBackupJobObjectLastSessionBackupStatus(StrEnum):
    FAILED = "Failed"
    RUNNING = "Running"
    SUCCESS = "Success"
    UNKNOWN = "Unknown"
    WARNING = "Warning"

    def __str__(self) -> str:
        return str(self.value)
