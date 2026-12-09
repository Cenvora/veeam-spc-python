from enum import StrEnum


class WindowsServerJobScheduleSettingsScheduleType(StrEnum):
    CONTINUOUSLY = "Continuously"
    DAILY = "Daily"
    MONTHLY = "Monthly"
    NOTSCHEDULED = "NotScheduled"
    PERIODICALLY = "Periodically"

    def __str__(self) -> str:
        return str(self.value)
