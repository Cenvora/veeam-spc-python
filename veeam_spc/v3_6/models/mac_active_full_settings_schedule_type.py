from enum import StrEnum


class MacActiveFullSettingsScheduleType(StrEnum):
    MONTHLY = "Monthly"
    NOTSCHEDULED = "NotScheduled"
    UNKNOWN = "Unknown"
    WEEKLY = "Weekly"

    def __str__(self) -> str:
        return str(self.value)
