from enum import StrEnum


class ProtectedVirtualMachineBackupBackupType(StrEnum):
    BACKUP = "Backup"
    BACKUPCOPY = "BackupCopy"
    BACKUPTOTAPE = "BackupToTape"
    REPLICATION = "Replication"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
