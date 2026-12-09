from enum import StrEnum


class WindowsBackupAgentCbtDriverStatus(StrEnum):
    ERROR = "Error"
    INSTALLED = "Installed"
    INSTALLING = "Installing"
    NOTINSTALLED = "NotInstalled"
    UNINSTALLING = "Uninstalling"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
