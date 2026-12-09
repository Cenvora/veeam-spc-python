from enum import StrEnum


class BackupServerObjectStorageBackupJobArchiveRetentionUnit(StrEnum):
    DAYS = "Days"
    HOURS = "Hours"
    MINUTES = "Minutes"
    MONTHS = "Months"
    YEARS = "Years"

    def __str__(self) -> str:
        return str(self.value)
