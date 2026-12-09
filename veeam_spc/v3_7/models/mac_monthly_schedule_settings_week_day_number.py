from enum import StrEnum


class MacMonthlyScheduleSettingsWeekDayNumber(StrEnum):
    EVERY = "Every"
    FIRST = "First"
    FOURTH = "Fourth"
    LAST = "Last"
    SECOND = "Second"
    THIRD = "Third"

    def __str__(self) -> str:
        return str(self.value)
