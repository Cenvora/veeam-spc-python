from enum import StrEnum


class BackupServerMountServerSettingsType(StrEnum):
    BOTH = "Both"
    LINUX = "Linux"
    UNKNOWN = "Unknown"
    WINDOWS = "Windows"

    def __str__(self) -> str:
        return str(self.value)
