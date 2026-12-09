from enum import StrEnum


class BackupServerAgentInstallationStatus(StrEnum):
    FAILED = "Failed"
    INSTALLED = "Installed"
    NOTINITIALIZED = "NotInitialized"
    NOTINSTALLED = "NotInstalled"
    REBOOTREQUIRED = "RebootRequired"
    UNKNOWN = "Unknown"
    UNSUPPORTEDOS = "UnsupportedOs"

    def __str__(self) -> str:
        return str(self.value)
