from enum import StrEnum


class BackupAgentOperationMode(StrEnum):
    SERVER = "Server"
    UNKNOWN = "Unknown"
    UNLICENSED = "UnLicensed"
    WORKSTATION = "Workstation"

    def __str__(self) -> str:
        return str(self.value)
