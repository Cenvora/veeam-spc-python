from enum import StrEnum


class BackupServerImmediateBackupCopyJobRetentionPolicyType(StrEnum):
    GFS = "GFS"
    NONE = "None"
    SIMPLE = "Simple"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
