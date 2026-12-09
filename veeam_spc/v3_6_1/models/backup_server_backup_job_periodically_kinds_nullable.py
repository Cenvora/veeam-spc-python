from enum import StrEnum


class BackupServerBackupJobPeriodicallyKindsNullable(StrEnum):
    DAYS = "Days"
    HOURS = "Hours"
    MINUTES = "Minutes"
    SECONDS = "Seconds"

    def __str__(self) -> str:
        return str(self.value)
