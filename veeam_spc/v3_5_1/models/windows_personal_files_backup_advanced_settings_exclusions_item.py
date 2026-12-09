from enum import StrEnum


class WindowsPersonalFilesBackupAdvancedSettingsExclusionsItem(StrEnum):
    ROAMINGUSERS = "RoamingUsers"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
