from enum import StrEnum


class BackupServerCredentialsType(StrEnum):
    LINUX = "Linux"
    STANDARD = "Standard"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
