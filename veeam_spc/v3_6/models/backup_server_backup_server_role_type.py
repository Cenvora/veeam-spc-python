from enum import StrEnum


class BackupServerBackupServerRoleType(StrEnum):
    CLIENT = "Client"
    CLOUDCONNECT = "CloudConnect"
    HOSTED = "Hosted"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
