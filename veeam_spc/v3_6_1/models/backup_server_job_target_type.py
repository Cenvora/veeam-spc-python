from enum import StrEnum


class BackupServerJobTargetType(StrEnum):
    CLOUD = "Cloud"
    LOCAL = "Local"
    NONE = "None"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
