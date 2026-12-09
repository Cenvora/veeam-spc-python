from enum import StrEnum


class BackupServerFileTapeJobObjectSourceType(StrEnum):
    DIRECTORY = "Directory"
    FILE = "File"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
