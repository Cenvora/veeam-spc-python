from enum import StrEnum


class LinuxGfsMonthlyRetentionSettingsUseWeeklyFullBackupForTheFollowingWeekOfMonth(
    StrEnum
):
    FIRST = "First"
    FOURTH = "Fourth"
    LAST = "Last"
    SECOND = "Second"
    THIRD = "Third"

    def __str__(self) -> str:
        return str(self.value)
