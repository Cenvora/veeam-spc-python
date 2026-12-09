from enum import StrEnum


class WindowsPersonalFilesBackupAdvancedSettingsMode(StrEnum):
    ALL = "All"
    GRANULAR = "Granular"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
