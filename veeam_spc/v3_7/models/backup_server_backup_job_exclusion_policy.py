from enum import StrEnum


class BackupServerBackupJobExclusionPolicy(StrEnum):
    DISABLED = "disabled"
    EXCLUDEONLY = "excludeOnly"
    INCLUDEONLY = "includeOnly"

    def __str__(self) -> str:
        return str(self.value)
