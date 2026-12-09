from enum import StrEnum


class BackupServerFileShareCopyJobExpand(StrEnum):
    BACKUPSERVERJOB = "BackupServerJob"

    def __str__(self) -> str:
        return str(self.value)
