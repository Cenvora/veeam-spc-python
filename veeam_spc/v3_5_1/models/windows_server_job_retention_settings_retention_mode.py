from enum import StrEnum


class WindowsServerJobRetentionSettingsRetentionMode(StrEnum):
    DAYS = "Days"
    RESTOREPOINTS = "RestorePoints"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
