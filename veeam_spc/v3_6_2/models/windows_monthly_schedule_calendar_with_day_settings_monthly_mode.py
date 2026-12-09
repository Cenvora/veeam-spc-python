from enum import StrEnum


class WindowsMonthlyScheduleCalendarWithDaySettingsMonthlyMode(StrEnum):
    DAY = "Day"
    DAYOFWEEK = "DayOfWeek"
    LASTDAYOFMONTH = "LastDayOfMonth"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
