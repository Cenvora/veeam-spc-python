from enum import StrEnum


class Vb365JobJobType(StrEnum):
    BACKUPJOB = "BackupJob"
    COPYJOB = "CopyJob"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
