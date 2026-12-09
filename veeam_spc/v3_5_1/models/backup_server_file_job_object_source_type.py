from enum import StrEnum


class BackupServerFileJobObjectSourceType(StrEnum):
    DIRECTORY = "Directory"
    FILE = "File"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
