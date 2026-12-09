from enum import StrEnum


class BackupServerPublicCloudApplianceStatus(StrEnum):
    DELETING = "Deleting"
    HEALTHY = "Healthy"
    REMOVING = "Removing"
    UNAVAILABLE = "Unavailable"
    UNKNOWN = "Unknown"
    WARNING = "Warning"

    def __str__(self) -> str:
        return str(self.value)
