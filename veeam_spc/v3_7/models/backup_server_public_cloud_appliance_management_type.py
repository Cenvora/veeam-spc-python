from enum import StrEnum


class BackupServerPublicCloudApplianceManagementType(StrEnum):
    BYBACKUPSERVER = "ByBackupServer"
    BYCONSOLE = "ByConsole"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
