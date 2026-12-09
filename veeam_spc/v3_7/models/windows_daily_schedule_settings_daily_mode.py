from enum import StrEnum


class WindowsDailyScheduleSettingsDailyMode(StrEnum):
    EVERYDAY = "Everyday"
    SPECIFICDAYS = "SpecificDays"
    WEEKDAYS = "WeekDays"

    def __str__(self) -> str:
        return str(self.value)
