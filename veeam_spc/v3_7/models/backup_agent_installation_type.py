from enum import StrEnum


class BackupAgentInstallationType(StrEnum):
    BROKEN = "Broken"
    FULL = "Full"
    INSTALLING = "Installing"
    RESTRICTED = "Restricted"
    UNINSTALLING = "Uninstalling"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
