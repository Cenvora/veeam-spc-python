from enum import StrEnum


class BackupServerJobRetentionLimitType(StrEnum):
    DAYS = "Days"
    NONE = "None"
    RESTOREPOINTS = "RestorePoints"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
