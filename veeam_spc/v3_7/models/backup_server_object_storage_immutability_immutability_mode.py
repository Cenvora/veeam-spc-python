from enum import StrEnum


class BackupServerObjectStorageImmutabilityImmutabilityMode(StrEnum):
    REPOSITORYSETTINGS = "RepositorySettings"
    RETENTIONSETTINGS = "RetentionSettings"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
