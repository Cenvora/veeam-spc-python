from enum import StrEnum


class DiscoveredComputerBackupAgentInstallationStatus(StrEnum):
    INSTALLED = "Installed"
    NOTINSTALLED = "NotInstalled"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
