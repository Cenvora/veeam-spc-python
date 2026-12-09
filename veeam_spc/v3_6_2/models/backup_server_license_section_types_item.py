from enum import StrEnum


class BackupServerLicenseSectionTypesItem(StrEnum):
    ALL = "All"
    INSTANCE = "Instance"
    SOCKET = "Socket"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
