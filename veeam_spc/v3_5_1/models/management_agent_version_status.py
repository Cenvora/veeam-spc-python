from enum import StrEnum


class ManagementAgentVersionStatus(StrEnum):
    OUTOFDATE = "OutOfDate"
    PATCHAVAILABLE = "PatchAvailable"
    UNKNOWN = "Unknown"
    UPTODATE = "UpToDate"

    def __str__(self) -> str:
        return str(self.value)
