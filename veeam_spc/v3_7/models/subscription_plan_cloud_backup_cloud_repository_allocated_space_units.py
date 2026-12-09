from enum import StrEnum


class SubscriptionPlanCloudBackupCloudRepositoryAllocatedSpaceUnits(StrEnum):
    GB = "GB"
    TB = "TB"

    def __str__(self) -> str:
        return str(self.value)
