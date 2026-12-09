from enum import StrEnum


class ProtectedComputerManagedByBackupServerBackupJobKind(StrEnum):
    BACKUP = "Backup"
    COPY = "Copy"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
