from enum import StrEnum


class NotificationAlarmsSettingsDailySorting(StrEnum):
    BYALARMNAME = "ByAlarmName"
    BYOBJECTNAME = "ByObjectName"
    BYSTATUS = "ByStatus"
    BYTIME = "ByTime"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
