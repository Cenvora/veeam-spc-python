from enum import StrEnum


class WindowsVolumeLevelBackupSourceMode(StrEnum):
    EXCLUSIONMODE = "ExclusionMode"
    INCLUSIONMODE = "InclusionMode"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
