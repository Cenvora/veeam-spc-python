from enum import StrEnum


class BackupRepositoryExpand(StrEnum):
    BACKUPREPOSITORYINFO = "BackupRepositoryInfo"

    def __str__(self) -> str:
        return str(self.value)
