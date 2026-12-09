from enum import StrEnum


class WindowsBackupAgentJobBackupMode(StrEnum):
    ENTIRECOMPUTER = "EntireComputer"
    FILE = "File"
    UNKNOWN = "Unknown"
    VOLUME = "Volume"

    def __str__(self) -> str:
        return str(self.value)
