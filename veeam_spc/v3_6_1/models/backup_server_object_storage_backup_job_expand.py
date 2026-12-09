from enum import StrEnum


class BackupServerObjectStorageBackupJobExpand(StrEnum):
    BACKUPSERVERJOB = "BackupServerJob"

    def __str__(self) -> str:
        return str(self.value)
