from enum import StrEnum


class SubscriptionPlanPublicCloudRemoteBackupUsedSpaceUnits(StrEnum):
    GB = "GB"
    TB = "TB"

    def __str__(self) -> str:
        return str(self.value)
