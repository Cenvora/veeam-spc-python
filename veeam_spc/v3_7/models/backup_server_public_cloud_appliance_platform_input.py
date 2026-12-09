from enum import StrEnum


class BackupServerPublicCloudAppliancePlatformInput(StrEnum):
    AMAZON = "Amazon"
    AZURE = "Azure"
    GOOGLE = "Google"

    def __str__(self) -> str:
        return str(self.value)
