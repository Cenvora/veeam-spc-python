from enum import StrEnum


class BackupServerAgentJobJobMode(StrEnum):
    MANAGEDBYAGENT = "ManagedByAgent"
    MANAGEDBYBACKUPSERVER = "ManagedByBackupServer"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
