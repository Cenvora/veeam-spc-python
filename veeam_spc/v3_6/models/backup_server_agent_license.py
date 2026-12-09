from enum import StrEnum


class BackupServerAgentLicense(StrEnum):
    LIMITED = "Limited"
    SERVER = "Server"
    UNKNOWN = "Unknown"
    WORKSTATION = "Workstation"

    def __str__(self) -> str:
        return str(self.value)
