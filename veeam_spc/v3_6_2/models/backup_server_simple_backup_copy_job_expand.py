from enum import StrEnum


class BackupServerSimpleBackupCopyJobExpand(StrEnum):
    BACKUPSERVERJOB = "BackupServerJob"

    def __str__(self) -> str:
        return str(self.value)
