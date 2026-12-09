from enum import StrEnum


class BackupAgentVersionStatus(StrEnum):
    OUTOFDATE = "OutOfDate"
    UNKNOWN = "Unknown"
    UPTODATE = "UpToDate"

    def __str__(self) -> str:
        return str(self.value)
