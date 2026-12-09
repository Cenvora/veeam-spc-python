from enum import StrEnum


class JobSessionHeatmapJobType(StrEnum):
    ARCHIVE = "Archive"
    BACKUP = "Backup"
    BACKUPCOPY = "BackupCopy"
    BACKUPTOTAPE = "BackupToTape"
    COPY = "Copy"
    FFILETOTAPE = "FfileToTape"
    REMOTESNAPSHOT = "RemoteSnapshot"
    REPLICATION = "Replication"
    SNAPSHOT = "Snapshot"
    SUREBACKUP = "SureBackup"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
