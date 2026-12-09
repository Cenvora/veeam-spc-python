from enum import StrEnum


class BackupServerFileShareJobExpand(StrEnum):
    BACKUPSERVERJOB = "BackupServerJob"

    def __str__(self) -> str:
        return str(self.value)
