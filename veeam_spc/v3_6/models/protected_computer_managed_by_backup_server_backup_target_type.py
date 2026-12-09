from enum import StrEnum


class ProtectedComputerManagedByBackupServerBackupTargetType(StrEnum):
    CLOUD = "Cloud"
    LOCAL = "Local"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
