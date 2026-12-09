from enum import StrEnum


class SubscriptionPlanCloudBackupCapacityTierUsedSpaceUnits(StrEnum):
    GB = "GB"
    TB = "TB"

    def __str__(self) -> str:
        return str(self.value)
