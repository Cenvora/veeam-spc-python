from enum import StrEnum


class BackupAgentAssignedBackupPolicyStatus(StrEnum):
    APPLIED = "Applied"
    APPLYING = "Applying"
    FAILED = "Failed"
    REMOVING = "Removing"
    UNKNOWN = "Unknown"
    WARNING = "Warning"

    def __str__(self) -> str:
        return str(self.value)
