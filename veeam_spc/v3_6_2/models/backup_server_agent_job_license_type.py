from enum import StrEnum


class BackupServerAgentJobLicenseType(StrEnum):
    LIMITED = "Limited"
    SERVER = "Server"
    UNKNOWN = "Unknown"
    WORKSTATION = "Workstation"

    def __str__(self) -> str:
        return str(self.value)
