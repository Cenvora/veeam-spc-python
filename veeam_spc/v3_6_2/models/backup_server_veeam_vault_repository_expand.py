from enum import StrEnum


class BackupServerVeeamVaultRepositoryExpand(StrEnum):
    BACKUPREPOSITORY = "BackupRepository"

    def __str__(self) -> str:
        return str(self.value)
