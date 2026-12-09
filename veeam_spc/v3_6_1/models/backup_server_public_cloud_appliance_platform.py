from enum import StrEnum


class BackupServerPublicCloudAppliancePlatform(StrEnum):
    AMAZON = "Amazon"
    AZURE = "Azure"
    GOOGLE = "Google"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
