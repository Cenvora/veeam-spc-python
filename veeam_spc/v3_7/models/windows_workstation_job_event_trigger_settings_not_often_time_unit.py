from enum import StrEnum


class WindowsWorkstationJobEventTriggerSettingsNotOftenTimeUnit(StrEnum):
    DAYS = "Days"
    HOURS = "Hours"
    MINUTES = "Minutes"

    def __str__(self) -> str:
        return str(self.value)
