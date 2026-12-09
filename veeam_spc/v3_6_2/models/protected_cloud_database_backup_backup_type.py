from enum import StrEnum


class ProtectedCloudDatabaseBackupBackupType(StrEnum):
    ARCHIVE = "Archive"
    BACKUP = "Backup"
    REPLICASNAPSHOT = "ReplicaSnapshot"
    SNAPSHOT = "Snapshot"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
