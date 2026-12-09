from enum import StrEnum


class DiscoveryRuleNotificationSettingsScheduleType(StrEnum):
    DAYS = "Days"
    WEEKS = "Weeks"

    def __str__(self) -> str:
        return str(self.value)
