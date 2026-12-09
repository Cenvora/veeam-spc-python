from enum import StrEnum


class SubscriptionPlanCloudBackupFreeCloudRepositoryConsumedSpaceUnits(StrEnum):
    GB = "GB"
    TB = "TB"

    def __str__(self) -> str:
        return str(self.value)
