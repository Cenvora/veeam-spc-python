from enum import StrEnum


class LinuxBackupHealthCheckMonthlyScheduleWeekDayNumber(StrEnum):
    FIRST = "First"
    FOURTH = "Fourth"
    LAST = "Last"
    SECOND = "Second"
    THIRD = "Third"

    def __str__(self) -> str:
        return str(self.value)
