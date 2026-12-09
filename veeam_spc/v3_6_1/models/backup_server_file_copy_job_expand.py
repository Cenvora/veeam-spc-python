from enum import StrEnum


class BackupServerFileCopyJobExpand(StrEnum):
    BACKUPSERVERJOB = "BackupServerJob"

    def __str__(self) -> str:
        return str(self.value)
