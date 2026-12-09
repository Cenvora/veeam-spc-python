from enum import StrEnum


class BackupServerBackupJobGuestFSIndexingMode(StrEnum):
    DISABLE = "disable"
    INDEXALL = "indexAll"
    INDEXALLEXCEPT = "indexAllExcept"
    INDEXONLY = "indexOnly"

    def __str__(self) -> str:
        return str(self.value)
