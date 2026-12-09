from enum import StrEnum


class LinuxBackupSourceBackupMode(StrEnum):
    ENTIRECOMPUTER = "EntireComputer"
    FILESFOLDERS = "FilesFolders"
    UNKNOWN = "Unknown"
    VOLUME = "Volume"

    def __str__(self) -> str:
        return str(self.value)
