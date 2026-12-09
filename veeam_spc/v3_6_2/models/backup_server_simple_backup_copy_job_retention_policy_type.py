from enum import StrEnum


class BackupServerSimpleBackupCopyJobRetentionPolicyType(StrEnum):
    GFS = "GFS"
    NONE = "None"
    SIMPLE = "Simple"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
