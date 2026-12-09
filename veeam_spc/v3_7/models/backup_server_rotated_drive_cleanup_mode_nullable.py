from enum import StrEnum


class BackupServerRotatedDriveCleanupModeNullable(StrEnum):
    CLEARBACKUPFOLDER = "ClearBackupFolder"
    CLEARREPOSITORYFOLDER = "ClearRepositoryFolder"
    DISABLED = "Disabled"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
