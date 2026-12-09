from enum import StrEnum


class BackupServerScriptPeriodicityType(StrEnum):
    BACKUPSESSIONS = "BackupSessions"
    DAYS = "Days"

    def __str__(self) -> str:
        return str(self.value)
