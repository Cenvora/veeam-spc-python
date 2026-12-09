from enum import StrEnum


class SubscriptionPlanPublicCloudHostedBackupUsedSpaceUnits(StrEnum):
    GB = "GB"
    TB = "TB"

    def __str__(self) -> str:
        return str(self.value)
