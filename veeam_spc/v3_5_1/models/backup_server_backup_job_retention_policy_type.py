from enum import StrEnum


class BackupServerBackupJobRetentionPolicyType(StrEnum):
    DAYS = "Days"
    RESTOREPOINTS = "RestorePoints"

    def __str__(self) -> str:
        return str(self.value)
