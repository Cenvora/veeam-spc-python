from enum import StrEnum


class NotificationSettingsLevel(StrEnum):
    ALL = "all"
    DISABLED = "disabled"
    SUMMARY = "summary"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
