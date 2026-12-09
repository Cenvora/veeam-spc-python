from enum import StrEnum


class BackupServerBackupJobRetainLogBackupsType(StrEnum):
    KEEPONLYDAYS = "keepOnlyDays"
    UNTILBACKUPDELETED = "untilBackupDeleted"

    def __str__(self) -> str:
        return str(self.value)
