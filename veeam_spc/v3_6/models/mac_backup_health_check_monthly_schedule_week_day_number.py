from enum import StrEnum


class MacBackupHealthCheckMonthlyScheduleWeekDayNumber(StrEnum):
    FIRST = "First"
    FOURTH = "Fourth"
    LAST = "Last"
    SECOND = "Second"
    THIRD = "Third"

    def __str__(self) -> str:
        return str(self.value)
