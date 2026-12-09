from enum import StrEnum


class BackupServerBackupJobDayNumberInMonth(StrEnum):
    FIRST = "First"
    FOURTH = "Fourth"
    LAST = "Last"
    ONDAY = "OnDay"
    SECOND = "Second"
    THIRD = "Third"

    def __str__(self) -> str:
        return str(self.value)
