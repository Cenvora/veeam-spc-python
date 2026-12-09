from enum import StrEnum


class BackupServerBackupJobGFSPolicySettingsMonthlyDesiredTime(StrEnum):
    FIFTH = "Fifth"
    FIRST = "First"
    FOURTH = "Fourth"
    LAST = "Last"
    SECOND = "Second"
    THIRD = "Third"

    def __str__(self) -> str:
        return str(self.value)
