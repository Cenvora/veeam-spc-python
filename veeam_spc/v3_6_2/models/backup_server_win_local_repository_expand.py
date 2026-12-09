from enum import StrEnum


class BackupServerWinLocalRepositoryExpand(StrEnum):
    BACKUPREPOSITORY = "BackupRepository"

    def __str__(self) -> str:
        return str(self.value)
